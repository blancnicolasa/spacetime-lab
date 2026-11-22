"""Draw velocity in the timespace diagram: one second along time, dx/dt along space.

This follows ``euclidean_velocity_1``, which drew velocity vectors in the
Euclidean plane, and draws one in ``timespace_diagram_1``'s diagram: the
same view, time horizontal, and one of its two motions, B in green, which
moves steadily but pauses.

The event (t, x) on B's curve, differentiated with respect to time, gives
the velocity vector

    v = [dt/dt, dx/dt] = [1, dx/dt]:

tangent to the curve, its tip on the line one second after the instant.
At rest it is [1, 0]: it points along time, for time always flows, and
even at rest B moves through time. But the vector's components are a
second and some meters: its length mixes time and space units, and is no
longer the speed. What it means is left open, on purpose, for Galilean
spacetime to explain.

The animation follows the narration, one step at a time, with a pause after
each. B's complete curve fades in. Then one instant, the vertical bar,
early on, with a dot on the curve and its velocity vector; then, as the
narration says the tip lies one second ahead, the instant's bar and the
line one second ahead, marked Delta t = 1. The instant sweeps into B's pause,
where its vector, along time, pulses; after a pause it creeps on through
the pause, the dot moving on through time while standing still in space.
The instant then sweeps on, out of the pause, and the vector's components
appear, with their units, 1 s along time and 0.9 m along space, and the
units pulse. Everything is in black and grey, but for the curve: the
series' colors for time and space come later, with spacetime.
"""

from __future__ import annotations

from pathlib import Path

import timespace_diagram_1 as timespace

from spacetime_lab import (
    FADE_SECONDS,
    PULSE_SECONDS,
    AnimationRenderer,
    Keyframes,
    Level,
    Observer,
    event_marker,
    fade_in,
    formula,
    frame_count,
    pulse,
    rest_frame_observer,
    smoothstep,
)
from spacetime_lab.geometry import ARROW_SIZE, BLACK, DARK_GREY, LABEL_TEXT_SIZE, MID_GREY, VECTOR_THICKNESS, Label, LineSegment
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = timespace.FRAME_RATE
# The view, for this animation and for any slide showing it: the same as
# timespace_diagram_1's.
X_RANGE = timespace.X_RANGE
T_RANGE = timespace.T_RANGE
ORIENTATION = timespace.ORIENTATION

# The one motion shown: B, timespace_diagram_1's second curve.
CURVE_INDEX = 1
POSITION = timespace.POSITIONS[CURVE_INDEX]
CURVE_COLOR = timespace.CURVE_COLORS[CURVE_INDEX]
CURVE_NAME = "B(t)"

VECTOR_COLOR = BLACK
BAR_COLOR = MID_GREY
# The line one second after the instant, where the velocity vector's tip
# lands: the same grey as the instant's bar, the two bounding the second
# Delta t together.
AHEAD_COLOR = BAR_COLOR
# The vector's components, along time and along space, and their units.
COMPONENT_COLOR = DARK_GREY
COMPONENT_THICKNESS = 2
# The vector's name, from formulas.txt, scaled to the size of the diagram's
# labels.
VECTOR_NAME = "velocity_b"
DELTA_T_NAME = "delta_t_one"
PICTURE_SCALE = 0.6
# The mark of the vector's one second: a double arrow across the second
# ahead, near the top of the view, under its name, which is smaller than
# the vector's to fit within that second.
DELTA_T_X = X_RANGE[1] - 0.75
DELTA_T_SCALE = 0.5
# How the pulses emphasize: the vector thickens, and the components' units
# swell, by up to these fractions of their size.
PULSE_THICKENING = 1.0
UNITS_PULSE_GROWTH = 0.2

# Where the instant is: early on; stopped in B's pause, where B is fully at
# rest (between timespace_diagram_1's PAUSE_START + PAUSE_RAMP and
# PAUSE_END - PAUSE_RAMP); crept on through it as time flows; and finally
# out of the pause, B moving again at 0.9 m/s.
START_INSTANT = 1.0
REST_INSTANT = 4.6
FLOWED_INSTANT = 5.4
MOVING_INSTANT = 7.0

