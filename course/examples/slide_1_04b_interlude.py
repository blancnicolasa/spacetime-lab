"""Slide 1.04b: an interlude, a short break at the end of the introduction.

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
    chapter=1,
    so_far="We drew velocity as a vector in timespace",
    next_text="Explore Galilean spacetime",
    after_slide="slide_1_04_timespace_velocity",
)
FRAME_COUNT = INTERLUDE.frame_count(FRAME_RATE)


def main() -> None:
    render_interlude(ANIMATION_NAME, INTERLUDE, FRAME_RATE)


if __name__ == "__main__":
    main()
