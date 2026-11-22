"""Read velocity as a slope in the timespace diagram: from dx/dt to the derivative.

This follows ``timespace_diagram_1`` and shares its diagram: the same view,
time horizontal, and the same two motions, A in orange and B in green,
here faded, as this step is about A.

Over a small time interval Delta t, A moves by a spatial amount Delta x,
the legs named so: a finite step, not yet a differential. Their ratio,
Delta x / Delta t, is A's average velocity over that interval: the slope of the
secant line through the two events. Letting Delta t shrink toward zero, the
second event slides down the curve onto the first, and the secant turns
into the tangent: the ratio becomes the instantaneous velocity, the
derivative of A(t),

    v_A(t) = dA(t) / dt = 0.065 (33 - 22.5 t + 3 t^2).

Geometrically, the derivative is the slope of the tangent: a steep tangent
means that A is moving quickly, a flat one that it is moving slowly.

The animation follows the narration, one step at a time, with a pause after
each. The complete diagram fades in. Then, at t = 7 on A, an event P and a
later one Q, DT_START later, with the time leg ``dt`` and the position leg
``dx`` between them, labelled. The secant line through P and Q fades in.
Then ``dt`` shrinks: Q slides down A onto P, the legs shrink, their labels
fading as they get too small to read, and the secant turns into the
tangent, which stays. Finally P slides up A's steep final stretch, its
tangent following and steepening; then back down into A's dip, where the
tangent flattens. Everything is in black and grey: the
series' colors for time and space come later, with spacetime.
"""

from __future__ import annotations

from pathlib import Path

import timespace_diagram_1 as timespace

from spacetime_lab import (
    FADE_SECONDS,
    AnimationRenderer,
    Keyframes,
    Observer,
    event_marker,
    fade_in,
    frame_count,
    rest_frame_observer,
    smoothstep,
)
from spacetime_lab.geometry import BLACK, DARK_GREY, HYPERBOLA_THICKNESS, Label, LineSegment
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = timespace.FRAME_RATE
# The view, for this animation and for any slide showing it: the same as
# timespace_diagram_1's.
X_RANGE = timespace.X_RANGE
T_RANGE = timespace.T_RANGE
ORIENTATION = timespace.ORIENTATION

# The construction's colors: neutral, as the series' colors for time and
# space come later. The legs and the secant or tangent are thinner than the
# curves, as construction lines.
LEG_COLOR = DARK_GREY
SLOPE_COLOR = BLACK
CONSTRUCTION_THICKNESS = HYPERBOLA_THICKNESS
# B is faded: this step is about A.
B_OPACITY = 0.25

# Where the construction starts on A, and the time interval it starts with.
EVENT_TIME = 7.0
DT_START = 1.5
DT_END = 0.0
# The secant and the tangent are drawn this far either side of P, in time.
SLOPE_REACH = 1.6
# Where P goes, on A's steep final stretch, then in its dip, where A is slow.
STEEP_TIME = 8.6
FLAT_TIME = 5.2
# Below this interval, the legs are too short for their labels, which fade.
LABEL_FADE_DT = (0.25, 0.6)
# Where the events' names sit from them, as (x, t) offsets in the diagram's
# units: P's up and to the left, Q's to the right.
P_NAME_OFFSET = (0.45, -0.45)
Q_NAME_OFFSET = (0.15, 0.15)

# The timeline, in seconds, following the narration; each step is followed by
# a pause for it. The complete diagram fades in; the events and the legs dt
# and dx appear; the secant; dt shrinks over SHRINK_SECONDS, the secant
# becoming the tangent; the tangent is shown; P slides up the steep stretch
# over SLIDE_SECONDS; then back down into A's dip over FLAT_SLIDE_SECONDS;
# the picture holds for the closing narration.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice.
SHRINK_SECONDS = 5.0
SLIDE_SECONDS = 3.0
FLAT_SLIDE_SECONDS = 4.0
DIAGRAM_START = 0.5
LEGS_START = beat("legs", DIAGRAM_START + FADE_SECONDS + 3.0, earliest=DIAGRAM_START + FADE_SECONDS)
SECANT_START = beat("secant", LEGS_START + FADE_SECONDS + 6.0, earliest=LEGS_START + FADE_SECONDS)
SHRINK_START = beat("shrink", SECANT_START + FADE_SECONDS + 6.0, earliest=SECANT_START + FADE_SECONDS)
TANGENT_START = beat("tangent", SHRINK_START + SHRINK_SECONDS + 1.0, earliest=SHRINK_START + SHRINK_SECONDS)
STEEP_START = beat("steep", TANGENT_START + 6.0, earliest=TANGENT_START)
FLAT_START = beat("flat", STEEP_START + SLIDE_SECONDS + 5.0, earliest=STEEP_START + SLIDE_SECONDS)
END = ending(FLAT_START + FLAT_SLIDE_SECONDS + 8.0, earliest=FLAT_START + FLAT_SLIDE_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)


