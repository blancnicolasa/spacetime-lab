"""Illustrate the symmetry of time dilation in Minkowski spacetime.

The diagram covers the range ``-5 <= x <= 5`` and ``-5 <= t <= 5``. The
orange and green arrows show the unit proper-time vectors of two inertial
observers who pass each other at the origin. The orange observer is at rest
in the diagram's frame, while the green one is boosted by ``BOOST``; with
``BOOST = 1.325``, its speed is ``v = tanh(BOOST) = 0.87`` and the Lorentz
factor is approximately ``2``. The grey timelike hyperbolas mark the events
one, two, three and four units of proper time from the origin. Each
observer's speed is written beside its vector.

Seen from the orange observer's frame, the green observer's clock runs twice
as slowly: the tip of its unit vector, one unit of its proper time, lies on
the first hyperbola but at ``t = cosh(BOOST) = 2.01``. A horizontal line
from that tip to the time axis -- the orange observer's line of
simultaneity -- makes this concrete: when the green clock reads 1, the
orange clock reads 2.01.

The scene is then boosted into the green observer's frame, making it
stationary, and the same construction, now with the green observer's line
of simultaneity, gives the reverse: when the orange clock reads 1, the green
clock reads 2.01. Both conclusions are correct because each inertial
observer uses their own simultaneity to compare distant events. This
reciprocal effect can make time dilation seem unreal.

The animation shows the empty grid, with the light cone and the hyperbolas,
then fades in the two observers, each with its axes in a light tint of its
color, its clock's ticks on its time axis, one per hyperbola, and its
speed, and after a moment the
first reading, in blue like every time: the line, a dot where it meets the
time axis, and the value, just outside the light cone at the same height,
clear of the hyperbolas; then pauses for the narration. As the scene is
boosted, eased, into the green observer's frame, the reading's line and dot
dim but stay where they were, with a dimmed copy of the green vector in its
moving position, while its value fades out, where it would run into the
orange observer's speed,
so the previous situation stays in view beside the new one; green's axes
stand upright and orange's tilt. The second reading then fades in, on the
other side, and as the narration turns to the lines of simultaneity, both
space axes pulse: each reading line runs parallel to its observer's space
axis, and the two space axes are tilted toward each other.

The next animation will show why the situation changes when the worldlines
meet again: the elapsed proper times between the same departure and reunion
events can then be compared directly, making the time difference measurable.
"""

from __future__ import annotations

import math
from pathlib import Path

from spacetime_lab import (
    DIMMED_OPACITY,
    FADE_SECONDS,
    AnimationRenderer,
    Keyframes,
    Observer,
    ParametricCurve,
    event_marker,
    PULSE_SECONDS,
    fade_in,
    frame_count,
    pulse,
    label_character_width,
    label_position,
    rest_frame_observer,
    smoothstep,
)
from spacetime_lab.geometry import ARROW_SIZE, BLUE, GREEN, MID_GREY, ORANGE, VECTOR_THICKNESS, WORLDLINE_THICKNESS, Label, LineSegment, timelike_hyperbolas
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30
BOOST = 1.325
# The view spans -VIEW_EXTENT..VIEW_EXTENT on both axes.
VIEW_EXTENT = 5.0
VIEW_RANGE = (-VIEW_EXTENT, VIEW_EXTENT)
# The view, for this animation and for any slide showing it.
X_RANGE = VIEW_RANGE
T_RANGE = VIEW_RANGE

