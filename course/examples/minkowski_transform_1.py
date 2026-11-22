"""Illustrate Minkowski spacetime with a hyperbolic rotation.

This animation follows the structure of ``galilean_transform_1.py`` but
replaces the Galilean shear with a Lorentzian hyperbolic rotation. The
transformation is a double shear coupled with a scale factor. Using the
ordinary diagram angle ``alpha``, its coefficient is ``tan(alpha)`` and

    eta = atanh(tan(alpha))

is the corresponding rapidity, or hyperbolic angle. The transformation is

    x' = cosh(eta)*x - sinh(eta)*t
    t' = cosh(eta)*t - sinh(eta)*x.

A hyperbolic rotation is nothing more than a shear on hyperboles: events
move along their Minkowski hyperbola instead of along the horizontal lines of
Galilean spacetime. The orange and purple observers are inertial observers.
The ticks indicate their proper time. As the hyperbolic rotation increases,
their clock ticks slower relative to the rest frame, demonstrating time dilation.
The green observer is accelerated. The events that constitute its worldline
also follow hyperbolic paths. Its dots mark the events at A's whole-number
times, not its own proper time, which does not tick at a constant rate
against A's; they make the events visibly slide along the hyperbolas.

The three worldlines fade in one at a time -- orange, purple, then green --
before the hyperbolic rotation swings like a pendulum: from 0 to
+ALPHA_MAX, through -ALPHA_MAX, and back to 0, ten seconds per swing. The
timeline is the Galilean animation's, so the two play in step side by side.

As the swings start, the metric fades in, in the series' colors, centered
on the origin: its light cone, its blue hyperbolas, one unit of time apart,
and its red ones, one unit of space apart. After two swings, as in the
Galilean animation, a red line joins two events simultaneous for A -- A's
tick and the green dot at t = -1, exactly two units apart -- and the metric
glides to its first event, A's. Through two more swings, it follows that
event as A's frame carries it along an origin hyperbola, and the red line's
other end, 2 away, slides along the metric's hyperbola 2. Then the red line
gives way to a blue one, joining B's tick at B's time -1 to the event of A
exactly two units of time before it, marked between A's ticks; the metric
glides to that event, and through two last swings, the last dying away like
a pendulum coming to rest, the blue line's other end slides along the
metric's hyperbola 2 too. At the end, the red line comes back beside the
blue one, and the metric glides home. Following the series' colors, red is
a distance in space and blue a duration in time.

Unlike in the Galilean animation, both lines change length on screen as
their events slide along hyperbolas, and the red line tilts: events
simultaneous for A are no longer simultaneous in the rest frame. Yet their
Minkowski lengths never change: the hyperbolic rotation preserves them.
Their distances, d_sigma = 2 ly and d_tau = 2 yr, are written beside them,
following them as they swing. The metric draws all the diagram needs, its
light cone included, so it shows no grid and no other light cone, and its
axes carry their names and units, not their values.

As in the Galilean animation, before the swings, the accelerated observer
is shown moving, at one instant, like an inertial observer: its tangent
there, drawn lighter, with its velocity vector along it -- one unit of its
own time, [gamma, gamma v], as slide 3.09 draws velocity vectors.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

import galilean_transform_1 as galilean

from spacetime_lab import (
    AnimationRenderer,
    Level,
    Observer,
    ParametricCurve,
    center_cross,
    event_marker,
    fade_in,
    rapidity_from_angle,
    rest_frame_observer,
)
from spacetime_lab.geometry import (
    ARROW_SIZE,
    BLUE,
    GREEN,
    ORANGE,
    PURPLE,
    RED,
    LABEL_HEIGHT,
    LABEL_TEXT_SIZE,
    VECTOR_THICKNESS,
    WORLDLINE_THICKNESS,
    LineSegment,
    label_character_width,
    label_width,
    spacelike_hyperbolas,
    timelike_hyperbolas,
)

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30
ALPHA_MAX = math.pi / 5

# The view spans -VIEW_EXTENT..VIEW_EXTENT on both axes.
VIEW_EXTENT = 5.0
VIEW_RANGE = (-VIEW_EXTENT, VIEW_EXTENT)
# The view, for this animation and for any slide showing it.
X_RANGE = VIEW_RANGE
T_RANGE = VIEW_RANGE

# The observers' identity colors, leaving red and blue for the highlighted
# spatial and temporal separations.
A_COLOR = ORANGE
B_COLOR = PURPLE


def accelerated_wobble(t: float) -> float:
    return math.sin(0.5 * t) + 0.5 * math.cos(t)


# Where the accelerated observer's worldline is centered: close to A, placed
# so that at A's time -1 it sits exactly 2 units from A, a whole number of
# hyperbolas. Its wobble reaches 1.5 either side, so it never comes closer
# to A's worldline than 0.7.
ACCELERATED_OFFSET = 2.0 - accelerated_wobble(-1.0)


def accelerated_x(t: float) -> float:
    """Return the accelerated observer's position, in A's frame, at A's time ``t``."""
    return ACCELERATED_OFFSET + accelerated_wobble(t)


