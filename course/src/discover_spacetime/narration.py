"""The course's narration, as published: each slide's script, and the timings of its recorded take.

The recordings themselves stay private, in ``audio/``. What the video's
timing needs from them is published in NARRATION_DIR, one pair of files
per narrated slide, from its final take (see ``scripts/export_narration.py``):

- ``<slide>.beats.json``: when each of its beats starts, and how long the
  voice lasts. Rendering the slide with it, through the
  SPACETIME_LAB_NARRATION environment variable (see
  ``spacetime_lab.narration``), gives exactly the video's timing.
- ``<slide>.words.json``: every spoken word with its start and end, in
  seconds: Whisper's timings, with the words of the slide's script.

A slide's script is the comment block in its source that starts with
"# The narration's script": the words as recorded, each cue in
[brackets], a pause as a line holding only ".".
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from spacetime_lab.narration import END_HOLD_SECONDS

COURSE_ROOT = Path(__file__).resolve().parents[2]
EXAMPLES_DIR = COURSE_ROOT / "examples"
NARRATION_DIR = COURSE_ROOT / "narration"
SCRIPT_HEADER = "# The narration's script"


def timing_file(slide: str) -> Path:
    """Return where the published beats of ``slide`` are kept."""
    return NARRATION_DIR / f"{slide}.beats.json"


def transcript_file(slide: str) -> Path:
    """Return where the published words of ``slide`` are kept."""
    return NARRATION_DIR / f"{slide}.words.json"


def slide_seconds() -> dict[str, float]:
    """Return each narrated slide's length, by name: its voice, held END_HOLD_SECONDS after it ends, as the narrated videos are."""
    return {
        path.name.removesuffix(".beats.json"): json.loads(path.read_text(encoding="utf-8"))["audio_seconds"] + END_HOLD_SECONDS
        for path in sorted(NARRATION_DIR.glob("slide_*.beats.json"))
    }


def script_lines(slide: str) -> list[str]:
    """Return the lines of the slide's narration script, without the cues' brackets, a pause as an empty line."""
    source = (EXAMPLES_DIR / f"{slide}.py").read_text(encoding="utf-8").splitlines()
    start = next(index for index, line in enumerate(source) if line.startswith(SCRIPT_HEADER))
    lines = []
    for line in source[start + 1:]:
        if not line.startswith("#   "):
            # The header may run over a few comment lines; one after the text closes the block.
            if line.startswith("#") and not lines:
                continue
            break
        text = line[4:].strip()
        lines.append("" if text == "." else text.replace("[", "").replace("]", ""))
    return lines


def narrated_slides() -> list[str]:
    """Return the slides with a narration script, in order."""
    return sorted(
        path.stem for path in EXAMPLES_DIR.glob("slide_*.py")
        if re.match(r"^slide_\d_\d{2}b?_", path.stem) and SCRIPT_HEADER in path.read_text(encoding="utf-8")
    )
