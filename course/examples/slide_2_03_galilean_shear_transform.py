"""Slide 2.03: the Galilean transformation is a shear.

Slide 2.02 used the Galilean transformation to turn A's coordinates of an
event into B's. This slide writes it as a matrix,

    [t_B, x_B] = [[1, 0], [-v_B, 1]] [t_A, x_A],

reads B's speed as an angle, v_B = tan(alpha), alpha between A's worldline
and B's, and so finds a shear, [[1, 0], [-tan(alpha), 1]]: applied to A's
diagram, it sets B's worldline upright, and E lands where the formula put it.
With B upright, B's grid is easily drawn, and the counter-shear carries it
back into A's view.

Chapter 2, slide 3 of the video. The slide frames ``galilean_shear_1``,
played as it is, in the series' slide style (see ``discover_spacetime.slides``):
the navy band with the title, "The Galilean shear", and the chapters,
Galilean spacetime current; the diagram on the left; and on the right, the
equations from the start, the matrix below them, with v_B, then with
tan(alpha) in its place, and below the matrix the key points of the
narration, bulleted, each appearing as the narration reaches it, on the
animation's own beats. The shear's:

1. the Galilean transformation, as a matrix -- as the matrix appears;
2. the speed of B is the tangent of α -- as alpha appears in the diagram;
3. the matrix is a shear by the angle α -- as tan(alpha) replaces v_B in it;
4. the worldline of B stands upright: B is at rest -- as the diagram shears;
5. time stays the same, only positions slide -- once B is upright;
6. and E lands where the formula said -- as B's coordinates of E pulse.

Then these fade, and in their place, the counter-shear's:

1. with B at rest, its grid is easy to draw -- as the narration turns to it,
   B's grid appearing in purple a sentence later;
2. now counter-shear, back to the view of A -- as the whole spacetime shears back;
3. A now sees the grid of B, leaning with B -- once A is upright again, B's grid leaning;
4. the Galilean transformation is just a shear -- the conclusion, the
   modern way to read it.
"""

from __future__ import annotations

from pathlib import Path

import galilean_shear_1 as shear

from spacetime_lab import FADE_SECONDS, AnimationRenderer, Keyframes, fade_in, fade_out, smoothstep
from spacetime_lab.geometry import FORMULA_DIR, formula, picture_size
from spacetime_lab.narration import beat
from discover_spacetime.slides import (
    BAND_HEIGHT,
    MARGIN,
    POINT_SIZE,
    POINT_SPACING,
    SLIDE_BACKGROUND,
    SLIDE_HEIGHT,
    chapter_band,
    key_points,
)

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = shear.FRAME_RATE
FRAME_COUNT = shear.FRAME_COUNT

CHAPTER = 2
TITLE = "The Galilean shear"

