"""Slide 2.02: the Galilean transformation, one event in two observers' grids.

Slide 2.01 set up the spacetime diagram and its observers. This slide is
about the Galilean transformation

    t_B = t_A,    x_B = x_A - v_B t_A,

shown from the start, and used to convert one event E's coordinates from
observer A's grid to observer B's, B moving at v_B = 1 km/h relative to A,
and A at v_A = -1 km/h relative to B: time is the same for both, and
position shifts by the distance B has traveled. That the transformation is
a shear is left to slide 2.03.

Chapter 2, slide 2 of the video. The slide plays ``galilean_event_a`` and
``galilean_event_b`` side by side, on their shared timeline, in the series'
slide style (see ``discover_spacetime.slides``): the navy band with the title,
"The Galilean transformation", and the chapters, Galilean spacetime current;
A's grid on the left and B's in the middle, each under its observer's name,
in its color, and each showing from the start the other observer's
velocity and E, with its guides and coordinates; and on the right, the
transformation, with below it the key points of the narration, bulleted,
each appearing as the narration reaches it, on the animations' own beats.
As the narration turns to a grid, "On the left" and then "On the right",
that grid is lifted, a little larger over a soft shadow, until it says
that both show the same event:

1. this is the Galilean transformation -- with both grids and the formula;
2. it turns A's coordinates into B's;
3. time is the same for A and B -- as the first equation turns bold;
4. position shifts by the distance B traveled -- as the second one
   does.

Then the computation happens in place, each step cross-fading into the
next: x_A takes its value, 3, as x_A pulses in A's grid; then t_A, 2, as
t_A pulses; then v_B, 1, as v_B pulses; the substituted formula,
x_B = 3 - 1 * 2 and t_B = 2, holds for the narration; the result replaces
it, x_B = 1 km and t_B = 2 h, as B's coordinates pulse: the drawing matches
the formula. After a hold, the general formula returns. All the steps share
one height, so they stay aligned.
"""

from __future__ import annotations

from pathlib import Path

import galilean_event_a as event_a
import galilean_event_b as event_b

from spacetime_lab import FADE_SECONDS, AnimationRenderer, Keyframes, fade_in, smoothstep
from discover_spacetime import references
from spacetime_lab.geometry import FORMULA_DIR, Label, formula, picture_size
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
    lifted_panel,
    reference_footer,
)

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = event_a.FRAME_RATE
FRAME_COUNT = event_a.FRAME_COUNT

CHAPTER = 2
TITLE = "The Galilean transformation"