# The observers' identity colors, as in minkowski_twin_paradox, leaving blue
# and red to time and space: the observer at rest first is orange, the one
# made stationary by the boost green.
ORANGE_COLOR = ORANGE
GREEN_COLOR = GREEN
# The readings, line and value, are times, so blue, as in the series.
READING_COLOR = BLUE
# The hyperbolas: a shade darker than the light cone, as minkowski_rapidity's
# unit hyperbola, each ending at the view's border.
HYPERBOLA_COLOR = MID_GREY
# The width of one label character in coordinate units, for this view, and
# how far a label sits from what it measures.
LABEL_CHARACTER_WIDTH = label_character_width(VIEW_RANGE)
LABEL_OFFSET = 0.3
# Each observer's axes, in its own color, as it draws its lines of
# simultaneity -- its space axis and its parallels -- with them: a light
# tint of it, mixed this much with white, so its velocity vector, lying on
# its time axis in full color, stays the highlight. The tint is opaque, and
# as thick as the rest frame's axes, so it covers them where they meet, as
# a transparent one would turn muddy over their black. Its clock's ticks,
# one per unit of its own time, sit on its time axis in full color, each on
# its hyperbola, the first at the vector's tip. At the pulse, the space axes
# swell to full color, up to this many times thicker.
AXIS_TINT = 0.55
AXIS_PULSE_GROWTH = 1.0


def tint(color: list[int], amount: float) -> list[int]:
    """Return ``color`` mixed ``amount`` (0..1) of the way to white."""
    return [round(c + (255 - c) * amount) for c in color[:3]]
# How far a resting observer's speed is lifted above its arrowhead: beside a
# near-vertical vector's tip the light cone and the first hyperbola leave
# no room, so the label sits in the band between the first and second
# hyperbolas.
SPEED_LABEL_LIFT = 0.8
# How much farther a moving observer's speed is pushed out, per unit of
# speed: beside a vector near the light cone, the observer's own space axis
# runs close by, and the label must clear it.
SPEED_LABEL_PUSH = 0.9

# The timeline, in seconds: the empty grid; the observers fade in, with
# their axes and speeds, and after READING_DELAY_SECONDS the orange observer's
# reading of the green clock, followed by NARRATION_SECONDS. The reading
# dims, staying in place with a dimmed copy of the moving green vector, as
# the scene is boosted into the green observer's frame over BOOST_SECONDS,
# eased; after a moment the green observer's reading of the
# orange clock fades in; both space axes pulse as the narration turns to
# the lines of simultaneity; and END_NARRATION_SECONDS close.
EMPTY_GRID_SECONDS = 2.0
READING_DELAY_SECONDS = 3.0
NARRATION_SECONDS = 8.0
BOOST_SECONDS = 2.0
SETTLE_SECONDS = 1.0
END_NARRATION_SECONDS = 10.0
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice.
OBSERVERS_START = beat("observers", EMPTY_GRID_SECONDS, earliest=FADE_SECONDS)
FIRST_READING_START = beat("first_reading", OBSERVERS_START + FADE_SECONDS + READING_DELAY_SECONDS, earliest=OBSERVERS_START + FADE_SECONDS)
BOOST_START = beat("boost", FIRST_READING_START + FADE_SECONDS + NARRATION_SECONDS, earliest=FIRST_READING_START + FADE_SECONDS)
SECOND_READING_START = beat("second_reading", BOOST_START + BOOST_SECONDS + SETTLE_SECONDS, earliest=BOOST_START + BOOST_SECONDS)
# As the narration turns to the lines of simultaneity, both space axes
# pulse, tilted toward each other.
BOTH_RIGHT_START = beat("both_right", SECOND_READING_START + FADE_SECONDS + 3.0, earliest=SECOND_READING_START)
END = ending(
    SECOND_READING_START + FADE_SECONDS + END_NARRATION_SECONDS,
    earliest=max(SECOND_READING_START + FADE_SECONDS, BOTH_RIGHT_START + PULSE_SECONDS),
)
FRAME_COUNT = frame_count(END, FRAME_RATE)