# The diagram fills the height below the band, on the left; beside it, the
# equations, the matrix below them, and the key points below the matrix.
DIAGRAM_TOP = BAND_HEIGHT + 50
DIAGRAM_SIZE = SLIDE_HEIGHT - DIAGRAM_TOP - 40
POINTS_X = MARGIN + DIAGRAM_SIZE + 90
FORMULA_X = POINTS_X + 40
FORMULA_GAP = 40
EQUATIONS_Y = DIAGRAM_TOP
MATRIX_Y = EQUATIONS_Y + picture_size(FORMULA_DIR / "galilean_transformation.png")[1] + FORMULA_GAP
POINTS_Y = MATRIX_Y + picture_size(FORMULA_DIR / "galilean_matrix.png")[1] + FORMULA_GAP + 10
# How many key points fit, the last one's text ending above the diagram's
# bottom; a list scrolls up once it holds more.
POINTS_WINDOW = int((DIAGRAM_TOP + DIAGRAM_SIZE - POINTS_Y - POINT_SIZE * 1.2) // POINT_SPACING) + 1

# Key points the narration explains over a few sentences, each on its own
# cue; without narration, between the beats around them.
ROWS_START = beat("rows", shear.MATRIX_START + FADE_SECONDS + 2.0, earliest=shear.MATRIX_START)
LINES_START = beat("lines", shear.SEES_START + FADE_SECONDS + 2.0, earliest=shear.SEES_START)
# The second list of points starts as the narration turns to the grid of B,
# a sentence before the grid appears; without narration, with it.
GRID_POINT_START = beat("grid_point", shear.B_GRID_START)

# The key points, each appearing on its beat of the animation's timeline: the
# shear's, which fade just before B's grid appears, and in their place the
# counter-shear's.
SHEAR_POINTS = [
    (shear.MATRIX_START, "The Galilean transformation, as a matrix"),
    (ROWS_START, "Its first row keeps time, its second shifts position"),
    (shear.ANGLE_START, "The speed of B is the tangent of α"),
    (shear.SHEAR_MATRIX_START, "The matrix is a shear by the angle α"),
    (shear.SHEAR_START, "The worldline of B stands upright: B is at rest"),
    (shear.TIME_START, "Time stays the same, only positions slide"),
    (shear.LANDED_START, "And E lands where the formula said"),
]
SHEAR_POINTS_OPACITY = fade_out(GRID_POINT_START - FADE_SECONDS)
COUNTER_POINTS = [
    (GRID_POINT_START, "With B at rest, its grid is easy to draw"),
    (shear.COUNTER_START, "Now counter-shear, back to the view of A"),
    (shear.SEES_START, "A now sees the grid of B, leaning with B"),
    (LINES_START, "Its lines: B at rest, and the time A and B share"),
    (shear.CONCLUSION_START, "The Galilean transformation is just a shear"),
]

# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   Here
#   is the diagram of observer A from the last slide,
#   with the same event E.
#   .
#   The Galilean transformation [is linear],
#   so we can write it as a matrix.
#   The column t B, x B
#   equals this matrix times the column
#   t A, x A.
#   .
#   [Its first row] keeps time:
#   one, zero.
#   .
#   Its second row shifts position:
#   minus v B, then one.
#   .
#   This matrix is a well-known transformation:
#   a shear.
#   .
#   Now, [speed represents] also an angle.
#   .
#   Call alpha
#   the angle between the worldline of A and the worldline of B.
#   .
#   The speed of B
#   is the tangent of alpha:
#   one kilometer per hour gives forty-five degrees.
#   .
#   Let's put this [into the matrix]:
#   with tangent alpha in place of v B,
#   it is a shear by the angle alpha.
#   .
#   [Let's apply] it to the diagram.
#   .
#   Every event slides along its horizontal line,
#   the further from the x axis,
#   the further it slides.
#   .
#   The worldline of B stands upright:
#   B is now at rest.
#   .
#   [Time stays] the same,
#   only positions slide.
#   .
#   And E [lands at] one kilometer
#   and two hours:
#   .
#   exactly where the formula put it on the last slide.
#   .
#   [With B at rest],
#   .
#   its grid is easy to draw:
#   [let's draw the grid] of B.
#   .
#   [Now counter-shear],
#   back to the point of view of A.
#   Everything slides back,
#   and the grid of B with it.
#   .
#   A stands [upright again],
#   and now A sees the grid of B,
#   leaning with B.
#   The [tilted lines] are observers at rest relative to B.
#   Its horizontal lines are those of A:
#   the time they share.
#   .
#   [So the Galilean] transformation is just a shear.
#   .
#   As you saw, we could draw the grid of B
#   in the coordinates of A.
#   .
#   Next, let's look more closely
#   at what an inertial frame of reference is.
#   .
#
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid the observers' names, such as "B",
# often heard as "p", numbers, which the transcription may write as digits,
# and "shear", which it may hear as "sheer".
CUES = {
    "matrix": "is linear",
    "rows": "its first row",
    "angle": "speed represents",
    "shear_matrix": "into the matrix",
    "shear": "let's apply",
    "time": "time stays",
    "landed": "lands at",
    "grid_point": "with b at rest",
    "b_grid": "let's draw the grid",
    "counter": "now counter",
    "sees": "upright again",
    "lines": "tilted lines",
    "conclusion": "so the Galilean",
}


def shown(start: float, end: float) -> Keyframes:
    """Return an opacity track that fades in at ``start`` and out at ``end``, so the next formula can fade in in its place."""
    return Keyframes(0.0).hold(start).to(1.0, FADE_SECONDS, ease=smoothstep).hold(end - start - FADE_SECONDS).to(0.0, FADE_SECONDS, ease=smoothstep)


# The formulas: the equations from the start; below them the matrix, with
# v_B, then with tan(alpha) in its place.
FORMULAS = [
    ("galilean_transformation", EQUATIONS_Y, fade_in(shear.DIAGRAM_START)),
    ("galilean_matrix", MATRIX_Y, shown(shear.MATRIX_START, shear.SHEAR_MATRIX_START)),
    ("galilean_shear", MATRIX_Y, fade_in(shear.SHEAR_MATRIX_START)),
]


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        title="The Galilean Shear",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(
            x_range=shear.X_RANGE, t_range=shear.T_RANGE,
            pos=(MARGIN, DIAGRAM_TOP), size=(DIAGRAM_SIZE, DIAGRAM_SIZE),
        )
        scene = shear.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            if seconds < GRID_POINT_START:
                points = key_points(SHEAR_POINTS, seconds, POINTS_X, POINTS_Y, opacity=SHEAR_POINTS_OPACITY.at(seconds), window=POINTS_WINDOW)
            else:
                points = key_points(COUNTER_POINTS, seconds, POINTS_X, POINTS_Y, window=POINTS_WINDOW)
            animation.render(
                shear.update_scene(scene, seconds),
                slide_labels=band_labels + points,
                slide_pictures=[formula(name, FORMULA_X, y, opacity=opacity.at(seconds)) for name, y, opacity in FORMULAS],
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