def b_tick(tau: float) -> tuple[float, float]:
    """Return B's tick at B's proper time ``tau``, in A's frame."""
    eta = rapidity_from_angle(ALPHA_MAX)
    return math.sinh(eta) * tau, math.cosh(eta) * tau


def a_time_before(event: tuple[float, float], distance: float) -> float:
    """Return A's time at the event of A's worldline ``distance`` units of time before ``event``, in A's frame."""
    x, t = event
    return t - math.sqrt(distance * distance + x * x)


# The highlighted separations, in A's frame, both between marked events, and
# both 2 apart, as in the Galilean animation: two events simultaneous for A
# (A's tick and the green dot at t = -1), and two timelike-separated events:
# B's tick at B's time -1, and the event of A exactly 2 before it. No tick of
# A lies a whole time distance from a tick of B, so that event is marked on
# its own, between A's ticks.
SPATIAL_SEPARATION = ((0.0, -1.0), (accelerated_x(-1.0), -1.0))
TEMPORAL_SEPARATION = ((0.0, a_time_before(b_tick(-1.0), 2.0)), b_tick(-1.0))
# Where their Minkowski distances are written, as in the Galilean
# animation: the space distance above its line, the time distance left of
# it. Unlike there, the lines tilt and stretch as they swing, so each name
# follows the middle of its line as it is on screen, NAME_GAP clear of it;
# at times it crosses another worldline.
NAME_GAP = 0.15
ABOVE = (0.0, 1.0)
LEFT = (-1.0, 0.0)


def minkowski_distance(separation: tuple[tuple[float, float], tuple[float, float]]) -> float:
    """Return a separation's Minkowski distance: its time distance if it is timelike, its space distance if spacelike."""
    (x0, t0), (x1, t1) = separation
    return math.sqrt(abs((t1 - t0) ** 2 - (x1 - x0) ** 2))


# The accelerated observer's tangent, as in the Galilean animation, at the
# same instant: the inertial observer it moves like then, drawn lighter, and
# its velocity vector, one unit of its own time along it, ending on the first
# hyperbola centered on its event (see slide 3.09).
TANGENT_T = galilean.TANGENT_T

# The timeline, in seconds, galilean_transform_1's, so the two animations
# play in step side by side: the three worldlines fade in one at a time --
# observer A, then observer B, then the accelerated observer. Then the
# transformation swings like a pendulum, to +ALPHA_MAX, through -ALPHA_MAX,
# and back to 0, in three parts of two swings: around the origin, around the
# red separation, and around the blue one, the metric gliding to each
# separation's first event between the parts, and the last swing dying away
# like a pendulum coming to rest.
A_START = galilean.A_START
B_START = galilean.B_START
ACCELERATED_START = galilean.ACCELERATED_START
FRAME_COUNT = galilean.FRAME_COUNT
swing_angle = galilean.swing_angle

