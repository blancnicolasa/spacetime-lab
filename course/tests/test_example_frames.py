"""Render a few frames of every example and compare them with reference images.

Each example runs in its own process (DearPyGui holds global state), with
AnimationRenderer's test hooks set so that only the frames listed below are
rendered, into a temporary folder, and no video is encoded.

A frame passes when at most MAX_CHANGED_PIXELS pixels differ from the
reference by more than PIXEL_TOLERANCE in any color channel; the tolerance
absorbs antialiasing noise, while a moved line or a missing label changes
far more pixels. On failure the new frame and a diff image (changed pixels in
magenta over a faded copy of the frame) are written to tests/output/<example>/.

After an intended visual change, regenerate the references with

    pytest tests/test_example_frames.py --update-references

then look at the new images before committing them.
"""

from __future__ import annotations

import ast
import os
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

from spacetime_lab.animation import ARTIFACTS_ROOT_ENV, DEFAULT_VIDEO_FRAME_RATE, RENDER_FRAMES_ENV

PROJECT_ROOT = Path(__file__).resolve().parent.parent
EXAMPLES_DIR = PROJECT_ROOT / "examples"
REFERENCES_DIR = Path(__file__).resolve().parent / "references"
OUTPUT_DIR = Path(__file__).resolve().parent / "output"

PIXEL_TOLERANCE = 1
MAX_CHANGED_PIXELS = 20

# Every example is timed at this many animation frames per second, and
# rendered here as the default draft video.
ANIMATION_FRAME_RATE = 30

# Animation frame count of every example. Each is checked at its first video
# frame, the one- and two-thirds marks and its last video frame: the thirds
# catch the extremes of the 0 -> +max -> -max -> 0 animations, whose first,
# middle and last frames all look alike.
FRAME_COUNTS = {
    "double_shear_fixed_1": 1066,
    "double_shear_metric_1": 2296,
    "double_shear_transform_1": 1066,
    "euclidean_velocity_1": 1848,
    "galilean_event_a": 1576,
    "galilean_event_b": 1576,
    "galilean_metric_1": 3166,
    "galilean_rapidity": 540,
    "galilean_shear_1": 1756,
    "galilean_transform_1": 2536,
    "galilean_velocity_1": 2521,
    "galilean_worldlines_1": 2386,
    "light_speed_intro_1": 4201,
    "minkowski_acceleration": 3166,
    "minkowski_metric_1": 346,
    "minkowski_metric_2": 916,
    "minkowski_muon": 1861,
    "minkowski_rapidity": 541,
    "minkowski_transform_1": 2536,
    "minkowski_transform_2": 826,
    "minkowski_twin_paradox": 2761,
    "minkowski_uniform_acceleration": 1426,
    "minkowski_uniform_acceleration_2": 1771,
    "schwarzschild_metric_1": 1740,
    "schwarzschild_free_fall_intro": 915,
    "schwarzschild_reverse_metric_1": 3585,
    "schwarzschild_parallel_transport_1": 1365,
    "schwarzschild_fair_stop_1": 1845,
    "schwarzschild_newtons_apple_1": 720,
    "slide_0_00_cover": 300,
    "slide_1_04b_interlude": 240,
    "slide_2_03b_interlude": 240,
    "slide_2_06b_interlude": 240,
    "slide_3_05b_interlude": 240,
    "slide_3_09b_interlude": 240,
    "slide_3_11b_interlude": 240,
    "slide_3_15b_interlude": 240,
    "slide_0_01_outline": 871,
    "slide_1_01_timespace_intro": 2266,
    "slide_1_02_classic_derivative": 1471,
    "slide_1_03_euclidean_velocity": 1848,
    "slide_1_04_timespace_velocity": 2026,
    "slide_2_01_spacetime_model": 2386,
    "slide_2_02_galilean_transform": 1576,
    "slide_2_03_galilean_shear_transform": 1756,
    "slide_2_04_spacetime_velocity": 2521,
    "slide_2_05_galilean_metric": 3166,
    "slide_2_06_galilean_transformation_1": 2536,
    "slide_3_01_light_speed_intro": 4201,
    "slide_3_02_double_shear": 1066,
    "slide_3_03_double_shear_metric": 2296,
    "slide_3_04_lorentz_factor": 2236,
    "slide_3_05_double_shear_fixed": 1066,
    "slide_3_06_minkowski_metric_1": 346,
    "slide_3_07_minkowski_metric_2": 916,
    "slide_3_08_minkowski_transform_1": 2536,
    "slide_3_09_minkowski_transform_2": 826,
    "slide_3_10_muon": 1861,
    "slide_3_11_twin_paradox": 2761,
    "slide_3_12_minkowski_acceleration": 3166,
    "slide_3_13_minkowski_rapidity": 541,
    "slide_3_14_minkowski_uniform_acceleration": 1426,
    "slide_3_15_minkowski_uniform_acceleration_2": 1771,
    "slide_4_01_einstein_gravity": 1651,
    "slide_4_02_schwarzschild_metric": 1741,
    "slide_4_03_reverse_metric": 3586,
    "slide_4_04_parallel_transport": 1576,
    "slide_4_05_geodesics_in_spacetime": 2206,
    "slide_4_06_newtons_apple": 1561,
    "slide_5_00_back_cover": 856,
    "timespace_derivative_1": 1471,
    "timespace_diagram_1": 2266,
    "timespace_velocity_1": 2026,
}


