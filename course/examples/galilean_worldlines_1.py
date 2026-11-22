"""Introduce the spacetime diagram: worldlines, stationary and inertial observers.

The first diagram of Galilean spacetime. Space runs horizontally and time
vertically, the standard convention, which has no mathematical meaning: the
timespace diagrams of the introduction showed the same thing with the axes
swapped. Positions are in kilometers and times in hours, so a worldline's slope
is a speed in km/h, a unit the audience can feel.

A curve x(t) is a worldline: the trajectory of an object, called an
observer, through spacetime. A stationary observer's worldline is vertical,
and any vertical line can be read as one: the grid's vertical lines, and the
time axis, the current observer. An inertial observer's worldline is a
tilted straight line, and the flatter it is, the faster the observer moves.
It never becomes horizontal, which would mean an infinite speed.

The animation follows the narration, one step at a time, with a pause after
each. The diagram fades in, centered on the origin, with its axes' names,
x [km] and t [h], in black: the series' colors for time and space come
later, with the directions of space and time and proper time. A gold
worldline is drawn up through time, an observer's dot at its tip, and dims
as a green vertical worldline, a stationary observer, fades in. The grid's
vertical lines pulse in grey, then the time axis pulses, and the
current observer's dot appears at the origin, swelling with the pulse. The
green worldline dims as a purple inertial worldline fades in through the
origin, passing the current observer, at 1 km/h, its speed v in whole km/h
riding just above it. It tips toward horizontal about the origin, to
5 km/h, then on to 100 km/h, so nearly horizontal it looks flat. To show it
is not, the view slides right along the x axis, at the same scale, until it
is centered on x = 50 km: there the worldline runs along t = 0.5 h, half an
hour above the x axis, the time it took to cover those 50 km. The hours' numbers
cling to the view's left edge once the time axis has slid out of it. The
view slides back to the origin, and the worldline eases back to 1 km/h.
A worldline is never flat; a flat line is something else, a line of
simultaneous events: the grid's horizontal lines pulse in grey.
"""

from __future__ import annotations

import math
from pathlib import Path

from spacetime_lab import (
    FADE_SECONDS,
    PULSE_SECONDS,
    AnimationRenderer,
    Keyframes,
    Level,
    Observer,
    ParametricCurve,
    dim,
    event_marker,
    fade_in,
    fade_out,
    frame_count,
    label_character_width,
    label_position,
    label_width,
    pulse,
    rest_frame_observer,
    smoothstep,
)
from spacetime_lab.geometry import BLACK, DARK_GREY, GOLD, GREEN, MARKER_SIZE, MID_GREY, PURPLE, WORLDLINE_THICKNESS, Label, LineSegment
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30
# The view, for this animation and for any slide showing it: the classic
# diagram, centered on the origin, in km and hours.
X_RANGE = (-5.0, 5.0)
T_RANGE = (-5.0, 5.0)

# The observers' identity colors, leaving blue and red to time and space.
# The axes' names are black: the series' colors for time and space come
# later.
CURVED_COLOR = GOLD
STATIONARY_COLOR = GREEN
INERTIAL_COLOR = PURPLE
NAME_COLOR = BLACK
# The grid's vertical lines pulse in grey, the grid's own color, darkened.
GRID_PULSE_COLOR = MID_GREY
# The current observer, at the origin, in the time axis's color.
CURRENT_COLOR = DARK_GREY
# The stationary observer stands on a grid line, as every grid line is one.
STATIONARY_X = 2.0
# How the time axis's pulse emphasizes it: it thickens, and the current
# observer's dot swells, by up to these fractions of their size.
PULSE_THICKENING = 1.0
PULSE_SWELLING = 0.8
# The inertial observer's speeds, in km/h: at first; after tipping toward
# horizontal; and the fastest, nearly horizontal, yet still visibly tilted.
FIRST_SPEED = 1.0
FASTER_SPEED = 5.0
FASTEST_SPEED = 100.0
# Where the speed is written: just above the inertial worldline, where it
# crosses SPEED_ALONG_X, right of the stationary worldline at any angle and,
# nearly horizontal, above the x axis's coordinates.
SPEED_ALONG_X = 3.6
SPEED_OFFSET = 0.3
# How far the view slides right, in km, at the fastest speed: far enough for
# the worldline to rise half an hour above the x axis, between the hours'
# numbers.
PAN_X = 50.0


