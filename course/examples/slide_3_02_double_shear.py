"""Slide 3.02: the double shear, a natural first try at keeping the light cone, which fails.

Slide 3.01 found the way out of the Galilean puzzle: tilt simultaneity too.
The transformation that does so is the double shear, the Galilean shear
applied to time as well as to space. It keeps each light ray on itself;
but counter-sheared until B, at 0.6c, stands vertical, B's grid comes out
too small, its lines 0.64 apart against the grey grid's 1. Not the expected
result: scaling is its first problem -- and a second one is coming.

Chapter 3, slide 2 of the video. The slide frames ``double_shear_transform_1``,
played as it is, in the series' standard layout (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title, "The
double shear", and the chapters, Minkowski spacetime current; the diagram on
the left; and on the right, the Galilean transformation, as a matrix, time
first, with c = 1 as on slide 3.01, as the headline; below it, the double
shear, in the same form; and below that the key points of the narration,
bulleted, each appearing on its beat:

1. it is natural to try the double shear transform -- as it appears;
2. let's show B's grid -- as it appears;
3. and start shearing in both directions -- after a pause for the
   narration, as the view counter-shears;
4. not the expected result -- once B stands vertical;
5. scaling is the first problem -- as B's ticks pulse against the grey
   grid's lines;
6. and a second one is coming -- leading to slide 3.03.
"""

from __future__ import annotations

from pathlib import Path

import double_shear_transform_1 as shear

from spacetime_lab import AnimationRenderer
from spacetime_lab.narration import beat
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = shear.FRAME_RATE
FRAME_COUNT = shear.FRAME_COUNT

CHAPTER = 3
TITLE = "The double shear"

# A's coordinates, the vector both transformations act on, time first.
A_COORDINATES = r"\begin{bmatrix} t_A \\ x_A \end{bmatrix}"
B_COORDINATES = r"\begin{bmatrix} t_B \\ x_B \end{bmatrix}"

# The headline: the Galilean transformation, as in chapter 2.
HEADLINE = [
    (
        shear.B_START,
        r"\textbf{Galilean transformation}\\[15.6pt] $" + B_COORDINATES + r" = "
        r"\begin{bmatrix} 1 & 0 \\ -v_B & 1 \end{bmatrix}" + A_COORDINATES + "$",
    ),
]

# Below it, the double shear: the same shear, applied to time too.
DOUBLE_SHEAR = [
    (shear.DOUBLE_SHEAR_START, r"\textbf{Double shear}"),
    (shear.DOUBLE_SHEAR_START, "$" + B_COORDINATES + r" = \begin{bmatrix} 1 & -v_B \\ -v_B & 1 \end{bmatrix}" + A_COORDINATES + "$"),
]
POINTS_GAP = 50

# A key point held back by its animation step appears on its cue all the
# same: the beat read without its earliest, the narration's own time.
NOT_EXPECTED_POINT = beat("not_expected", shear.NOT_EXPECTED_START)

# The key points, each appearing on its beat of the animation's timeline.
POINTS = [
    (shear.DOUBLE_SHEAR_START, "It is natural to try the double shear transform"),
    (shear.GRID_START, "Let's show B's grid"),
    (shear.COUNTER_START, "And start shearing in both directions"),
    (NOT_EXPECTED_POINT, "Not the expected result"),
    (shear.SCALING_START, "Scaling is the first problem"),
    (shear.SECOND_PROBLEM_START, "And a second one is coming"),
]


# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   Here is observer B again,
#   moving at zero point six times the speed of light,
#   over the grid and the light cone of A.
#   We are looking for a transformation
#   that keeps the light cone in place.
#   .
#   [It is natural] to try the double shear:
#   the Galilean shear, applied to time as well as to space.
#   In its matrix, minus v B now appears in the first row too.
#   It keeps each light ray on itself.
#   .
#   [Let's show] the grid of B:
#   the grey grid, double sheared.
#   .
#   [Now let's] shear the whole picture back, in both directions,
#   until B stands upright: the point of view of B.
#   .
#   [Not the expected] result.
#   The grid of B is square again,
#   but it is too small.
#   .
#   [Look at the ticks] of B on its time axis:
#   they are only zero point six four light-years apart,
#   where the grey grid's lines are one apart.
#   Scaling is the first problem.
#   .
#   And a [second one is coming]:
#   let's see what the double shear does to distances.
#   .
#
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid the observers' names, such as "B",
# often heard as "p", numbers, which the transcription may write as digits,
# and "shear", which it may hear as "sheer".
CUES = {
    "double_shear": "it is natural",
    "grid": "let's show",
    "counter": "now let's",
    "not_expected": "not the expected",
    "scaling": "look at the ticks",
    "second_problem": "second one is coming",
}


def main() -> None:
    layout = StandardLayout(HEADLINE)
    double_shear = layout.stack(DOUBLE_SHEAR)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="The Double Shear",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(x_range=shear.X_RANGE, t_range=shear.T_RANGE, pos=layout.diagram_pos, size=(layout.diagram_size,) * 2)
        scene = shear.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(
                shear.update_scene(scene, seconds),
                slide_labels=band_labels + layout.key_points(POINTS, seconds, top=double_shear.bottom + POINTS_GAP),
                slide_pictures=layout.headline_pictures(seconds) + double_shear.pictures(seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
