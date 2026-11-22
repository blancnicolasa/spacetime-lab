"""Write the references section of the video's YouTube description, from the slides' own citations.

    python scripts/generate_references.py

Every slide citing works in its footer (its ``REFERENCES``, see
``discover_spacetime.slides.reference_footer``) gets a heading, its number and
title, and its citations below, numbered as the slide numbers them on
screen, so a viewer pausing on a superscript finds it in the description.
The text is plain, as a YouTube description shows no formatting, and is
written to artifacts/youtube_references.txt and printed. Run it again
whenever a slide's citations change.

YouTube descriptions hold at most 5000 characters: the script warns when
the section alone comes near that.
"""

from __future__ import annotations

import importlib
import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
EXAMPLES_DIR = PROJECT_ROOT / "examples"
OUTPUT = PROJECT_ROOT / "artifacts" / "youtube_references.txt"
DESCRIPTION_LIMIT = 5000

sys.path.insert(0, str(PROJECT_ROOT / "src"))
sys.path.insert(0, str(EXAMPLES_DIR))

SLIDE_NAME = re.compile(r"slide_(\d+)_(\d+)_\w+")


def slide_sections() -> list[str]:
    """Return one section per slide that cites works: its number and title, then its citations, numbered as on screen."""
    sections = []
    for path in sorted(EXAMPLES_DIR.glob("slide_*.py")):
        match = SLIDE_NAME.fullmatch(path.stem)
        if match is None or "REFERENCES" not in path.read_text(encoding="utf-8"):
            continue
        slide = importlib.import_module(path.stem)
        citations = [citation for _start, group in getattr(slide, "REFERENCES", []) for citation in group]
        if not citations:
            continue
        chapter, number = int(match.group(1)), int(match.group(2))
        title = getattr(slide, "TITLE", path.stem)
        lines = [f"{chapter}.{number:02d} {title}"]
        lines += [f"  {index}. {citation}" for index, citation in enumerate(citations, start=1)]
        sections.append("\n".join(lines))
    return sections


def main() -> None:
    text = "References, numbered as on each slide\n\n" + "\n\n".join(slide_sections()) + "\n"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    print(text)
    print(f"Written to {OUTPUT} ({len(text)} characters).")
    if len(text) > 0.8 * DESCRIPTION_LIMIT:
        print(f"Warning: a YouTube description holds at most {DESCRIPTION_LIMIT} characters.")


if __name__ == "__main__":
    main()