# The two grids side by side on the left, each under its observer's name,
# centered in the height below the band; on the right, the transformation,
# level with the names, and the key points below it.
DIAGRAM_SIZE = 570
DIAGRAM_GAP = 30
CAPTION_SIZE = 30
CAPTION_HEIGHT = 50
DIAGRAM_TOP = BAND_HEIGHT + (SLIDE_HEIGHT - BAND_HEIGHT - CAPTION_HEIGHT - DIAGRAM_SIZE) // 2 + CAPTION_HEIGHT
CAPTION_Y = DIAGRAM_TOP - CAPTION_HEIGHT
LEFT_X = MARGIN
RIGHT_X = LEFT_X + DIAGRAM_SIZE + DIAGRAM_GAP
POINTS_X = RIGHT_X + DIAGRAM_SIZE + 50
FORMULA_X = POINTS_X + 40
FORMULA_Y = CAPTION_Y
FORMULA_GAP = 50
POINTS_Y = FORMULA_Y + picture_size(FORMULA_DIR / "galilean_transformation.png")[1] + FORMULA_GAP
# How many key points fit, the last one's text ending above the grids' bottom;
# the list scrolls up once it holds more.
POINTS_WINDOW = int((DIAGRAM_TOP + DIAGRAM_SIZE - POINTS_Y - POINT_SIZE * 1.2) // POINT_SPACING) + 1

# Key points the narration explains over a few sentences, each on its own
# cue; without narration, between the beats around them.
GALILEO_START = beat("galileo", event_a.DIAGRAMS_START + 1.5, earliest=event_a.DIAGRAMS_START)
NEWTON_START = beat("newton", GALILEO_START + 1.0, earliest=GALILEO_START)
POWERFUL_START = beat("powerful", event_a.GENERAL_START + 1.5, earliest=event_a.GENERAL_START)

# The grid the narration turns to is lifted, A's on "On the left", B's on
# "On the right", until both show the same event; without narration, a
# moment before each observer is said to be at rest.
LEFT_FOCUS_START = beat("left", event_a.A_REST_START - 2.0)
RIGHT_FOCUS_START = beat("right", event_a.B_REST_START - 2.0)

# The key points, each appearing on its beat of the animations' timeline.
POINTS = [
    (event_a.DIAGRAMS_START, r"This is the Galilean transformation$^{1}$"),
    (GALILEO_START, r"Same laws for all inertial observers$^{2}$"),
    (NEWTON_START, r"It applies to Newton's absolute time$^{3}$"),
    (event_a.EVENT_START, "Both diagrams show the same event E"),
    (event_a.COORDINATES_START, "It turns A's coordinates into B's"),
    (event_a.TIME_START, "Same time for A and B: absolute time"),
    (event_a.SHIFT_START, "Position shifts by the distance B traveled"),
    (event_a.RESULT_START, "B's grid shows what the formula gives"),
    (POWERFUL_START, "Looks trivial, yet extremely powerful"),
]

# The works the narration names, at the slide's bottom, each group with the
# key point that refers to it.
# Frank named the transformation after Galileo, who stated its principle.
REFERENCES = [
    (GALILEO_START, [references.FRANK_1909, references.GALILEI_1632]),
    (NEWTON_START, [references.NEWTON_1687]),
]

# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   This,
#   is the Galilean transformation,
#   [named in honor] of Galileo,
#   who stated that the laws of motion
#   are the same for all inertial observers.
#   .
#   It [applies to Newton's] understanding of absolute time.
#   .
#   [On the left], spacetime from observer A's point of view:
#   .
#   A [is at rest], and B moves at one kilometer per hour.
#   .
#   They meet at the origin.
#   .
#   [On the right], the same spacetime from point of view of B:
#   .
#   [now] B is at rest, and A moves the other way.
#   .
#   [Both show the same] event E: one place, at one time.
#   .
#   The [transformation turns] A's coordinates into the ones in B.
#   .
#   [The first equation] means that time is the same for both observers.
#   .
#   This is what we mean by absolute time.
#   .
#   [The second equation] says that the position in B
#   is the position in A, shifted by the distance B has traveled.
#   .
#   Let's compute it for E.
#   [Its position] is three kilometers,
#   [its time] is two hours,
#   and the [Velocity of] B is one kilometer per hour.
#   .
#   So x B is three, minus one times two,
#   and t B is two.
#   .
#   [In the grid of] B,
#   E is at one kilometer and two hours,
#   exactly what the formula gives.
#   .
#   And it [works the same way] for any event.
#   .
#   [This transformation is] so simple
#   that turning coordinates from one inertial observer to another
#   may look trivial. Yet it is extremely powerful:
#   we will derive the core properties of spacetime from it.
#   .
#
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid the observers' and coordinates' names,
# such as "B", often heard as "p", and "x B", which the transcription may
# write as one word, and numbers, which it may write as digits.
CUES = {
    "galileo": "named in honor",
    "newton": "applies to newton's",
    "left": "on the left",
    "a_rest": "is at rest",
    "right": "on the right",
    "b_rest": "now",
    "same_event": "both show the same",
    "coordinates": "transformation turns",
    "time": "first equation",
    "shift": "second equation",
    "x_value": "its position",
    "t_value": "its time",
    "v_value": "velocity of",
    "result": "in the grid of",
    "general": "works the same way",
    "powerful": "this transformation is",
}


def shown(start: float, end: float) -> Keyframes:
    """Return an opacity track that fades in at ``start`` and out at ``end``, so the next step can fade in in its place."""
    return Keyframes(0.0).hold(start).to(1.0, FADE_SECONDS, ease=smoothstep).hold(end - start - FADE_SECONDS).to(0.0, FADE_SECONDS, ease=smoothstep)


# The transformation's steps, in place, each cross-fading into the next: the
# formula, from the start; its first equation in bold, then its second, as
# the narration explains each; x_A, t_A and v_B replaced by their values one
# after the other; the result; and the formula again.
STEPS = [
    ("galilean_transformation", shown(event_a.DIAGRAMS_START, event_a.TIME_START)),
    ("galilean_time_emphasis", shown(event_a.TIME_START, event_a.SHIFT_START)),
    ("galilean_shift_emphasis", shown(event_a.SHIFT_START, event_a.X_START)),
    ("galilean_x", shown(event_a.X_START, event_a.T_START)),
    ("galilean_t", shown(event_a.T_START, event_a.V_START)),
    ("galilean_values", shown(event_a.V_START, event_a.RESULT_START)),
    ("galilean_result", shown(event_a.RESULT_START, event_a.GENERAL_START)),
    ("galilean_transformation", fade_in(event_a.GENERAL_START)),
]


# How lifted each grid is, A's and B's, from 0 at rest to 1 in focus.
LIFTS = [shown(LEFT_FOCUS_START, RIGHT_FOCUS_START), shown(RIGHT_FOCUS_START, event_a.EVENT_START)]


def captions(opacity: float) -> list[Label]:
    """Return the grids' captions, each observer's name in its color, over its grid."""
    return [
        Label(LEFT_X, CAPTION_Y, "Observer A's grid", text_size=CAPTION_SIZE, color=event_a.A_COLOR, opacity=opacity),
        Label(RIGHT_X, CAPTION_Y, "Observer B's grid", text_size=CAPTION_SIZE, color=event_a.B_COLOR, opacity=opacity),
    ]


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        title="The Galilean Transformation",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        diagrams = [
            animation.add_diagram(
                x_range=event_a.X_RANGE, t_range=event_a.T_RANGE,
                pos=(left, DIAGRAM_TOP), size=(DIAGRAM_SIZE, DIAGRAM_SIZE),
            )
            for left in (LEFT_X, RIGHT_X)
        ]
        scene_a = event_a.build_scene()
        scene_b = event_b.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            shadows = []
            for diagram, left, lift in zip(diagrams, (LEFT_X, RIGHT_X), LIFTS):
                pos, size, shadow = lifted_panel((left, DIAGRAM_TOP), (DIAGRAM_SIZE, DIAGRAM_SIZE), lift.at(seconds))
                diagram.set_frame(pos, size)
                shadows += shadow
            animation.render(
                event_a.update_scene(scene_a, seconds),
                event_b.update_scene(scene_b, seconds),
                slide_labels=band_labels + captions(event_a.DIAGRAMS_OPACITY.at(seconds)) + key_points(POINTS, seconds, POINTS_X, POINTS_Y, window=POINTS_WINDOW) + reference_footer(REFERENCES, seconds),
                slide_pictures=[formula(name, FORMULA_X, FORMULA_Y, opacity=opacity.at(seconds)) for name, opacity in STEPS],
                slide_shapes=band_shapes + shadows,
            )


if __name__ == "__main__":
    main()