# What every single-diagram example offers, so a slide can show it beside
# others: its view, its timing, and its scene, built once and set to any time.
SLIDE_INTERFACE = {"X_RANGE", "T_RANGE", "FRAME_RATE", "FRAME_COUNT", "build_scene", "update_scene"}


def checked_frames(frame_count: int) -> list[int]:
    """Return the video frames to check for an example with ``frame_count`` animation frames."""
    video_frame_count = (frame_count - 1) * DEFAULT_VIDEO_FRAME_RATE // ANIMATION_FRAME_RATE + 1
    return [round((video_frame_count - 1) * k / 3) for k in range(4)]


def frame_name(frame: int) -> str:
    return f"frame_{frame:04d}.png"


def load_rgb(path: Path) -> np.ndarray:
    return np.asarray(Image.open(path).convert("RGB")).astype(np.int16)


def ensure_formulas() -> None:
    """Render formulas.txt's pictures, which slides place, skipping the test if LaTeX is not installed.

    They are generated rather than committed; the script only renders the
    formulas that changed, so this is quick once they exist.
    """
    if shutil.which("latex") is None or shutil.which("dvipng") is None:
        pytest.skip("rendering the slide's formulas needs latex and dvipng")
    result = subprocess.run(
        [sys.executable, str(PROJECT_ROOT / "scripts" / "generate_formulas.py")],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        timeout=600,
    )
    assert result.returncode == 0, f"generate_formulas.py failed:\n{result.stdout}\n{result.stderr}"


def ensure_cover() -> None:
    """Compose the cover's picture, which slide 0.00 shows, if it is missing.

    Like the formulas, it is generated rather than committed: from three
    animations' frames, by ``scripts/generate_cover.py``.
    """
    if (PROJECT_ROOT / "picture-gen" / "cover.png").exists():
        return
    result = subprocess.run(
        [sys.executable, str(PROJECT_ROOT / "scripts" / "generate_cover.py")],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        timeout=600,
    )
    assert result.returncode == 0, f"generate_cover.py failed:\n{result.stdout}\n{result.stderr}"


def ensure_latex_labels() -> None:
    """Skip the test if the tools typesetting labels with math (see ``spacetime_lab.latex_text``) are not installed."""
    for tool in ("xelatex", "pdftocairo"):
        if shutil.which(tool) is None:
            pytest.skip(f"typesetting labels with math needs {tool}")


