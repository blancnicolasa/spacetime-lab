"""The Galilean transformation is a shear: B's worldline sheared upright, and back.

Slide 2.02's diagram for observer A, as it was: A at rest on the time axis,
B moving at v_B = 1 km/h, and the event E at x_A = 3 km, t_A = 2 h, with its
guides and coordinates. B's speed is an angle: the angle alpha between A's
worldline and B's, v_B = tan(alpha), 45 degrees here. The transformation's
matrix, [[1, 0], [-tan(alpha), 1]], is a shear, and this animation applies
it, then undoes it.

The grid stays fixed, square, and what is drawn on it shears,
x -> x - tan(alpha) t: every event slides along its horizontal line, time
unchanged, the further from t = 0 the further. A's worldline leans, to
-1 km/h; B's straightens upright, and alpha closes to nothing: B is at
rest. E slides from 3 km to 1 km, and on the grid, now B's, its guides read
x_B = 1 km and t_B = 2 h, what the formula computed on slide 2.02. A's
guides and coordinates, which belong to A's grid, fade as the shear starts.

With B upright, B's grid is the square one, and is easily drawn, in
purple; E, its work done, fades. Then the whole spacetime counter-shears,
B's grid with it, back to A's view: A upright again, and B's grid leaning
with B, its vertical lines B's observers at rest, its horizontal lines on
A's, the time both share.

The view, colors, event and the helpers drawing the guides, coordinates and
velocity are ``galilean_event_a``'s, so this diagram is slide 2.02's.

The animation follows the narration, one step at a time, with a pause after
each. The diagram fades in complete. Later, the angle alpha appears between
A's and B's worldlines, an arc at the origin, named alpha, with
v_B = tan(alpha) beside it. Then the shear, B's velocity following it
down to 0 as B stands upright, after which B's guides and coordinates fade
in on the grid and pulse; B's grid, as E fades; and the counter-shear, B's
velocity back up to 1.
"""

from __future__ import annotations

import math
from pathlib import Path

import galilean_event_a as event

from spacetime_lab import (
    FADE_SECONDS,
    PULSE_SECONDS,
    AnimationRenderer,
    Keyframes,
    Observer,
    ParametricCurve,
    angle_mark,
    event_marker,
    fade_in,
    fade_out,
    frame_count,
    pulse,
    rest_frame_observer,
    smoothstep,
)
from spacetime_lab.geometry import DARK_GREY, Label
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = event.FRAME_RATE
# The view, for this animation and for any slide showing it: slide 2.02's.
X_RANGE = event.X_RANGE
T_RANGE = event.T_RANGE

ANGLE_COLOR = DARK_GREY
# B's grid: B's purple, light enough to read as a grid over A's, not as
# worldlines, and thicker than A's, for its color to show.
B_GRID_COLOR = [*event.B_COLOR, 100]
B_GRID_THICKNESS = 2
# The angle's arc, at the origin, its name just outside it, and the speed
# it stands for further up, between A's worldline and B's.
ANGLE_RADIUS = 1.5
ANGLE_NAME_RADIUS = 1.75
ANGLE_FORMULA_POSITION = (0.5, 3.6)
# Where B's name is written beside its worldline: between the time axis's
# numbers once B stands upright on it.
B_NAME_T = 3.6
# How much further left of B's time axis t_B is written than A's t_A.
B_TIME_COORDINATE_SHIFT = 0.25
# The size, in pixels, of the angle's name and of the speed it stands for.
ANGLE_SIZE = 28

# The shear that sets B upright: its angle, alpha, whose tangent is B's
# speed.
ALPHA = math.atan(event.SPEED)

