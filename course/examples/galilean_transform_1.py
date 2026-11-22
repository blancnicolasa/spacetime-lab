"""Illustrate Galilean spacetime with inertial and accelerated observers, sheared at any angle.

Galilean spacetime is defined by the Galilean transformation, time first,

    [t_B; x_B] = [[1, 0], [-v_B, 1]] [t_A; x_A],

where ``v_B`` is the velocity of an observer B relative to A. In this
model, time is absolute: all observers agree on the time coordinate.

The animation shows two inertial observers centered at the origin, A in
gold and B in purple, together with an accelerated observer in green. A
Galilean transformation appears as a shear of the spacetime diagram: the
relative velocity is the slope of an angle ``alpha``,

    v = tan(alpha)

so changing the observer's velocity corresponds to changing the shear angle.

Notice how the events slide along horizontal lines, which represent moments
equidistant in time from the origin. Events farther from the origin in time
slide faster than events near it, as the shear grows with t; and the shear
carries every worldline, the accelerated one too. But all distances are
preserved: the separation between events on each horizontal line does not
change, nor does the time between two horizontal lines. Shearing the
diagram is, literally, like viewing the same scene from a different angle.

The three worldlines fade in one at a time -- A in gold, B in purple, then
the accelerated observer in green. At one instant, the accelerated
observer moves just like an inertial observer with the same velocity: its
tangent there, that observer's worldline, is drawn lighter, with the
velocity vector [1, dx/dt] along it, and fades before A's frame swings like a
pendulum: sheared from 0 to +45 degrees, through -45 degrees, and back to
0, SWING_SECONDS per swing. As the swings start, the metric fades in,
centered on the origin: blue lines one hour apart, and red dots one
kilometer apart on the line t = 0 (see ``galilean_metric_1``). After two
swings, a red line joins two events at the same time -- A and the
accelerated observer at t = -1, d_sigma = 2 km apart -- and the metric
glides to its first event, A's. Through two more swings, carried along by
A's frame, it follows that event, and the red line's other end slides along
the metric's line of red dots, never leaving the second. Then the red line
gives way to a blue one joining two events at different times -- A at t = -3
and B at t = -1, d_tau = 2 h apart -- and the metric glides to A's event
at t = -3. Through two last swings, the last dying away like a pendulum
coming to rest, the blue line's other end slides along the metric's second
blue line: the Galilean transformation preserves both distances. At the end,
the red line comes back beside the blue one, and the metric glides home.

The view and the axes' names are slide 2.02's, from ``galilean_event_a``, in
km and hours. The metric draws all the diagram needs, so it shows no grid,
and its axes carry their names and units, not their values.
"""

from __future__ import annotations

import math
from pathlib import Path

import galilean_event_a as event

from spacetime_lab import (
    FADE_SECONDS,
    AnimationRenderer,
    Keyframes,
    Level,
    Observer,
    ParametricCurve,
    event_marker,
    fade_in,
    frame_count,
    galilean_metric_observer,
    rest_frame_observer,
    smoothstep,
)
from spacetime_lab.geometry import ARROW_SIZE, BLUE, GREEN, RED, VECTOR_THICKNESS, WORLDLINE_THICKNESS, Label, LineSegment
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30
# The view, for this animation and for any slide showing it: slide 2.02's,
# in km and hours.
X_RANGE = event.X_RANGE
T_RANGE = event.T_RANGE

# The observers' identity colors, leaving red and blue for the highlighted
# spatial and temporal separations.
A_COLOR = event.A_COLOR
B_COLOR = event.B_COLOR
# The separations' thickness, in pixels: a little bolder than the worldlines.
SEPARATION_THICKNESS = 4
# The separations' labels' size, in pixels: the coordinates' size.
NAME_SIZE = event.COORDINATE_SIZE
# Where B's name is written, beside its worldline at this time in B's own
# coordinates, within the view at any shear.
B_NAME_T = 2.5
# How far right of its worldline A's name is written, clear of it when
# sheared to -45 degrees.
A_NAME_X = 0.4


def accelerated_wobble(t: float) -> float:
    return math.sin(0.5 * t) + 0.5 * math.cos(t)


# Where the accelerated observer's worldline is centered: close to A, placed
# so that at A's time -1 it sits exactly 2 units from A. Its wobble reaches
# 1.5 either side, so it never comes closer to A's worldline than 0.7. The
# same as in minkowski_transform_1.
ACCELERATED_OFFSET = 2.0 - accelerated_wobble(-1.0)


