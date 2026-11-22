"""Slide 2.03b: an interlude, a short break once the Galilean transformation is a shear.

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
    so_far="We saw the Galilean transformation as a shear",
    next_text="Spacetime velocity and our first metric!",
    after_slide="slide_2_03_galilean_shear_transform",
)
FRAME_COUNT = INTERLUDE.frame_count(FRAME_RATE)


def main() -> None:
    render_interlude(ANIMATION_NAME, INTERLUDE, FRAME_RATE)


if __name__ == "__main__":
    main()