def render_frames(example: str, frames: list[int], artifacts_root: Path) -> Path:
    env = dict(os.environ)
    env[RENDER_FRAMES_ENV] = ",".join(map(str, frames))
    env[ARTIFACTS_ROOT_ENV] = str(artifacts_root)
    result = subprocess.run(
        [sys.executable, str(EXAMPLES_DIR / f"{example}.py")],
        cwd=PROJECT_ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=300,
    )
    assert result.returncode == 0, f"{example} failed:\n{result.stdout}\n{result.stderr}"
    return artifacts_root / example / "frames"


def save_diff_image(actual: np.ndarray, changed: np.ndarray, path: Path) -> None:
    faded = (255 - (255 - actual) // 4).astype(np.uint8)
    faded[changed] = (255, 0, 255)
    Image.fromarray(faded).save(path)


def test_every_example_has_frame_counts():
    examples = {p.stem for p in EXAMPLES_DIR.glob("*.py") if not p.name.startswith("_")}
    assert examples == set(FRAME_COUNTS), "add new examples to FRAME_COUNTS (and remove deleted ones)"


@pytest.mark.parametrize("example", sorted(name for name in FRAME_COUNTS if not name.startswith("slide_")))
def test_example_is_slide_ready(example):
    """Read the example's top-level names, without running it, and check it offers the slide interface."""
    tree = ast.parse((EXAMPLES_DIR / f"{example}.py").read_text(encoding="utf-8"))
    names = {node.name for node in tree.body if isinstance(node, (ast.FunctionDef, ast.ClassDef))}
    names |= {target.id for node in tree.body if isinstance(node, ast.Assign) for target in node.targets if isinstance(target, ast.Name)}
    missing = SLIDE_INTERFACE - names
    assert not missing, f"{example} lacks {sorted(missing)}; see SLIDE_INTERFACE"


@pytest.mark.parametrize("example", sorted(FRAME_COUNTS))
def test_example_frames_match_references(example, tmp_path, request):
    frames = checked_frames(FRAME_COUNTS[example])
    source = (EXAMPLES_DIR / f"{example}.py").read_text(encoding="utf-8")
    # Slides place formulas, and so may diagrams, as their labels' pictures.
    if example.startswith("slide_") or "formula(" in source:
        ensure_formulas()
    if example == "slide_0_00_cover":
        ensure_cover()
    # Labels with math, between $ signs, are typeset by XeLaTeX, which a
    # slide may show through the animations it frames.
    if example.startswith("slide_") or "$" in source:
        ensure_latex_labels()
    rendered_dir = render_frames(example, frames, tmp_path)
    reference_dir = REFERENCES_DIR / example

    if request.config.getoption("--update-references"):
        reference_dir.mkdir(parents=True, exist_ok=True)
        for stale in reference_dir.glob("*.png"):
            stale.unlink()
        for frame in frames:
            Image.open(rendered_dir / frame_name(frame)).convert("RGB").save(reference_dir / frame_name(frame), optimize=True)
        return

    failures = []
    for frame in frames:
        name = frame_name(frame)
        rendered = rendered_dir / name
        reference = reference_dir / name
        assert rendered.exists(), f"{example} did not render {name}; did its frame count change?"
        assert reference.exists(), f"missing reference {reference}; run pytest with --update-references"
        actual, expected = load_rgb(rendered), load_rgb(reference)
        changed = np.abs(actual - expected).max(axis=2) > PIXEL_TOLERANCE
        changed_count = int(changed.sum())
        if changed_count > MAX_CHANGED_PIXELS:
            output = OUTPUT_DIR / example
            output.mkdir(parents=True, exist_ok=True)
            shutil.copy(rendered, output / name)
            save_diff_image(actual.astype(np.uint8), changed, output / f"diff_{name}")
            failures.append(f"{name}: {changed_count} pixels differ (see {output})")
    assert not failures, f"{example} no longer matches its references:\n" + "\n".join(failures)
