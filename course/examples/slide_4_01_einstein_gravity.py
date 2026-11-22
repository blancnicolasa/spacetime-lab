"""Slide 4.01: Einstein's gravity, the opening of the chapter on Schwarzschild spacetime.

Chapter 3 ended with acceleration in Minkowski spacetime. This slide opens
chapter 4 with its question and its history: a free-falling observer feels
no acceleration, unlike one in an accelerating car, which told Einstein
that Newton's gravity was missing something (1907); his general theory of
relativity, in short, mass and energy curving spacetime, its field
equations giving a spacetime metric (1915); and Karl Schwarzschild's first
exact solution, the Schwarzschild metric (1916). It closes on the chapter's
goal: why observers at rest on a planet's surface are accelerating in
spacetime, while free-falling observers are not.

Chapter 4, slide 1 of the video, in the series' standard layout (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title,
"Einstein's gravity", and the chapters, Schwarzschild spacetime current;
on the left, as an illustration, ``schwarzschild_free_fall_intro``, a copy
of ``schwarzschild_parallel_transport_1`` for this slide to adapt,
a free-falling worldline built step by step in the Schwarzschild metric,
played from the narration's cue that points at it, in the animation's own
orientation, the horizon on the right; on the right, the key points of the
narration, each appearing on its cue, the three works it names cited at the
slide's bottom.

Nothing of the construction is explained here: the chapter's later slides
do that. A first draft, to refine.
"""

from __future__ import annotations

from pathlib import Path

import schwarzschild_free_fall_intro as transport

from spacetime_lab import FADE_SECONDS, AnimationRenderer, frame_count
from discover_spacetime import references
from spacetime_lab.narration import beat, ending
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band, reference_footer

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = transport.FRAME_RATE

CHAPTER = 4
TITLE = "Einstein's gravity"

# The animation's length, in seconds, played once from its cue.
TRANSPORT_SECONDS = transport.FRAME_COUNT / transport.FRAME_RATE

# The timeline, in seconds, following the narration: each key point on its
# cue; the animation plays from the cue that points at it.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the point before it has faded in; and the slide ends a
# moment after the voice, or when the animation has played, whichever is
# later.
POINT_SECONDS = 6.0
PRECISION_START = beat("precision", 0.5, earliest=0.0)
FREE_FALL_START = beat("free_fall", PRECISION_START + POINT_SECONDS, earliest=PRECISION_START + FADE_SECONDS)
CURVED_START = beat("curved", FREE_FALL_START + POINT_SECONDS, earliest=FREE_FALL_START + FADE_SECONDS)
SOLUTION_START = beat("solution", CURVED_START + POINT_SECONDS, earliest=CURVED_START + FADE_SECONDS)
ILLUSTRATION_START = beat("illustration", SOLUTION_START + POINT_SECONDS, earliest=SOLUTION_START + FADE_SECONDS)
GOAL_START = beat("goal", ILLUSTRATION_START + POINT_SECONDS, earliest=ILLUSTRATION_START + FADE_SECONDS)
END = ending(max(GOAL_START + POINT_SECONDS, ILLUSTRATION_START + TRANSPORT_SECONDS), earliest=ILLUSTRATION_START + TRANSPORT_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)

# The key points, each appearing on its beat, the works the narration names
# marked with their numbers.
POINTS = [
    (PRECISION_START, "Special relativity: far more precise than Newton"),
    (FREE_FALL_START, r"Free fall feels like no acceleration at all$^{1,2}$"),
    (CURVED_START, r"Mass and energy curve spacetime$^{3}$"),
    (SOLUTION_START, r"Schwarzschild found the first exact solution$^{4}$"),
    (ILLUSTRATION_START, "A free-falling worldline, built step by step"),
    (GOAL_START, "Free fall is straight in spacetime; rest is not"),
]

# The works the narration names, at the slide's bottom, each with the key
# point that refers to it.
REFERENCES = [
    (FREE_FALL_START, [references.EINSTEIN_1907, references.EINSTEIN_1920]),
    (CURVED_START, [references.EINSTEIN_1915]),
    (SOLUTION_START, [references.SCHWARZSCHILD_1916]),
]

# The narration's script, a first draft; each "." marks a pause, and
# [brackets] mark the cues:
#
#   .
#   [Special relativity] describes nature far more precisely
#   than Newton's mechanics.
#   Yet Einstein was not satisfied.
#   .
#   [He realized] that something was missing in Newton's gravity:
#   a free-falling observer feels no acceleration at all,
#   unlike an observer in an accelerating car.
#   He later called it the happiest thought of his life.
#   .
#   [It took him] eight more years to complete his general theory of relativity.
#   In short, mass and energy curve spacetime.
#   His field equations, once solved, give the metric of that spacetime.
#   .
#   [They are so complex] that Einstein himself only found approximate solutions.
#   A few weeks after he published them,
#   Karl Schwarzschild found the first exact one,
#   while serving as a German soldier on the Russian front,
#   during World War I.
#   It is known as the Schwarzschild metric.
#   .
#   [On screen], an observer falls freely in this metric,
#   its worldline built step by step, crossing the worldline
#   of an observer at rest.
#   .
#   [The goal of this chapter] is to understand this picture:
#   why the worldline of the free-falling observer,
#   curved on the diagram, is the straight one in spacetime,
#   while the vertical worldline of an observer at rest is not.
#   .
#
# The narration's cues: for each of the slide's beats, the phrase at whose
# first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``).
CUES = {
    "precision": "special relativity",
    "free_fall": "he realized",
    "curved": "it took him",
    "solution": "they are so complex",
    "illustration": "on screen",
    "goal": "the goal of this chapter",
}


def transport_seconds(seconds: float) -> float:
    """Return the animation's time at the slide's ``seconds``: still at its start until its cue, then playing, and held at its end."""
    return min(max(seconds - ILLUSTRATION_START, 0.0), TRANSPORT_SECONDS - 1.0 / FRAME_RATE)


def main() -> None:
    layout = StandardLayout(references=REFERENCES)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="Einstein's Gravity",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(
            x_range=transport.X_RANGE, t_range=transport.T_RANGE, pos=layout.diagram_pos, size=(layout.diagram_size,) * 2,
            orientation=transport.ORIENTATION, level_count=transport.LEVEL_COUNT,
        )
        scene = transport.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(
                transport.update_scene(scene, transport_seconds(seconds)),
                slide_labels=band_labels + layout.key_points(POINTS, seconds) + reference_footer(REFERENCES, seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
