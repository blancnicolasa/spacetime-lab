"""Slide 3.09b: an interlude, a short break once time dilation works both ways.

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
    chapter=3,
    so_far="The Minkowski metric",
    next_text="Apparent paradoxes explained",
    after_slide="slide_3_09_minkowski_transform_2",
)
FRAME_COUNT = INTERLUDE.frame_count(FRAME_RATE)


def main() -> None:
    render_interlude(ANIMATION_NAME, INTERLUDE, FRAME_RATE)


if __name__ == "__main__":
    main()