def curved_x(t: float) -> float:
    """Return the gold observer's position, in km, at time ``t``, in hours: a wandering motion, left of the origin."""
    return -2.8 + math.sin(0.5 * t) + 0.5 * math.cos(t)


# The timeline, in seconds, following the narration; each step is followed by
# a pause for it. The diagram fades in; the convention; the gold worldline is
# drawn up through time over GROW_SECONDS; the stationary observer fades in;
# the grid's vertical lines pulse, then the time axis; the inertial observer
# fades in; it tips to FASTER_SPEED over TIP_SECONDS; then on to
# FASTEST_SPEED over LIMIT_SECONDS; the view slides right by PAN_X over
# PAN_SECONDS, holds, and slides back over BACK_SECONDS; once home, the
# worldline eases back to FIRST_SPEED over RETURN_SECONDS; and the grid's
# horizontal lines pulse, the lines of simultaneous events.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice. The worldline eases back as soon as the view is home, on
# no cue of its own, so that it has settled when the narration turns to flat
# lines.
GROW_SECONDS = 6.0
TIP_SECONDS = 4.0
LIMIT_SECONDS = 5.0
PAN_SECONDS = 6.0
BACK_SECONDS = 3.5
RETURN_SECONDS = 2.0
DIAGRAM_START = 0.5
CONVENTION_START = beat("convention", DIAGRAM_START + FADE_SECONDS + 5.0, earliest=DIAGRAM_START + FADE_SECONDS)
WORLDLINE_START = beat("worldline", CONVENTION_START + 5.0, earliest=CONVENTION_START)
STATIONARY_START = beat("stationary", WORLDLINE_START + GROW_SECONDS + 4.0, earliest=WORLDLINE_START + GROW_SECONDS)
GRID_PULSE_START = beat("grid_pulse", STATIONARY_START + FADE_SECONDS + 4.0, earliest=STATIONARY_START + FADE_SECONDS)
AXIS_PULSE_START = beat("axis_pulse", GRID_PULSE_START + PULSE_SECONDS + 3.0, earliest=GRID_PULSE_START + PULSE_SECONDS)
INERTIAL_START = beat("inertial", AXIS_PULSE_START + PULSE_SECONDS + 4.0, earliest=AXIS_PULSE_START + PULSE_SECONDS)
FASTER_START = beat("faster", INERTIAL_START + FADE_SECONDS + 4.0, earliest=INERTIAL_START + FADE_SECONDS)
LIMIT_START = beat("limit", FASTER_START + TIP_SECONDS + 3.0, earliest=FASTER_START + TIP_SECONDS)
PAN_START = beat("pan", LIMIT_START + LIMIT_SECONDS + 1.0, earliest=LIMIT_START + LIMIT_SECONDS)
PAN_BACK_START = beat("pan_back", PAN_START + PAN_SECONDS + 5.0, earliest=PAN_START + PAN_SECONDS)
RETURN_START = PAN_BACK_START + BACK_SECONDS
SIMULTANEITY_START = beat("simultaneity", RETURN_START + RETURN_SECONDS + 2.0, earliest=RETURN_START + RETURN_SECONDS)
END = ending(SIMULTANEITY_START + PULSE_SECONDS + 5.0, earliest=SIMULTANEITY_START + PULSE_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)