OBSERVERS_OPACITY = fade_in(OBSERVERS_START)
FIRST_READING_OPACITY = fade_in(FIRST_READING_START).hold(BOOST_START - FIRST_READING_START - FADE_SECONDS).to(DIMMED_OPACITY, FADE_SECONDS, ease=smoothstep)
# The first reading's value fades out instead: dimmed, it would run into
# the orange observer's speed beside it.
FIRST_VALUE_OPACITY = fade_in(FIRST_READING_START).hold(BOOST_START - FIRST_READING_START - FADE_SECONDS).to(0.0, FADE_SECONDS, ease=smoothstep)
# The dimmed copy of the moving green vector appears as the boost starts,
# right under the live vector, which then moves off it.
GHOST_OPACITY = Keyframes(0.0).hold(BOOST_START).to(DIMMED_OPACITY, 0.0)
SECOND_READING_OPACITY = fade_in(SECOND_READING_START)
SPACE_AXES_PULSE = pulse(BOTH_RIGHT_START)
# The scene's boost: -BOOST cancels the green observer's own.
FRAME_BOOST = Keyframes(0.0).hold(BOOST_START).to(-BOOST, BOOST_SECONDS, ease=smoothstep)


def metric_hyperbolas() -> list[ParametricCurve]:
    """Return the timelike hyperbolas at one to four units of proper time, each ending at the view's border."""
    return timelike_hyperbolas(range(1, 5), color=HYPERBOLA_COLOR, steps=200, view_extent=VIEW_EXTENT)


def speed_label(rapidity: float, other_rapidity: float, color: list[int], opacity: float) -> Label:
    """Return an observer's speed, beside the tip of its unit vector.

    Perpendicular to the vector, on the side away from the other observer's
    vector, so the two labels never meet and, hanging outward, stay clear of
    the light cone; the faster the observer, the farther out, clear of its
    own space axis. The slower the observer, the more the label is lifted:
    beside a near-vertical vector's tip the light cone and the first
    hyperbola leave no room.
    """
    tip_x, tip_t = math.sinh(rapidity), math.cosh(rapidity)
    if rapidity >= other_rapidity:
        away_x, away_t = tip_t, -tip_x
    else:
        away_x, away_t = -tip_t, tip_x
    # Adding 0.0 turns a -0.00 into 0.00.
    speed = math.tanh(rapidity)
    text = f"v = {round(speed, 2) + 0.0:.2f}"
    label_x, label_t = label_position(
        tip_x, tip_t, away_x, away_t, text, LABEL_OFFSET + SPEED_LABEL_PUSH * abs(speed), LABEL_CHARACTER_WIDTH,
        x_range=VIEW_RANGE, t_range=VIEW_RANGE,
    )
    return Label(label_x, label_t + SPEED_LABEL_LIFT * (1.0 - abs(speed)), text, color=color, opacity=opacity)


def reading(moving_rapidity: float, opacity: float) -> tuple[LineSegment, Label]:
    """Return a reading of the moving clock: the line of simultaneity from its unit vector's tip to the time axis, and the time there.

    The value sits on the side away from the line, at its height, just
    outside the light cone: inside, the hyperbolas would run through it.
    """
    tip_x, tip_t = math.sinh(moving_rapidity), math.cosh(moving_rapidity)
    line = LineSegment(tip_x, tip_t, 0.0, tip_t, color=READING_COLOR, opacity=opacity)
    text = f"t = {tip_t:.2f}"
    side = -1.0 if tip_x > 0.0 else 1.0
    # The light cone crosses the line's height at x = ±t.
    label_x, label_t = label_position(
        side * tip_t, tip_t, side, 0.0, text, LABEL_OFFSET, LABEL_CHARACTER_WIDTH,
        x_range=VIEW_RANGE, t_range=VIEW_RANGE,
    )
    # Centered on the line's height.
    return line, Label(label_x, label_t + 0.15, text, color=READING_COLOR, opacity=opacity)


def axes_style(color: list[int]) -> dict:
    """Return an observer's axes' switches: both axes, in a light tint of its color, and its clock's ticks, in full color, on its time axis."""
    light = tint(color, AXIS_TINT)
    return {
        "show_time_axis": True,
        "show_spatial_axis": True,
        "time_axis_color": light,
        "spatial_axis_color": light,
        "show_time_axis_ticks": True,
        "time_axis_tick_color": color,
    }