# The timeline, in seconds, following the narration; each step is followed by
# a pause for it. The diagram fades in, with the slide's equations; the
# matrix; the angle alpha, with v_B = tan(alpha); the matrix with tan(alpha);
# the shear, over SHEAR_SECONDS; time unchanged, positions slid; B's
# coordinates of E on the grid, pulsing; B's grid, as E fades; the
# counter-shear, over SHEAR_SECONDS too; the two grids, as A now sees them;
# and the conclusion, held.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice.
SHEAR_SECONDS = 6.0
DIAGRAM_START = 0.5
MATRIX_START = beat("matrix", DIAGRAM_START + FADE_SECONDS + 5.0, earliest=DIAGRAM_START + FADE_SECONDS)
ANGLE_START = beat("angle", MATRIX_START + FADE_SECONDS + 5.0, earliest=MATRIX_START + FADE_SECONDS)
SHEAR_MATRIX_START = beat("shear_matrix", ANGLE_START + FADE_SECONDS + 5.0, earliest=ANGLE_START + FADE_SECONDS)
SHEAR_START = beat("shear", SHEAR_MATRIX_START + FADE_SECONDS + 4.0, earliest=SHEAR_MATRIX_START + FADE_SECONDS)
TIME_START = beat("time", SHEAR_START + SHEAR_SECONDS + 1.0, earliest=SHEAR_START + SHEAR_SECONDS)
LANDED_START = beat("landed", TIME_START + 4.0, earliest=TIME_START)
B_GRID_START = beat("b_grid", LANDED_START + FADE_SECONDS + PULSE_SECONDS + 2.0, earliest=LANDED_START + FADE_SECONDS + PULSE_SECONDS)
COUNTER_START = beat("counter", B_GRID_START + FADE_SECONDS + 3.0, earliest=B_GRID_START + FADE_SECONDS)
SEES_START = beat("sees", COUNTER_START + SHEAR_SECONDS + 1.0, earliest=COUNTER_START + SHEAR_SECONDS)
CONCLUSION_START = beat("conclusion", SEES_START + FADE_SECONDS + 4.0, earliest=SEES_START + FADE_SECONDS)
END = ending(CONCLUSION_START + FADE_SECONDS + 6.0, earliest=CONCLUSION_START + FADE_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)

DIAGRAM_OPACITY = fade_in(DIAGRAM_START)
# The angle shows until the shear has closed it; it does not come back as
# the counter-shear opens it again.
ANGLE_OPACITY = Keyframes(0.0).hold(ANGLE_START).to(1.0, FADE_SECONDS, ease=smoothstep).hold(COUNTER_START - ANGLE_START - FADE_SECONDS).to(0.0, 0.0)
# The speed beside the angle fades as the shear starts, before B's
# worldline sweeps across it.
ANGLE_FORMULA_FADE = Keyframes(1.0).hold(SHEAR_START).to(0.0, FADE_SECONDS, ease=smoothstep)
# The shear's angle: from 0 to alpha, and back.
SHEAR = (
    Keyframes(0.0)
    .hold(SHEAR_START)
    .to(ALPHA, SHEAR_SECONDS, ease=smoothstep)
    .hold(COUNTER_START - SHEAR_START - SHEAR_SECONDS)
    .to(0.0, SHEAR_SECONDS, ease=smoothstep)
)
# A's reading of E, its guides and coordinates, belongs to A's grid: it
# fades as the shear starts. B's appears once B is upright; E and B's
# reading fade as B's grid appears, their work done.
A_READING_OPACITY = fade_out(SHEAR_START)
EVENT_OPACITY = fade_out(B_GRID_START)
B_READING_OPACITY = Keyframes(0.0).hold(LANDED_START).to(1.0, FADE_SECONDS, ease=smoothstep).hold(B_GRID_START - LANDED_START - FADE_SECONDS).to(0.0, FADE_SECONDS, ease=smoothstep)
B_READING_PULSE = pulse(LANDED_START + FADE_SECONDS)
B_GRID_OPACITY = fade_in(B_GRID_START)


def build_scene() -> tuple:
    """Build the scene; return the fixed rest frame, with the grid; A's frame, holding what shears, with no grid of its own; B's frame, within A's, with B's grid and B's reading of E; and E's marker."""
    grid_coordinates = Observer(tag="grid_coordinates", show_grid_coordinates=True)
    marker = event_marker("event", *event.EVENT_A, label="E", color=event.EVENT_COLOR, label_x=0.2, label_t=0.45)
    # B's frame, in A's: sheared by alpha, so that its grid is square once
    # A's frame is sheared by -alpha, and leans with B's worldline otherwise.
    b_frame = Observer(tag="b_frame", show_grid=True, grid_color=B_GRID_COLOR, grid_thickness=B_GRID_THICKNESS, show_line_segments=True)
    b_frame.set_shear_transform(ALPHA)
    a_frame = Observer(
        tag="a_frame", show_time_axis=True, time_axis_color=event.A_COLOR, show_line_segments=True, sub_observers=[b_frame, marker],
    )
    rest_frame = rest_frame_observer(show_grid_coordinates=False, show_axis_names=False, show_parametric_curves=True, sub_observers=[grid_coordinates, a_frame])
    return rest_frame, a_frame, b_frame, marker