DIAGRAM_OPACITY = fade_in(DIAGRAM_START)
# The gold worldline's tip: from the bottom of the view to its top, at a
# steady pace, as time flows; its dot shows while it is drawn.
CURVED_TIP = Keyframes(T_RANGE[0]).hold(WORLDLINE_START).to(T_RANGE[1], GROW_SECONDS)
CURVED_DOT_OPACITY = (
    Keyframes(0.0)
    .hold(WORLDLINE_START)
    .to(1.0, FADE_SECONDS, ease=smoothstep)
    .hold(GROW_SECONDS - FADE_SECONDS)
    .to(0.0, FADE_SECONDS, ease=smoothstep)
)
# Each worldline dims once the next one takes the stage.
CURVED_OPACITY = dim(STATIONARY_START)
STATIONARY_IN = fade_in(STATIONARY_START)
STATIONARY_DIM = dim(INERTIAL_START)
GRID_PULSE = pulse(GRID_PULSE_START)
SIMULTANEITY_PULSE = pulse(SIMULTANEITY_START)
# The speed, its story told, fades as the horizontal lines pulse, so as not
# to sit, struck through, on one of them.
SPEED_LABEL_OPACITY = fade_out(SIMULTANEITY_START)
AXIS_PULSE = pulse(AXIS_PULSE_START)
CURRENT_OPACITY = fade_in(AXIS_PULSE_START)
INERTIAL_OPACITY = fade_in(INERTIAL_START)
# The inertial worldline's angle from vertical: tipping toward horizontal,
# ever more slowly, as its speed, the angle's tangent, soars.
INERTIAL_ANGLE = (
    Keyframes(math.atan(FIRST_SPEED))
    .hold(FASTER_START)
    .to(math.atan(FASTER_SPEED), TIP_SECONDS, ease=smoothstep)
    .hold(LIMIT_START - FASTER_START - TIP_SECONDS)
    .to(math.atan(FASTEST_SPEED), LIMIT_SECONDS, ease=smoothstep)
    .hold(RETURN_START - LIMIT_START - LIMIT_SECONDS)
    .to(math.atan(FIRST_SPEED), RETURN_SECONDS, ease=smoothstep)
)
# How far the view has slid right, in km.
VIEW_SHIFT = (
    Keyframes(0.0)
    .hold(PAN_START)
    .to(PAN_X, PAN_SECONDS, ease=smoothstep)
    .hold(PAN_BACK_START - PAN_START - PAN_SECONDS)
    .to(0.0, BACK_SECONDS, ease=smoothstep)
)


def view(seconds: float) -> tuple[tuple[float, float], tuple[float, float]]:
    """Return the view at ``seconds``, as (x_range, t_range): X_RANGE slid right by VIEW_SHIFT, at the same scale."""
    shift = VIEW_SHIFT.at(seconds)
    return (X_RANGE[0] + shift, X_RANGE[1] + shift), T_RANGE


def axis_names(x_range: tuple[float, float]) -> list[Label]:
    """Return the axes' names, each on the side of its axis away from its coordinates: t's left of the time axis, at its top; x's below the space axis, at the right of the view ``x_range``."""
    character_width = label_character_width(X_RANGE)
    time_name, space_name = "t [h]", "x [km]"
    return [
        Label(-0.15 - label_width(time_name, character_width), T_RANGE[1] - 0.15, time_name, color=NAME_COLOR),
        Label(x_range[1] - 0.15 - label_width(space_name, character_width), -0.15, space_name, color=NAME_COLOR),
    ]


def build_scene() -> tuple:
    """Build the scene; return the rest frame, the hours' coordinates, the gold worldline, the dot at its tip, and the current observer's dot."""
    # Each axis's coordinates from its own observer, so the hours' numbers
    # can follow the view's left edge when the time axis slides out of it.
    space_coordinates = Observer(tag="space_coordinates", show_grid_coordinates=True, show_time_grid_coordinates=False)
    time_coordinates = Observer(tag="time_coordinates", show_grid_coordinates=True, show_spatial_grid_coordinates=False)
    curved = ParametricCurve(
        callback=lambda t: (curved_x(t), t),
        p_min=T_RANGE[0],
        p_max=T_RANGE[0],
        steps=200,
        color=CURVED_COLOR,
        thickness=WORLDLINE_THICKNESS,
    )
    dot = event_marker("curved_tip", 0.0, 0.0, color=CURVED_COLOR)
    current = event_marker("current_observer", 0.0, 0.0, color=CURRENT_COLOR)
    rest_frame = rest_frame_observer(
        show_grid_coordinates=False,
        show_axis_names=False,
        show_line_segments=True,
        parametric_curves=[curved],
        sub_observers=[space_coordinates, time_coordinates, dot, current],
    )
    return rest_frame, time_coordinates, curved, dot, current


def inertial_worldline(angle: float, opacity: float, x_range: tuple[float, float]) -> LineSegment | None:
    """Return the inertial worldline through the origin, ``angle`` from vertical, across the view ``x_range``; None when out of it."""
    speed = math.tan(angle)
    # Where it enters and leaves the view: through its bottom and top, or
    # through its sides.
    t_start = max(T_RANGE[0], x_range[0] / speed)
    t_end = min(T_RANGE[1], x_range[1] / speed)
    if t_end <= t_start:
        return None
    return LineSegment(speed * t_start, t_start, speed * t_end, t_end, color=INERTIAL_COLOR, opacity=opacity)