def build_scene() -> tuple[Observer, Observer, list[Observer]]:
    """Build the rest frame and the two observers; return the rest frame, the orange observer, which carries the green one, and the readings' dots."""
    green_observer = Observer(
        tag="green_observer",
        **axes_style(GREEN_COLOR),
        show_proper_time_vector=True,
        proper_time_vector_color=GREEN_COLOR,
    )
    green_observer.set_hyperbolic_transform(BOOST)
    # The green observer is drawn in the orange one's frame, so boosting the
    # orange observer carries both, and fading it fades both.
    orange_observer = Observer(
        tag="orange_observer",
        **axes_style(ORANGE_COLOR),
        show_proper_time_vector=True,
        proper_time_vector_color=ORANGE_COLOR,
        sub_observers=[green_observer],
    )
    # Where each reading meets the time axis: drawn at the top level, over
    # the axis and the line.
    reading_time = math.cosh(BOOST)
    reading_dots = [
        event_marker("first_reading", 0.0, reading_time, color=READING_COLOR),
        event_marker("second_reading", 0.0, reading_time, color=READING_COLOR),
    ]
    rest_frame = rest_frame_observer(
        time_axis_name="t [yr]",
        spatial_axis_name="x [ly]",
        show_light_cone=True,
        show_parametric_curves=True,
        parametric_curves=metric_hyperbolas(),
        show_line_segments=True,
        sub_observers=[orange_observer, *reading_dots],
    )
    return rest_frame, orange_observer, reading_dots


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    rest_frame, orange_observer, reading_dots = scene
    observers_opacity = OBSERVERS_OPACITY.at(seconds)
    frame_boost = FRAME_BOOST.at(seconds)
    orange_observer.opacity = observers_opacity
    orange_observer.set_hyperbolic_transform(frame_boost)
    # The green observer is the orange one's only sub-observer.
    emphasis = SPACE_AXES_PULSE.at(seconds)
    for observer, color in ((orange_observer, ORANGE_COLOR), (orange_observer.sub_observers[0], GREEN_COLOR)):
        observer.spatial_axis_thickness = WORLDLINE_THICKNESS * (1.0 + AXIS_PULSE_GROWTH * emphasis)
        observer.spatial_axis_color = tint(color, AXIS_TINT * (1.0 - emphasis))

    # Each observer's rapidity in the diagram's frame.
    orange_rapidity = frame_boost
    green_rapidity = frame_boost + BOOST
    labels = [
        speed_label(orange_rapidity, green_rapidity, ORANGE_COLOR, observers_opacity),
        speed_label(green_rapidity, orange_rapidity, GREEN_COLOR, observers_opacity),
    ]
    # First the orange observer reads the green clock, before the
    # boost; then the green observer reads the orange clock, after it.
    first_opacity = FIRST_READING_OPACITY.at(seconds)
    second_opacity = SECOND_READING_OPACITY.at(seconds)
    first_line, first_label = reading(BOOST, first_opacity)
    first_label.opacity = FIRST_VALUE_OPACITY.at(seconds)
    second_line, second_label = reading(-BOOST, second_opacity)
    reading_dots[0].opacity = first_opacity
    reading_dots[1].opacity = second_opacity
    # The green vector in its moving position, drawn below the live
    # vectors.
    ghost = LineSegment(
        0.0, 0.0, math.sinh(BOOST), math.cosh(BOOST),
        color=GREEN_COLOR, thickness=VECTOR_THICKNESS, arrow_size=ARROW_SIZE, opacity=GHOST_OPACITY.at(seconds),
    )
    rest_frame.line_segments = [ghost, first_line, second_line]
    rest_frame.labels = labels + [first_label, second_label]
    return rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        title="Minkowski Transformation 2",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
