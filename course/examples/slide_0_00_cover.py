"""Slide 0.00: the series' cover, a still picture, held for a few seconds.

The cover opens the video before the introduction: the title, "Discover
Spacetime in 1+1 Dimensions", the subtitle, "From Galileo to Einstein's
gravity", the author's byline, and three cards, one frame of an animation
per chapter of the journey -- Galilean, Minkowski and Schwarzschild
spacetime -- laid like photographs on a table. ``scripts/generate_cover.py``
composes it, from the animations' own frames, into picture-gen/cover.png;
run it again whenever one of them changes.

The slide fades the picture in and holds it, under a short piece of
music (``scripts/add_music.py``), COVER_SECONDS in all: long enough for
the music's phrase to end, its ring-out fading with the cover; on YouTube,
the first seconds decide whether a viewer stays, so the cover stays short. Nothing on it is named or explained: the
cards only show what is to come.
"""

from __future__ import annotations

from pathlib import Path

from spacetime_lab import AnimationRenderer, fade_in
from spacetime_lab.geometry import formula
from discover_spacetime.slides import SLIDE_BACKGROUND

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30

COVER_SECONDS = 10.0
FRAME_COUNT = round(COVER_SECONDS * FRAME_RATE)

COVER_OPACITY = fade_in(0.0)


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        title="Discover Spacetime",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(slide_pictures=[formula("cover", 0, 0, opacity=COVER_OPACITY.at(seconds))])


if __name__ == "__main__":
    main()
