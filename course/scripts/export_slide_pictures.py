"""Render the slide index's pictures: each slide as it stands at the end of each beat, timed as in the video.

    python scripts/export_slide_pictures.py                            # every slide, about an hour
    python scripts/export_slide_pictures.py slide_3_11_twin_paradox    # one slide

For each section of a slide (see ``discover_spacetime.slide_index``), one
frame is rendered, at full size, just before the section ends: a narrated
slide is timed by its published beats, so each picture shows what the
video shows at that moment. The frames are rendered into a scratch folder
under ``artifacts/`` and saved, reduced to a palette of 256 colors, as
``slides/<slide>/<nn>_<beat>.png``, replacing the slide's earlier
pictures. A beat that leaves the slide as it was, such as a pulse, saves
no picture of its own but shows the one before (see
``SAME_PICTURE_PIXELS``); ``slides/<slide>/pictures.json`` records which
picture each beat shows. Then run ``scripts/export_slide_index.py`` to write the pages.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))
sys.path.insert(0, str(PROJECT_ROOT / "examples"))

from spacetime_lab.animation import ARTIFACTS_ROOT_ENV  # noqa: E402
from spacetime_lab.artifacts import resolve_artifact_dir  # noqa: E402
from spacetime_lab.narration import NARRATION_ENV  # noqa: E402
from discover_spacetime.narration import timing_file  # noqa: E402
from discover_spacetime.slide_index import (  # noqa: E402
    INDEX_DIR,
    PIXEL_TOLERANCE,
    SAME_PICTURE_PIXELS,
    load,
    timeline,
    write_pictures,
)

# The video's frame rate: a picture's frame is its time at this rate.
FRAME_RATE = 30
SCRATCH_ROOT = Path("artifacts/slide_pictures")


def export(slide: str, place: tuple[float, float]) -> int:
    """Render and save the pictures of ``slide``; return how many."""
    sections = load(slide, place).sections
    frames = [int(section.picture_seconds * FRAME_RATE) for section in sections]
    environment = dict(os.environ, **{ARTIFACTS_ROOT_ENV: str(SCRATCH_ROOT)})
    if timing_file(slide).exists():
        environment[NARRATION_ENV] = str(timing_file(slide))
    command = [sys.executable, f"examples/{slide}.py", "--fps", str(FRAME_RATE), "--frames", ",".join(map(str, sorted(set(frames))))]
    result = subprocess.run(command, cwd=PROJECT_ROOT, env=environment, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"{slide} failed:\n{result.stdout}{result.stderr}")
    rendered = PROJECT_ROOT / resolve_artifact_dir(slide, "frames", SCRATCH_ROOT)
    folder = INDEX_DIR / slide
    folder.mkdir(parents=True, exist_ok=True)
    for stale in folder.glob("*.png"):
        stale.unlink()
    shown, kept, kept_grey = {}, None, None
    for section, frame in zip(sections, frames):
        picture = Image.open(rendered / f"frame_{frame:04d}.png").convert("RGB")
        grey = np.asarray(picture.convert("L"), dtype=np.int16)
        if kept_grey is not None and (np.abs(grey - kept_grey) > PIXEL_TOLERANCE).sum() <= SAME_PICTURE_PIXELS:
            shown[section.name] = kept
            continue
        picture.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(folder / section.picture, optimize=True)
        shown[section.name], kept, kept_grey = section.picture, section.picture, grey
    write_pictures(slide, shown)
    return len(set(shown.values())), len(sections)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("slides", nargs="*", help="the slides to export, by name; all by default")
    args = parser.parse_args()
    places = timeline()
    unknown = [slide for slide in args.slides if slide not in places]
    if unknown:
        raise SystemExit(f"Not a slide of the video: {', '.join(unknown)}")
    chosen = args.slides or list(places)
    for done, slide in enumerate(chosen, 1):
        saved, beats = export(slide, places[slide])
        print(f"[{done}/{len(chosen)}] {slide}: {saved} pictures for {beats} beats", flush=True)


if __name__ == "__main__":
    main()