A_OPACITY = fade_in(A_START)
B_OPACITY = fade_in(B_START)
ACCELERATED_OPACITY = fade_in(ACCELERATED_START)
SPATIAL_OPACITY = galilean.SPATIAL_OPACITY
TEMPORAL_OPACITY = galilean.TEMPORAL_OPACITY
TANGENT_OPACITY = galilean.TANGENT_OPACITY

# The metric fades in as the swings start, centered on the origin, and on
# the Galilean metric's timeline, carried by A's frame, moves to this
# animation's own separations: the origin, then the red separation's first
# event, then the blue one's, and home. Its hyperbolas run past the view's
# border wherever it is centered.
# Far enough for the farthest center, blue's first event at the swing's
# extreme, about (-3.9, -5.4), some 5.4 units from the origin.
METRIC_REACH = 6.0
METRIC_OPACITY = galilean.METRIC_OPACITY
METRIC_CENTER_PATH = galilean.metric_center_path(SPATIAL_SEPARATION[0], TEMPORAL_SEPARATION[0])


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


def moving_metric() -> Observer:
    """Return the metric that follows its center: its light cone and its hyperbolas, in the series' colors, running past the view's border wherever it is centered; its center marked with a black cross, as the Galilean metric's."""
    style = {"steps": 300, "view_extent": VIEW_EXTENT + METRIC_REACH}
    return Observer(
        tag="moving_metric",
        show_light_cone=True,
        show_parametric_curves=True,
        parametric_curves=spacelike_hyperbolas(range(1, 5), **style) + timelike_hyperbolas(range(1, 5), **style),
        line_segments=center_cross(),
        show_line_segments=True,
        opacity=0.0,
    )


def plain_text(text: str) -> str:
    """Return ``text`` as it reads on screen, each math command as one letter, to size it."""
    return re.sub(r"\\[a-z]+", "x", text).replace("$", "")


def boosted(point: tuple[float, float], eta: float) -> tuple[float, float]:
    """Return where ``point``, in A's frame, lies in the rest frame when A's frame is boosted by rapidity ``eta``."""
    x, t = point
    return math.cosh(eta) * x + math.sinh(eta) * t, math.sinh(eta) * x + math.cosh(eta) * t


def beside(separation: tuple[tuple[float, float], tuple[float, float]], eta: float, text: str, side: tuple[float, float]) -> tuple[float, float]:
    """Return the top-left corner of the name ``text`` written NAME_GAP beside the middle of ``separation``, boosted by ``eta``, on its ``side``."""
    (x0, t0), (x1, t1) = (boosted(point, eta) for point in separation)
    length = math.hypot(x1 - x0, t1 - t0)
    normal_x, normal_t = (t0 - t1) / length, (x1 - x0) / length
    if normal_x * side[0] + normal_t * side[1] < 0.0:
        normal_x, normal_t = -normal_x, -normal_t
    scale = galilean.NAME_SIZE / LABEL_TEXT_SIZE
    width = label_width(plain_text(text), label_character_width(X_RANGE) * scale)
    height = LABEL_HEIGHT * scale
    # The text's center, far enough along the normal for its box to clear
    # the line by NAME_GAP.
    reach = NAME_GAP + (width * abs(normal_x) + height * abs(normal_t)) / 2.0
    center_x, center_t = (x0 + x1) / 2.0 + reach * normal_x, (t0 + t1) / 2.0 + reach * normal_t
    return center_x - width / 2.0, center_t + height / 2.0


def tangent_vector() -> LineSegment:
    """Return the accelerated observer's velocity vector at TANGENT_T, from its event: one unit of its own time, [gamma, gamma * v], in the series' time color."""
    x, velocity = accelerated_x(TANGENT_T), galilean.accelerated_velocity(TANGENT_T)
    gamma = 1.0 / math.sqrt(1.0 - velocity * velocity)
    return LineSegment(
        x, TANGENT_T, x + gamma * velocity, TANGENT_T + gamma,
        color=BLUE, thickness=VECTOR_THICKNESS, arrow_size=ARROW_SIZE, level=Level.VECTORS, opacity=0.0,
    )