def speed_label(angle: float, opacity: float, x_range: tuple[float, float]) -> Label:
    """Return the inertial observer's speed, in whole km/h, just above its worldline, ``angle`` from vertical, in the view ``x_range``."""
    speed = math.tan(angle)
    text = f"v = {round(speed)} km/h"
    # Away from the worldline, square to it, on its upper-left side, at the
    # same place in the view as it slides.
    along_x = x_range[0] - X_RANGE[0] + SPEED_ALONG_X
    x, t = label_position(
        along_x, along_x / speed, -math.cos(angle), math.sin(angle), text, SPEED_OFFSET,
        character_width=label_character_width(X_RANGE), x_range=x_range, t_range=T_RANGE,
    )
    return Label(x, t, text, color=INERTIAL_COLOR, opacity=opacity)


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    rest_frame, time_coordinates, curved, dot, current = scene
    rest_frame.opacity = DIAGRAM_OPACITY.at(seconds)
    x_range, _ = view(seconds)
    # The hours' numbers, beside the time axis, or along the view's left
    # edge once the axis has slid out of it.
    time_coordinates.set_pos(max(0.0, x_range[0] - 0.2), 0.0)

    # The gold worldline, drawn up to its tip, where its observer's dot is.
    tip = CURVED_TIP.at(seconds)
    curved.p_max = tip
    curved.opacity = CURVED_OPACITY.at(seconds)
    dot.set_pos(curved_x(tip), tip)
    dot.opacity = CURVED_DOT_OPACITY.at(seconds)

    # The stationary observer, then the grid's vertical lines, pulsing in
    # grey, and the time axis, thickening, with the current observer's dot
    # swelling at the origin.
    segments = [
        LineSegment(
            STATIONARY_X, T_RANGE[0], STATIONARY_X, T_RANGE[1],
            color=STATIONARY_COLOR, opacity=STATIONARY_IN.at(seconds) * STATIONARY_DIM.at(seconds),
        )
    ]
    grid_pulse = GRID_PULSE.at(seconds)
    if grid_pulse > 0.0:
        for x in range(math.ceil(X_RANGE[0]), math.floor(X_RANGE[1]) + 1):
            # Not over the axis, nor over the stationary worldline, which stays green.
            if x not in (0, STATIONARY_X):
                segments.append(LineSegment(x, T_RANGE[0], x, T_RANGE[1], color=GRID_PULSE_COLOR, level=Level.AXES, opacity=grid_pulse))
    # Later, the grid's horizontal lines, the lines of simultaneous events,
    # pulsing in the same grey, but for the x axis. Both pulses are drawn
    # under the labels and worldlines, as the grid is.
    simultaneity_pulse = SIMULTANEITY_PULSE.at(seconds)
    if simultaneity_pulse > 0.0:
        for t in range(math.ceil(T_RANGE[0]), math.floor(T_RANGE[1]) + 1):
            if t != 0:
                segments.append(LineSegment(X_RANGE[0], t, X_RANGE[1], t, color=GRID_PULSE_COLOR, level=Level.AXES, opacity=simultaneity_pulse))
    axis_pulse = AXIS_PULSE.at(seconds)
    current.opacity = CURRENT_OPACITY.at(seconds)
    current.observer_position_mark_size = MARKER_SIZE * (1.0 + PULSE_SWELLING * axis_pulse)
    if axis_pulse > 0.0:
        segments.append(
            LineSegment(0.0, T_RANGE[0], 0.0, T_RANGE[1], color=DARK_GREY, thickness=WORLDLINE_THICKNESS * (1.0 + PULSE_THICKENING * axis_pulse))
        )

    # The inertial observer, and its speed in whole km/h.
    labels = axis_names(x_range)
    inertial_opacity = INERTIAL_OPACITY.at(seconds)
    if inertial_opacity > 0.0:
        angle = INERTIAL_ANGLE.at(seconds)
        worldline = inertial_worldline(angle, inertial_opacity, x_range)
        if worldline is not None:
            segments.append(worldline)
        labels.append(speed_label(angle, inertial_opacity * SPEED_LABEL_OPACITY.at(seconds), x_range))

    rest_frame.line_segments = segments
    rest_frame.labels = labels
    return rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        title="Galilean Spacetime: Worldlines",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.diagram.set_range(*view(seconds))
            animation.render(update_scene(scene, seconds))


if __name__ == "__main__":
    main()
