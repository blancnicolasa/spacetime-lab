"""Slide 2.06b: an interlude, a short break at the end of Galilean spacetime.

The card and its timing are the series' interlude (see
``discover_spacetime.interlude``); the cover's music is set to it with
``scripts/add_music.py``. No narration.
"""

from __future__ import annotations

from pathlib import Path

from discover_spacetime.interlude import Interlude, render_interlude

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30

INTERLUDE = Interlude(
    chapter=2,
    so_far="Speed is unlimited",
    next_text="Introduce a max speed",
    after_slide="slide_2_06_galilean_transformation_1",
)
FRAME_COUNT = INTERLUDE.frame_count(FRAME_RATE)


def main() -> None:
    render_interlude(ANIMATION_NAME, INTERLUDE, FRAME_RATE)


if __name__ == "__main__":
    main()