# The timeline, in seconds, following the narration; each step is followed by
# a pause for it. The curve fades in; the instant's dot and the velocity
# vector fade in; the instant's bar and the line one second ahead fade in,
# marked Delta t = 1; the instant sweeps into B's pause; the vector pulses;
# after a pause, the instant creeps on for FLOW_SECONDS, as time always
# flows; the instant sweeps on out of the pause, and the vector's
# components fade in, their units pulsing; the closing narration.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice.
SWEEP_SECONDS = 4.0
FLOW_SECONDS = 10.0
UNITS_SWEEP_SECONDS = 3.0
DIAGRAM_START = 0.5
VECTOR_START = beat("vector", DIAGRAM_START + FADE_SECONDS + 8.0, earliest=DIAGRAM_START + FADE_SECONDS)
TANGENT_START = beat("tangent", VECTOR_START + FADE_SECONDS + 5.0, earliest=VECTOR_START + FADE_SECONDS)
SWEEP_START = beat("sweep", TANGENT_START + FADE_SECONDS + 5.0, earliest=TANGENT_START + FADE_SECONDS)
REST_STOP = SWEEP_START + SWEEP_SECONDS
REST_START = beat("rest", REST_STOP + 1.0, earliest=REST_STOP)
REST_PULSE_END = REST_START + PULSE_SECONDS
FLOW_START = beat("flow", REST_PULSE_END + 2.0, earliest=REST_PULSE_END)
UNITS_START = beat("units", FLOW_START + FLOW_SECONDS + 2.0, earliest=FLOW_START + FLOW_SECONDS)
COMPONENTS_START = UNITS_START + UNITS_SWEEP_SECONDS
UNITS_PULSE_START = COMPONENTS_START + FADE_SECONDS
CLOSING_START = beat("closing", UNITS_PULSE_START + PULSE_SECONDS + 5.0, earliest=UNITS_PULSE_START + PULSE_SECONDS)
END = ending(CLOSING_START + 16.0, earliest=CLOSING_START + FADE_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)


DIAGRAM_OPACITY = fade_in(DIAGRAM_START)
VECTOR_OPACITY = fade_in(VECTOR_START)
AHEAD_OPACITY = fade_in(TANGENT_START)
REST_PULSE = pulse(REST_START)
COMPONENTS_OPACITY = fade_in(COMPONENTS_START)
UNITS_PULSE = pulse(UNITS_PULSE_START)
# The instant: early on; swept into B's pause; crept on through it,
# steadily, as time flows; swept on out of it.
INSTANT_TIME = (
    Keyframes(START_INSTANT)
    .hold(SWEEP_START)
    .to(REST_INSTANT, SWEEP_SECONDS, ease=smoothstep)
    .hold(FLOW_START - REST_STOP)
    .to(FLOWED_INSTANT, FLOW_SECONDS)
    .hold(UNITS_START - FLOW_START - FLOW_SECONDS)
    .to(MOVING_INSTANT, UNITS_SWEEP_SECONDS, ease=smoothstep)
)


def velocity(t: float, step: float = 1e-4) -> float:
    """Return B's velocity dx/dt at time ``t``, by central difference."""
    return (POSITION(t + step) - POSITION(t - step)) / (2.0 * step)


