"""Slide 4.06: Newton's apple, the twin paradox on its head.

Slide 4.05 showed that a free-falling worldline takes the most proper time.
This slide closes the chapter with it: Newton stands on a planet's
surface, at rest on the grid, and throws an apple straight up; it rises,
slows and falls back into his hand. A dot marks each unit of proper time
on each worldline: when they meet again, the apple is older, eight dots
against seven. The apple flew freely, along a geodesic; Newton did not:
the ground keeps pushing him off his, and that push is his acceleration in
spacetime, the weight he feels. It is the twin paradox on its head: the
one who stays put comes back younger, as staying put on a planet means
accelerating. Einstein's happiest thought, from slide 4.01, said it from
the start: a falling observer feels no acceleration.

Chapter 4, slide 6 of the video, in the series' standard layout (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title,
"Newton's apple", and the chapters, Schwarzschild spacetime current; on the
left, ``schwarzschild_newtons_apple_1``, played on the narration's beats;
on the right, the headline, Einstein's papers on the happiest thought cited
at the slide's bottom as the narration recalls it, and below it the key
points of the narration, each appearing on its cue. A first draft, to
refine.
"""

from __future__ import annotations

from pathlib import Path

import schwarzschild_newtons_apple_1 as apple

from spacetime_lab import FADE_SECONDS, AnimationRenderer, frame_count
from discover_spacetime import references
from spacetime_lab.narration import beat, ending
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band, reference_footer

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = apple.FRAME_RATE

CHAPTER = 4
TITLE = "Newton's apple"

# The headline: the chapter's answer.
HEADLINE = [(0.5, r"\textbf{Newton accelerates}\\[15.6pt] The apple, in free fall, ages more")]

# The key points the narration makes between and after the animation's
# beats, each on its cue; without narration, a moment after the beat
# before.
DOTS_START = beat("dots", apple.THROW_START + 6.0, earliest=apple.THROW_START + FADE_SECONDS)
FREE_START = beat("free", apple.CATCH_START + 5.0, earliest=apple.CATCH_START + FADE_SECONDS)
PUSH_START = beat("push", FREE_START + 6.0, earliest=FREE_START + FADE_SECONDS)
TWIN_START = beat("twin", PUSH_START + 6.0, earliest=PUSH_START + FADE_SECONDS)
HAPPY_START = beat("happy", TWIN_START + 8.0, earliest=TWIN_START + FADE_SECONDS)
END = ending(max(apple.END, HAPPY_START + 8.0), earliest=max(apple.CATCH_START + apple.PULSE_SECONDS, HAPPY_START + FADE_SECONDS))
FRAME_COUNT = frame_count(END, FRAME_RATE)

# The key points, each appearing on its beat.
POINTS = [
    (apple.NEWTON_START, "Newton, at rest on the planet's surface"),
    (apple.THROW_START, "He throws an apple up, and catches it again"),
    (DOTS_START, "Each dot: one unit of proper time"),
    (apple.CATCH_START, "The apple comes back older: eight dots against seven"),
    (FREE_START, "The apple follows a geodesic: the most proper time"),
    (PUSH_START, "The ground's push is Newton's acceleration"),
    (TWIN_START, "Twin paradox on its head: staying put accelerates"),
    (HAPPY_START, r"Free fall feels like no acceleration at all$^{1,2}$"),
]

# Einstein's happiest thought, cited as the narration recalls it, as on
# slide 4.01.
REFERENCES = [(HAPPY_START, [references.EINSTEIN_1907, references.EINSTEIN_1920])]

# The narration's script, a first draft; each "." marks a pause, and
# [brackets] mark the cues:
#
#   .
#   [Newton stands] on the surface of a planet:
#   his worldline is vertical, at rest on the grid.
#   .
#   [He throws an apple] straight up.
#   The apple rises, slows down, and falls back into his hand.
#   [Each dot] marks one unit of proper time, on each worldline.
#   .
#   [When the apple is back], it is older than Newton:
#   eight dots for the apple, seven for Newton.
#   .
#   [The apple flew along] a geodesic,
#   the worldline that takes the most proper time.
#   Newton did not.
#   [The ground keeps pushing] him off his geodesic:
#   this push is his acceleration in spacetime,
#   the weight he feels in his feet.
#   .
#   [This is the twin paradox] on its head.
#   In special relativity, the twin who turned around came back younger.
#   Here, the one who stays put comes back younger:
#   on a planet, staying put means accelerating.
#   .
#   [Einstein's] happiest thought said it from the start:
#   a falling observer feels no acceleration.
#   The apple is inertial; it is Newton who accelerates.
#   .
#
# The narration's cues: for each of the slide's beats, the phrase at whose
# first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``).
CUES = {
    "newton": "newton stands",
    "throw": "he throws an apple",
    "dots": "each dot",
    "catch": "when the apple is back",
    "free": "the apple flew along",
    "push": "the ground keeps pushing",
    "twin": "this is the twin paradox",
    "happy": "einstein's",
}


def main() -> None:
    layout = StandardLayout(HEADLINE)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="Newton's Apple",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(
            x_range=apple.X_RANGE, t_range=apple.T_RANGE, pos=layout.diagram_pos, size=(layout.diagram_size,) * 2,
            orientation=apple.ORIENTATION,
        )
        scene = apple.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(
                apple.update_scene(scene, min(seconds, apple.END - 1.0 / FRAME_RATE)),
                slide_labels=band_labels + layout.key_points(POINTS, seconds) + reference_footer(REFERENCES, seconds),
                slide_pictures=layout.headline_pictures(seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