def accelerated_x(t: float) -> float:
    """Return the accelerated observer's position, in A's frame, at A's time ``t``."""
    return ACCELERATED_OFFSET + accelerated_wobble(t)


def accelerated_velocity(t: float) -> float:
    """Return the accelerated observer's velocity, dx/dt, in A's frame, at A's time ``t``."""
    return 0.5 * math.cos(0.5 * t) - 0.5 * math.sin(t)


# The instant, in A's time, at which the accelerated observer is shown moving
# like an inertial observer: its event, the tangent to its worldline there,
# the worldline of the inertial observer with the same velocity, and its
# velocity vector, [1, dx/dt], along it. Where the worldline leans clearly,
# so the tangent stands apart from the vertical worldlines.
TANGENT_T = -2.0
# The inertial observer's worldline is drawn lighter than the accelerated
# one, which stays the scene's subject.
TANGENT_LINE_OPACITY = 0.5


# The highlighted separations, in A's frame, both between marked events: two
# events at the same time, exactly 2 apart (A's tick and the green dot at
# t = -1), and two events two units of time apart (A at t = -3, B at t = -1;
# B's 45-degree shear puts its t = -1 tick at x = -1). Each is measured by
# the metric centered on its first event, A's: the red one's far end lies on
# the metric's second red dot, the blue one's on its second blue line.
SPATIAL_SEPARATION = ((0.0, -1.0), (accelerated_x(-1.0), -1.0))
TEMPORAL_SEPARATION = ((0.0, -3.0), (-1.0, -1.0))
# Where their distances are written, in A's frame, carried along with it: the
# space distance above its line; the time distance left of its line, clear
# of B's worldline.
SPATIAL_NAME = (0.45, -0.55)
TEMPORAL_NAME = (-1.65, -2.35)

# The timeline, in seconds, following the narration; each step is followed by
# a pause for it. The three worldlines fade in one at a time -- observer A,
# then observer B, then the accelerated observer; at one instant, the
# accelerated observer's tangent shows the inertial observer it moves like,
# and fades before the swings. Then the metric fades in, centered on the
# origin, and the transformation swings like a pendulum: each swing goes to
# +45 degrees, through -45 degrees, and back to 0, as one smooth oscillation
# of SWING_SECONDS, SWINGS_PER_PART times. Then the red separation fades in,
# the metric glides to its first event, and the frame swings again, the
# metric following that event; then the red separation fades out as the blue
# one fades in, the metric glides to the blue one's first event, and the
# frame swings a last time, the last swing dying away, like a pendulum coming
# to rest: its size shrinks smoothly to nothing. At the end, the red
# separation comes back beside the blue one, and the metric glides home, to
# the origin.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice. The swings keep their own pace: the key points made
# during them start on their cues as the frame swings on, and each
# separation waits for the swings before it to end. The swings around the
# origin last until the narration turns to the red separation, as many as
# fit, each stretched a little so the last ends on that cue.
FADE_PAUSE_SECONDS = 0.5
SWING_SECONDS = 10.0
SWINGS_PER_PART = 2
# How long the metric takes to glide from one center to the next.
MOVE_SECONDS = 2.0
A_START = 0.5
B_START = beat("b", A_START + FADE_SECONDS + FADE_PAUSE_SECONDS, earliest=A_START + FADE_SECONDS)
ACCELERATED_START = beat("accelerated", B_START + FADE_SECONDS + FADE_PAUSE_SECONDS, earliest=B_START + FADE_SECONDS)
# The tangent fits in the pause before the swings, which keep their time
# without narration, as minkowski_transform_1 plays in step with them.
TANGENT_START = beat("tangent", ACCELERATED_START + FADE_SECONDS + 1.0, earliest=ACCELERATED_START + FADE_SECONDS)
SWINGS_START = beat("swings", ACCELERATED_START + FADE_SECONDS + 4.0, earliest=TANGENT_START + 2 * FADE_SECONDS)
SLIDE_POINT_START = beat("slide", SWINGS_START + SWING_SECONDS / 2, earliest=SWINGS_START)
FASTER_POINT_START = beat("faster", SWINGS_START + SWING_SECONDS, earliest=SLIDE_POINT_START)
CLEAN_POINT_START = beat("clean", SWINGS_START + 1.5 * SWING_SECONDS, earliest=FASTER_POINT_START)
# Without narration, the swings around the origin end SWINGS_PER_PART swings
# later; narrated, on the red separation's cue.
SWINGS_END = beat("spatial", SWINGS_START + SWINGS_PER_PART * SWING_SECONDS, earliest=SWINGS_START + SWING_SECONDS)
SWINGS_COUNT = max(1, round((SWINGS_END - SWINGS_START) / SWING_SECONDS))
SWINGS_PERIOD = (SWINGS_END - SWINGS_START) / SWINGS_COUNT