def angle_arc(alpha: float, opacity: float) -> ParametricCurve:
    """Return the arc of the angle ``alpha`` at the origin, from the time axis to B's worldline."""
    arc, _ = angle_mark((0.0, 1.0), (math.sin(alpha), math.cos(alpha)), ANGLE_RADIUS, color=ANGLE_COLOR, opacity=opacity)
    return arc


def faded(items: list, opacity: float) -> list:
    """Return ``items``, guides or coordinates, each set to ``opacity``."""
    for item in items:
        item.opacity = opacity
    return items


def speed_text(speed: float) -> str:
    """Return B's ``speed``, in km/h, as its velocity shows it: a whole number as such, 1 or 0, any other to one decimal."""
    speed = round(speed, 1) + 0.0  # + 0.0 turns -0.0 into 0.0
    return f"{speed:.0f}" if speed.is_integer() else f"{speed:.1f}"


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    rest_frame, a_frame, b_frame, marker = scene
    rest_frame.opacity = DIAGRAM_OPACITY.at(seconds)
    marker.opacity = EVENT_OPACITY.at(seconds)

    # What is drawn on the grid, shearing in A's frame: A's worldline, its
    # time axis; B's; E; the worldlines' names; B's velocity; and A's
    # reading of E, until the shear.
    shear = SHEAR.at(seconds)
    a_frame.set_shear_transform(-shear)
    a_reading = A_READING_OPACITY.at(seconds)
    a_frame.line_segments = [event.moving_worldline(event.SPEED, event.B_COLOR)] + faded(event.guides(*event.EVENT_A, 0.0, 0.0), a_reading)
    a_frame.labels = [
        Label(0.15, event.NAME_T + 0.3, "A", color=event.A_COLOR),
        Label(*event.beside(event.SPEED, B_NAME_T, "B"), "B", color=event.B_COLOR),
        event.velocity(f"$v_B = {speed_text(event.SPEED - math.tan(shear))}$ km/h", event.SPEED, event.B_COLOR, 0.0),
    ] + faded(event.coordinates("a", *event.EVENT_A, 0.0, 0.0), a_reading)

    # B's frame: its grid, once drawn, and its reading of E, once B is
    # upright, pulsing as it appears; both shear back with A's frame.
    b_frame.show_grid = B_GRID_OPACITY.at(seconds) > 0.0
    b_frame.grid_color = [*event.B_COLOR, B_GRID_COLOR[3] * B_GRID_OPACITY.at(seconds)]
    b_reading = B_READING_OPACITY.at(seconds)
    emphasis = B_READING_PULSE.at(seconds)
    b_frame.line_segments = faded(event.guides(*event.EVENT_B, emphasis, emphasis), b_reading) if b_reading > 0.0 else []
    b_coordinates = faded(event.coordinates("b", *event.EVENT_B, emphasis, emphasis), b_reading) if b_reading > 0.0 else []
    # t_B a little further left of B's time axis, so that it stays clear
    # of B's worldline once that leans.
    for label in b_coordinates[1:]:
        label.x -= B_TIME_COORDINATE_SHIFT
    b_frame.labels = b_coordinates

    # The angle between A's worldline and B's, as it is now: alpha, closing
    # as the shear sets B upright, its name fading with it; the speed it
    # stands for fades as the shear starts.
    alpha = math.atan(event.SPEED - math.tan(shear))
    angle_opacity = ANGLE_OPACITY.at(seconds) * alpha / ALPHA
    rest_frame.parametric_curves = [angle_arc(alpha, angle_opacity)]
    labels = event.axis_names()
    if angle_opacity > 0.0:
        name_x, name_t = ANGLE_NAME_RADIUS * math.sin(alpha / 2), ANGLE_NAME_RADIUS * math.cos(alpha / 2)
        labels += [
            Label(name_x, name_t + 0.35, r"$\alpha$", text_size=ANGLE_SIZE, opacity=angle_opacity),
            Label(*ANGLE_FORMULA_POSITION, r"$v_B = \tan\alpha$", text_size=ANGLE_SIZE, opacity=angle_opacity * ANGLE_FORMULA_FADE.at(seconds)),
        ]
    rest_frame.labels = labels
    return rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        title="Galilean Transformation: a Shear",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