DIAGRAM_OPACITY = fade_in(DIAGRAM_START)
LEGS_OPACITY = fade_in(LEGS_START)
SECANT_OPACITY = fade_in(SECANT_START)
# The interval dt: held, then shrunk to nothing, eased.
DT = Keyframes(DT_START).hold(SHRINK_START).to(DT_END, SHRINK_SECONDS, ease=smoothstep)
# Where P is on A: at EVENT_TIME, then sliding up the steep stretch, then
# back down into the dip.
P_TIME = (
    Keyframes(EVENT_TIME)
    .hold(STEEP_START)
    .to(STEEP_TIME, SLIDE_SECONDS, ease=smoothstep)
    .hold(FLAT_START - STEEP_START - SLIDE_SECONDS)
    .to(FLAT_TIME, FLAT_SLIDE_SECONDS, ease=smoothstep)
)


def velocity_a(t: float) -> float:
    """Return A's instantaneous velocity at time ``t``: the derivative of timespace_diagram_1's A(t)."""
    return 0.065 * (33.0 - 22.5 * t + 3.0 * t * t)


def label_fade(dt: float) -> float:
    """Return how visible the legs' labels are for the interval ``dt``: fully above LABEL_FADE_DT, not at all below it."""
    low, high = LABEL_FADE_DT
    return smoothstep(min(max((dt - low) / (high - low), 0.0), 1.0))


def build_scene() -> tuple:
    """Build the scene; return the rest frame, the axes' coordinates observers and names, and the events P and Q."""
    time_coordinates = Observer(tag="time_coordinates", show_grid_coordinates=True, show_spatial_grid_coordinates=False)
    space_coordinates = Observer(tag="space_coordinates", show_grid_coordinates=True, show_time_grid_coordinates=False)
    names = list(timespace.axis_names())
    event_p = event_marker("event_p", 0.0, 0.0, color=BLACK)
    event_q = event_marker("event_q", 0.0, 0.0, color=BLACK)
    rest_frame = rest_frame_observer(
        show_grid_coordinates=False,
        show_axis_names=False,
        show_line_segments=True,
        show_parametric_curves=True,
        sub_observers=[time_coordinates, space_coordinates, event_p, event_q],
    )
    return rest_frame, names, event_p, event_q


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    rest_frame, names, event_p, event_q = scene
    rest_frame.opacity = DIAGRAM_OPACITY.at(seconds)
    # Both complete curves, B faded.
    rest_frame.parametric_curves = [timespace.curve(0, 1.0, 1.0), timespace.curve(1, 1.0, B_OPACITY)]
    labels = list(names)
    for position, color, text, opacity in zip(timespace.POSITIONS, timespace.CURVE_COLORS, ("A(t)", "B(t)"), (1.0, B_OPACITY)):
        labels.append(Label(position(timespace.END_TIME) + 0.14, timespace.END_TIME + 0.15, text, color=color, opacity=opacity))

    # P on A, and Q a time dt later: the legs dt (time) and dx (position)
    # between them.
    p_time = P_TIME.at(seconds)
    dt = DT.at(seconds)
    p_x = timespace.position_a(p_time)
    q_time = p_time + dt
    q_x = timespace.position_a(q_time)
    legs = LEGS_OPACITY.at(seconds)
    event_p.set_pos(p_x, p_time)
    event_q.set_pos(q_x, q_time)
    event_p.opacity = legs
    # Q merges into P as dt vanishes.
    event_q.opacity = legs * label_fade(dt * 4.0)
    segments = [
        LineSegment(p_x, p_time, p_x, q_time, color=LEG_COLOR, thickness=CONSTRUCTION_THICKNESS, opacity=legs),
        LineSegment(p_x, q_time, q_x, q_time, color=LEG_COLOR, thickness=CONSTRUCTION_THICKNESS, opacity=legs),
    ]
    readable = legs * label_fade(dt)
    labels.append(Label(p_x - 0.12, p_time + dt / 2 - 0.12, r"$\Delta t$", color=BLACK, opacity=readable))
    labels.append(Label((p_x + q_x) / 2 + 0.14, q_time + 0.12, r"$\Delta x$", color=BLACK, opacity=readable))
    # The events' names, as the narration calls them: P above and left of it,
    # clear of A rising to its right; Q just right of it, fading with it.
    labels.append(Label(p_x + P_NAME_OFFSET[0], p_time + P_NAME_OFFSET[1], "P", color=BLACK, opacity=legs))
    labels.append(Label(q_x + Q_NAME_OFFSET[0], q_time + Q_NAME_OFFSET[1], "Q", color=BLACK, opacity=event_q.opacity))

    # The secant through P and Q, its slope dx / dt; once dt is gone, the
    # tangent, its slope the derivative.
    slope = (q_x - p_x) / dt if dt > 1e-9 else velocity_a(p_time)
    slope_opacity = SECANT_OPACITY.at(seconds)
    segments.append(
        LineSegment(
            p_x - SLOPE_REACH * slope, p_time - SLOPE_REACH, p_x + SLOPE_REACH * slope, p_time + SLOPE_REACH,
            color=SLOPE_COLOR, thickness=CONSTRUCTION_THICKNESS, opacity=slope_opacity,
        )
    )
    rest_frame.line_segments = segments
    rest_frame.labels = labels
    return rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        orientation=ORIENTATION,
        title="Velocity as a Slope",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