def part_swings(start: float, next_cue: str, gap: float) -> int:
    """Return how many swings a separation's part makes from ``start``: SWINGS_PER_PART, or as many whole swings as fit, at least one, before the narration reaches ``next_cue``, so a voice moving on sooner is not kept waiting.

    Without narration, the next cue falls ``gap`` after SWINGS_PER_PART
    swings, and the part makes them all.
    """
    next_time = beat(next_cue, start + SWINGS_PER_PART * SWING_SECONDS + gap, earliest=start + SWING_SECONDS)
    return max(1, min(SWINGS_PER_PART, int((next_time - start) // SWING_SECONDS)))


# The red separation fades in, then the metric glides to its first event.
SPATIAL_START = beat("spatial", SWINGS_END + 1.0, earliest=max(SWINGS_END, CLEAN_POINT_START))
SPATIAL_MOVE_START = SPATIAL_START + FADE_SECONDS
SPATIAL_SWINGS_START = beat("spatial_swings", SPATIAL_MOVE_START + MOVE_SECONDS + 2.0, earliest=SPATIAL_MOVE_START + MOVE_SECONDS)
SPATIAL_SWING_COUNT = part_swings(SPATIAL_SWINGS_START, "temporal", 1.0)
SPATIAL_SWINGS_END = SPATIAL_SWINGS_START + SPATIAL_SWING_COUNT * SWING_SECONDS
# The red separation gives way to the blue one as the metric glides to its
# first event.
TEMPORAL_START = beat("temporal", SPATIAL_SWINGS_END + 1.0, earliest=SPATIAL_SWINGS_END)
TEMPORAL_SWINGS_START = beat("temporal_swings", TEMPORAL_START + MOVE_SECONDS + 2.0, earliest=TEMPORAL_START + MOVE_SECONDS)
TEMPORAL_SWING_COUNT = part_swings(TEMPORAL_SWINGS_START, "ending", 0.0)
TEMPORAL_SWINGS_END = TEMPORAL_SWINGS_START + TEMPORAL_SWING_COUNT * SWING_SECONDS
# Both separations together, and the metric back home.
ENDING_START = beat("ending", TEMPORAL_SWINGS_END, earliest=TEMPORAL_SWINGS_END)
END = ending(ENDING_START + MOVE_SECONDS + 5.0, earliest=ENDING_START + MOVE_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)
# The three parts of the swings: around the origin, the red separation, and
# the blue one.
SWING_PART_STARTS = (SWINGS_START, SPATIAL_SWINGS_START, TEMPORAL_SWINGS_START)
SWING_PART_COUNTS = (SWINGS_COUNT, SPATIAL_SWING_COUNT, TEMPORAL_SWING_COUNT)
SWING_PART_PERIODS = (SWINGS_PERIOD, SWING_SECONDS, SWING_SECONDS)


A_OPACITY = fade_in(A_START)
B_OPACITY = fade_in(B_START)
ACCELERATED_OPACITY = fade_in(ACCELERATED_START)
METRIC_OPACITY = fade_in(SWINGS_START)
# The red separation steps aside for the blue one, and comes back at the end.
SPATIAL_OPACITY = (
    fade_in(SPATIAL_START)
    .hold(TEMPORAL_START - SPATIAL_START - FADE_SECONDS)
    .to(0.0, FADE_SECONDS, ease=smoothstep)
    .hold(ENDING_START - TEMPORAL_START - FADE_SECONDS)
    .to(1.0, FADE_SECONDS, ease=smoothstep)
)
TEMPORAL_OPACITY = fade_in(TEMPORAL_START)
# The tangent shows until just before the swings start.
TANGENT_OPACITY = (
    Keyframes(0.0)
    .hold(TANGENT_START)
    .to(1.0, FADE_SECONDS, ease=smoothstep)
    .hold(SWINGS_START - TANGENT_START - 2 * FADE_SECONDS)
    .to(0.0, FADE_SECONDS, ease=smoothstep)
)
# The swings' size, as a fraction of the maximum: full until the last swing,
# then shrinking smoothly to 0 over it.
SWING_SIZE = Keyframes(1.0).hold(TEMPORAL_SWINGS_END - SWING_SECONDS).to(0.0, SWING_SECONDS, ease=smoothstep)


def metric_center_path(spatial_first: tuple[float, float], temporal_first: tuple[float, float]) -> Keyframes:
    """Return the metric's center over time, in A's frame: the origin, then ``spatial_first``, the red separation's first event, then ``temporal_first``, the blue one's, and home.

    Each animation passes its own separations' first events, on this
    shared timeline.
    """
    path = Keyframes((0.0, 0.0)).hold(SPATIAL_MOVE_START).to(spatial_first, MOVE_SECONDS, ease=smoothstep)
    path.hold(TEMPORAL_START - path.duration).to(temporal_first, MOVE_SECONDS, ease=smoothstep)
    return path.hold(ENDING_START - path.duration).to((0.0, 0.0), MOVE_SECONDS, ease=smoothstep)


METRIC_CENTER_PATH = metric_center_path(SPATIAL_SEPARATION[0], TEMPORAL_SEPARATION[0])


def swing_angle(seconds: float, maximum: float) -> float:
    """Return the transformation angle at ``seconds``.

    0 until the swings; then, in each part, a sine of its period,
    held at 0 between the parts while the metric glides to its next center,
    dying away on the last swing, and at 0 after it.
    """
    for start, count, period in zip(SWING_PART_STARTS, SWING_PART_COUNTS, SWING_PART_PERIODS):
        if start <= seconds < start + count * period:
            return SWING_SIZE.at(seconds) * maximum * math.sin(2.0 * math.pi * (seconds - start) / period)
    return 0.0


def sheared(point: tuple[float, float], angle: float) -> tuple[float, float]:
    """Return where ``point``, in A's frame, lies in the rest frame when A's frame is sheared by ``angle``."""
    x, t = point
    return x + math.tan(angle) * t, t


def accelerated_worldline() -> ParametricCurve:
    """Return a worldline whose changing slope represents acceleration."""
    return ParametricCurve(
        callback=lambda t: (accelerated_x(t), t),
        p_min=-10.0,
        p_max=10.0,
        steps=240,
        color=GREEN,
        thickness=WORLDLINE_THICKNESS,
    )


def proper_time_events(worldline: ParametricCurve) -> list[tuple[float, float]]:
    """Return worldline positions at every integer value of proper time."""
    first_t = math.ceil(worldline.p_min)
    last_t = math.floor(worldline.p_max)
    return [worldline.evaluate(float(t)) for t in range(first_t, last_t + 1)]


def tangent_worldline() -> LineSegment:
    """Return the worldline of the inertial observer moving like the accelerated one at TANGENT_T: its tangent there, across the view."""
    x, velocity = accelerated_x(TANGENT_T), accelerated_velocity(TANGENT_T)
    # Where it enters and leaves the view: through its bottom and top, or
    # through its sides.
    bounds = sorted((TANGENT_T + (edge - x) / velocity for edge in X_RANGE))
    t_start, t_end = max(T_RANGE[0], bounds[0]), min(T_RANGE[1], bounds[1])
    return LineSegment(
        x + velocity * (t_start - TANGENT_T), t_start, x + velocity * (t_end - TANGENT_T), t_end,
        color=GREEN, opacity=0.0,
    )


def tangent_vector() -> LineSegment:
    """Return the accelerated observer's velocity vector at TANGENT_T, [1, dx/dt], from its event, in the series' time color."""
    x, velocity = accelerated_x(TANGENT_T), accelerated_velocity(TANGENT_T)
    return LineSegment(
        x, TANGENT_T, x + velocity, TANGENT_T + 1.0,
        color=BLUE, thickness=VECTOR_THICKNESS, arrow_size=ARROW_SIZE, level=Level.VECTORS, opacity=0.0,
    )


def name(position: tuple[float, float], text: str, color) -> Label:
    """Return the label ``text``, with math, at ``position``, at NAME_SIZE, hidden until shown."""
    return Label(*position, text, text_size=NAME_SIZE, color=color, opacity=0.0)


def build_scene() -> tuple:
    """Build the scene; return the rest frame, observers A and B, the accelerated worldline with its marks, the two separations with their names, the tangent with its event, and the metric."""
    worldline = accelerated_worldline()
    proper_time_marks = proper_time_events(worldline)
    observer_a = Observer(
        tag="observer_a",
        show_time_axis=True,
        show_time_axis_ticks=True,
        time_axis_color=A_COLOR,
        show_parametric_curves=True,
        parametric_curves=[worldline],
    )
    # In A's frame, so they are sheared along with it.
    (x0, t0), (x1, t1) = SPATIAL_SEPARATION
    spatial = LineSegment(x0, t0, x1, t1, color=RED, thickness=SEPARATION_THICKNESS)
    (x0, t0), (x1, t1) = TEMPORAL_SEPARATION
    temporal = LineSegment(x0, t0, x1, t1, color=BLUE, thickness=SEPARATION_THICKNESS)
    tangent = (tangent_worldline(), tangent_vector())
    observer_a.line_segments = [spatial, temporal, *tangent]
    observer_a.show_line_segments = True
    spatial_name = name(SPATIAL_NAME, r"$\mathrm{d}\sigma = 2$ km", RED)
    temporal_name = name(TEMPORAL_NAME, r"$\mathrm{d}\tau = 2$ h", BLUE)
    observer_a.labels = [Label(A_NAME_X, event.NAME_T, "A", color=A_COLOR), spatial_name, temporal_name]
    observer_b = Observer(
        tag="observer_b",
        show_time_axis=True,
        show_time_axis_ticks=True,
        time_axis_color=B_COLOR,
        labels=[Label(0.2, B_NAME_T, "B", color=B_COLOR)],
    )
    # Observer B is the second inertial frame. Its fixed 45-degree shear
    # keeps its purple time axis visible while observer A's frame is animated.
    observer_b.set_shear_transform(math.radians(45.0))
    observer_a.sub_observers.append(observer_b)

    marks = [event_marker(f"proper_time_event_{index}", x, t, color=GREEN) for index, (x, t) in enumerate(proper_time_marks)]
    observer_a.sub_observers += marks
    tangent_event = event_marker("tangent_event", accelerated_x(TANGENT_T), TANGENT_T, color=GREEN)
    observer_a.sub_observers.append(tangent_event)

    # In the rest frame, so it keeps its shape as it follows its center.
    metric = galilean_metric_observer("metric", X_RANGE[1], reach=2 * X_RANGE[1], center_color=event.EVENT_COLOR)
    metric.opacity = 0.0

    # Only the axes and their names, with their units: the metric draws the
    # rest, so neither the grid nor the axes' values are shown.
    rest_frame = rest_frame_observer(
        time_axis_name="t [h]",
        spatial_axis_name="x [km]",
        show_grid=False,
        show_grid_coordinates=False,
        sub_observers=[metric, observer_a],
    )
    return rest_frame, observer_a, observer_b, worldline, marks, (spatial, spatial_name), (temporal, temporal_name), (*tangent, tangent_event), metric


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    rest_frame, observer_a, observer_b, worldline, marks, spatial, temporal, tangent, metric = scene
    # B and the accelerated observer are drawn inside A's frame, so A's
    # opacity multiplies theirs; each fades in once A is shown.
    observer_a.opacity = A_OPACITY.at(seconds)
    observer_b.opacity = B_OPACITY.at(seconds)
    worldline.opacity = ACCELERATED_OPACITY.at(seconds)
    for mark in marks:
        mark.opacity = worldline.opacity
    for separation, opacity in ((spatial, SPATIAL_OPACITY), (temporal, TEMPORAL_OPACITY), (tangent, TANGENT_OPACITY)):
        for element in separation:
            element.opacity = opacity.at(seconds)
    tangent[0].opacity *= TANGENT_LINE_OPACITY
    angle = swing_angle(seconds, math.radians(45.0))
    observer_a.set_shear_transform(angle)
    metric.opacity = METRIC_OPACITY.at(seconds)
    metric.set_pos(*sheared(METRIC_CENTER_PATH.at(seconds), angle))
    return rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        title="Galilean Spacetime: Shearing Observers",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