def build_scene() -> tuple:
    """Build the scene; return the rest frame, the axes' names, and the instant's dot on the curve."""
    time_coordinates = Observer(tag="time_coordinates", show_grid_coordinates=True, show_spatial_grid_coordinates=False)
    space_coordinates = Observer(tag="space_coordinates", show_grid_coordinates=True, show_time_grid_coordinates=False)
    names = list(timespace.axis_names())
    dot = event_marker("instant", 0.0, 0.0, color=CURVE_COLOR)
    rest_frame = rest_frame_observer(
        show_grid_coordinates=False,
        show_axis_names=False,
        show_line_segments=True,
        show_parametric_curves=True,
        sub_observers=[time_coordinates, space_coordinates, dot],
    )
    return rest_frame, names, dot


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    rest_frame, names, dot = scene
    rest_frame.opacity = DIAGRAM_OPACITY.at(seconds)
    # The complete curve, with its name at its end.
    rest_frame.parametric_curves = [timespace.curve(CURVE_INDEX, 1.0, 1.0)]
    labels = list(names)
    labels.append(Label(POSITION(timespace.END_TIME) + 0.14, timespace.END_TIME + 0.15, CURVE_NAME, color=CURVE_COLOR))

    # The instant: a dot on the curve.
    vector_opacity = VECTOR_OPACITY.at(seconds)
    instant = INSTANT_TIME.at(seconds)
    x = POSITION(instant)
    dx = velocity(instant)
    dot.set_pos(x, instant)
    dot.opacity = vector_opacity
    segments = []
    pictures = []

    # The velocity vector, (dx/dt, 1): tangent, one second across, pulsing
    # as B stands at rest.
    if vector_opacity > 0.0:
        segments.append(
            LineSegment(
                x, instant, x + dx, instant + 1.0, color=VECTOR_COLOR,
                thickness=VECTOR_THICKNESS * (1.0 + PULSE_THICKENING * REST_PULSE.at(seconds)),
                arrow_size=ARROW_SIZE, level=Level.VECTORS, opacity=vector_opacity,
            )
        )
        pictures.append(formula(VECTOR_NAME, x + dx + 0.38, instant + 1.08, opacity=vector_opacity, scale=PICTURE_SCALE))

    # The instant's bar, and the line one second after it, where the
    # vector's tip lands: Delta t = 1 ahead, marked near the top by a double
    # arrow across that second, under its name.
    ahead_opacity = AHEAD_OPACITY.at(seconds)
    if ahead_opacity > 0.0:
        segments.append(LineSegment(X_RANGE[0], instant, X_RANGE[1], instant, color=BAR_COLOR, opacity=ahead_opacity))
        segments.append(LineSegment(X_RANGE[0], instant + 1.0, X_RANGE[1], instant + 1.0, color=AHEAD_COLOR, opacity=ahead_opacity))
        middle = instant + 0.5
        for end in (instant, instant + 1.0):
            segments.append(
                LineSegment(
                    DELTA_T_X, middle, DELTA_T_X, end, color=BAR_COLOR, thickness=2, arrow_size=ARROW_SIZE, opacity=ahead_opacity,
                )
            )
        pictures.append(formula(DELTA_T_NAME, DELTA_T_X + 0.4, instant + 0.2, opacity=ahead_opacity, scale=DELTA_T_SCALE))

    # The vector's components, out of the pause: one second along time,
    # below it, and dx/dt meters along space, on the line one second ahead;
    # each with its value and unit, which pulse.
    components_opacity = COMPONENTS_OPACITY.at(seconds)
    if components_opacity > 0.0:
        units_size = LABEL_TEXT_SIZE * (1.0 + UNITS_PULSE_GROWTH * UNITS_PULSE.at(seconds))
        segments.append(LineSegment(x, instant, x, instant + 1.0, color=COMPONENT_COLOR, thickness=COMPONENT_THICKNESS, opacity=components_opacity))
        segments.append(
            LineSegment(x, instant + 1.0, x + dx, instant + 1.0, color=COMPONENT_COLOR, thickness=COMPONENT_THICKNESS, opacity=components_opacity)
        )
        labels.append(Label(x - 0.1, instant + 0.3, "1 s", text_size=units_size, color=COMPONENT_COLOR, opacity=components_opacity))
        labels.append(
            Label(x + dx / 2.0 + 0.15, instant + 1.1, f"{dx:.1f} m", text_size=units_size, color=COMPONENT_COLOR, opacity=components_opacity)
        )

    rest_frame.line_segments = segments
    rest_frame.labels = labels
    rest_frame.pictures = pictures
    return rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        orientation=ORIENTATION,
        title="Velocity in Timespace",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
