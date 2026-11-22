"""Regenerate frames and videos for the example animations.

Runs every script under examples/ (or just the ones named on the command
line) as a subprocess, using this same Python interpreter -- so run this via
the project's own virtual environment, e.g.:

    .venv\\Scripts\\python.exe scripts\\generate_all_examples.py
    .venv\\Scripts\\python.exe scripts\\generate_all_examples.py galilean_transform_1 minkowski_twin_paradox
    .venv\\Scripts\\python.exe scripts\\generate_all_examples.py --narrated slide_3_11_twin_paradox

With ``--narrated``, each narrated slide is timed as in the video, by its
published beats, ``narration/<slide>.beats.json`` (see
``discover_spacetime.narration``), without the voice: its silent video
lasts as long as its narrated one. ``--fps 30`` renders the full-quality
videos instead of the 10 fps drafts.

Each example is run sequentially (dearpygui opens a real OS window per
process, so running many at once has not been tried and is not assumed
safe). Output from each example is captured and only printed if that example
fails, to keep a full run's output readable; a summary table and a non-zero
exit code are given at the end if anything failed.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
import time
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
EXAMPLES_DIR = PROJECT_ROOT / "examples"
NARRATION_DIR = PROJECT_ROOT / "narration"
# The environment variable an animation reads its beats' timing file from
# (spacetime_lab.narration.NARRATION_ENV).
NARRATION_ENV = "SPACETIME_LAB_NARRATION"


def discover_examples() -> list[Path]:
    """Return every example script, sorted, skipping private/helper files."""
    return sorted(p for p in EXAMPLES_DIR.glob("*.py") if not p.name.startswith("_"))


def resolve_selection(names: list[str]) -> list[Path]:
    """Return the example scripts matching the given names (with or without .py)."""
    available = {p.stem: p for p in discover_examples()}
    selected = []
    for name in names:
        stem = name[:-3] if name.endswith(".py") else name
        if stem not in available:
            known = ", ".join(sorted(available))
            raise SystemExit(f"Unknown example '{name}'. Available examples: {known}")
        selected.append(available[stem])
    return selected


def run_example(script: Path, narrated: bool = False, fps: int | None = None) -> tuple[bool, float, str]:
    """Run one example script; return (succeeded, elapsed_seconds, captured_output).

    With ``narrated``, a slide with published beats is timed by them.
    """
    environment = dict(os.environ)
    timing = NARRATION_DIR / f"{script.stem}.beats.json"
    if narrated and timing.exists():
        environment[NARRATION_ENV] = str(timing)
    command = [sys.executable, str(script)] + ([] if fps is None else ["--fps", str(fps)])
    start = time.monotonic()
    result = subprocess.run(
        command,
        cwd=PROJECT_ROOT,
        env=environment,
        capture_output=True,
        text=True,
    )
    elapsed = time.monotonic() - start
    output = result.stdout + result.stderr
    return result.returncode == 0, elapsed, output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("names", nargs="*", help="the examples to render, e.g. minkowski_twin_paradox; all of them by default")
    parser.add_argument("--narrated", action="store_true", help="time each narrated slide as in the video, by narration/<slide>.beats.json")
    parser.add_argument("--fps", type=int, help="the videos' frame rate: 10 for drafts (the default), 30 for the final videos")
    arguments = parser.parse_args()
    scripts = resolve_selection(arguments.names) if arguments.names else discover_examples()
    if not scripts:
        print("No example scripts found.")
        raise SystemExit(1)

    print(f"Generating {len(scripts)} example(s)...\n")
    results: list[tuple[str, bool, float]] = []
    for i, script in enumerate(scripts, start=1):
        label = f"[{i}/{len(scripts)}] {script.stem}"
        print(f"{label} ...", end=" ", flush=True)
        ok, elapsed, output = run_example(script, arguments.narrated, arguments.fps)
        status = "OK" if ok else "FAILED"
        print(f"{status} ({elapsed:.1f}s)")
        if not ok:
            print(f"--- output from {script.name} ---")
            print(output.rstrip())
            print("--- end output ---\n")
        results.append((script.stem, ok, elapsed))

    print("\nSummary:")
    total_time = sum(elapsed for _, _, elapsed in results)
    failures = [name for name, ok, _ in results if not ok]
    for name, ok, elapsed in results:
        mark = "OK    " if ok else "FAILED"
        print(f"  {mark}  {elapsed:6.1f}s  {name}")
    print(f"\n{len(results) - len(failures)}/{len(results)} succeeded, total {total_time:.1f}s")

    if failures:
        print(f"Failed: {', '.join(failures)}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