def build_scene() -> tuple:
    """Build the scene; return the rest frame, observers A and B, the accelerated worldline with its dots, the two separations with their names, and the tangent."""
    worldline = accelerated_worldline()
    observer_a = Observer(
        tag="observer_a",
        show_time_axis=True,
        show_time_axis_ticks=True,
        time_axis_color=A_COLOR,
        show_parametric_curves=True,
        parametric_curves=[worldline],
    )
    # In A's frame, so they are rotated along with it.
    (x0, t0), (x1, t1) = SPATIAL_SEPARATION
    spatial = LineSegment(x0, t0, x1, t1, color=RED, thickness=galilean.SEPARATION_THICKNESS)
    (x0, t0), (x1, t1) = TEMPORAL_SEPARATION
    temporal = LineSegment(x0, t0, x1, t1, color=BLUE, thickness=galilean.SEPARATION_THICKNESS)
    tangent = (galilean.tangent_worldline(), tangent_vector())
    observer_a.line_segments = [spatial, temporal, *tangent]
    observer_a.show_line_segments = True
    # In the rest frame, placed beside their lines at each frame.
    spatial_name = galilean.name((0.0, 0.0), rf"$\mathrm{{d}}\sigma = {round(minkowski_distance(SPATIAL_SEPARATION), 6):g}$ ly", RED)
    temporal_name = galilean.name((0.0, 0.0), rf"$\mathrm{{d}}\tau = {round(minkowski_distance(TEMPORAL_SEPARATION), 6):g}$ yr", BLUE)
    observer_b = Observer(
        tag="observer_b",
        show_time_axis=True,
        show_time_axis_ticks=True,
        time_axis_color=B_COLOR,
    )
    observer_b.set_hyperbolic_transform(rapidity_from_angle(ALPHA_MAX))
    observer_a.sub_observers.append(observer_b)
    # The accelerated observer's events at A's whole-number times.
    marks = [
        event_marker(f"accelerated_event_{t}", accelerated_x(float(t)), float(t), color=GREEN)
        for t in range(math.ceil(worldline.p_min), math.floor(worldline.p_max) + 1)
    ]
    observer_a.sub_observers += marks
    # The blue separation's event on A's worldline, between A's ticks.
    observer_a.sub_observers.append(event_marker("temporal_event", *TEMPORAL_SEPARATION[0], color=A_COLOR))
    # In the rest frame, so it keeps its shape as it follows its center.
    metric = moving_metric()

    rest_frame = rest_frame_observer(
        time_axis_name="t [yr]",
        spatial_axis_name="x [ly]",
        # Only the axes and their names, with their units: the metric draws
        # the rest, its light cone included, so neither the grid, the axes'
        # values nor the origin's light cone are shown.
        show_grid=False,
        show_grid_coordinates=False,
        labels=[spatial_name, temporal_name],
        sub_observers=[metric, observer_a],
    )
    return rest_frame, observer_a, observer_b, worldline, marks, (spatial, spatial_name), (temporal, temporal_name), tangent, metric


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
    tangent[0].opacity *= galilean.TANGENT_LINE_OPACITY
    eta = rapidity_from_angle(swing_angle(seconds, ALPHA_MAX))
    observer_a.set_hyperbolic_transform(eta)
    for (_, name), separation, side in ((spatial, SPATIAL_SEPARATION, ABOVE), (temporal, TEMPORAL_SEPARATION, LEFT)):
        name.x, name.t = beside(separation, eta, name.text, side)
    metric.opacity = METRIC_OPACITY.at(seconds)
    metric.set_pos(*boosted(METRIC_CENTER_PATH.at(seconds), eta))
    return rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        title="Minkowski Spacetime: Hyperbolic Rotation",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
