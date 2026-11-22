"""Draw velocity vectors in the Euclidean plane, where time is not shown.

This follows ``timespace_derivative_1``, and sets up the spacetime velocity
to come. It draws the same two curves as ``timespace_diagram_1``, A in
orange and B in green, but reads them differently: here both axes are
spatial, ``x [m]`` and ``y [m]``, the plane of a map seen from above, and
each curve is a path in it. The time dimension is not shown: time is only
the parameter along each path, the object being at (x(t), y(t)) at time t.

An object's velocity vector is simply the derivative of its position,

    v(t) = [dx/dt, dy/dt],

drawn from the object, tangent to its path. Its magnitude is the speed: a
long vector is a fast object, a short one a slow object. And the speed has
nothing to do with how steep the path is: the same path can be run at any
pace. So the objects are given their own paces, chosen to make the point.
A runs fast, FAST_A, up its steep start and through its dip, and slows to
a crawl, SLOW_A, up its steep final stretch: a long vector and a short one
on equally steep ground. B keeps one steady, moderate pace, its vector the
same length on its slopes and on its flat stretch.

The animation follows the narration, one step at a time, with a pause after
each. The empty plane fades in, its axes both in meters, and the axes'
names pulse, to stress that this time both are space. A and B trace
their paths, sped up, both arriving at once; their clocks' ticks are left
for later. Then both objects run again, at a steady fraction of their real
pace, each carrying its velocity vector, until A is near the end of its
slow, steep final stretch, B keeping its steady pace while the narration
turns to it. Everything is in black and grey, but for the paths:
the series' colors for time and space come later, with spacetime.
"""

from __future__ import annotations

import bisect
import math
from pathlib import Path

import timespace_diagram_1 as timespace

from spacetime_lab import (
    FADE_SECONDS,
    PULSE_SECONDS,
    AnimationRenderer,
    Keyframes,
    Level,
    Observer,
    ParametricCurve,
    event_marker,
    fade_in,
    formula,
    pulse,
    frame_count,
    rest_frame_observer,
    smoothstep,
)
from spacetime_lab.geometry import ARROW_SIZE, BLACK, LABEL_TEXT_SIZE, VECTOR_THICKNESS, WORLDLINE_THICKNESS, Label, LineSegment
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30
# The view, for this animation and for any slide showing it: the plane, in
# meters on both axes. The library's time axis serves as the y axis.
X_RANGE = (-1.0, 10.0)
T_RANGE = (-1.0, 10.0)

UNIT_COLOR = BLACK
VECTOR_COLOR = BLACK

# The paths are timespace_diagram_1's curves, y = A(x) and y = B(x), from
# x = 0 to END_X.
END_X = timespace.END_TIME
PATH_SHAPES = [timespace.position_a, timespace.position_b]
COLORS = timespace.CURVE_COLORS
# Each path's name, as a function of the time it is parameterized by, as in
# timespace_diagram_1.
NAMES = ["A(t)", "B(t)"]
# The vectors' names, v_A and v_B: formulas from formulas.txt, for the
# subscripts, scaled to the size of the diagram's labels.
VECTOR_NAMES = ["velocity_a", "velocity_b"]
VECTOR_NAME_SCALE = 0.6

# A's paces, in m/s: fast, then slowing over SLOWDOWN_X to a crawl up its
# steep final stretch. B keeps one pace, set so it arrives with A.
FAST_A = 1.4
SLOW_A = 0.35
SLOWDOWN_X = (6.6, 7.6)
# A's position along its path where the narration turns to it crawling up
# the steep stretch.
STEEP_X_A = 7.6
# Where the second run stops: A near the end of its slow, steep stretch,
# late enough for B to keep moving while the narration turns to it, early
# enough for both to stay clear of their paths' ends and their names.
STOP_X_A = 8.85


def pace_a(x: float) -> float:
    """Return A's speed, in m/s, where its path is at ``x``."""
    low, high = SLOWDOWN_X
    return FAST_A + (SLOW_A - FAST_A) * smoothstep(min(max((x - low) / (high - low), 0.0), 1.0))


class Motion:
    """An object running along the path y = shape(x), from x = 0 to END_X, at the speed pace(x).

    The path is sampled finely; the time at each sample accumulates the
    length of each step over the speed there. Position and velocity at any
    time are read off the samples.
    """

    SAMPLES = 3000

    def __init__(self, shape, pace):
        self.shape = shape
        self.pace = pace
        self.xs = [END_X * k / self.SAMPLES for k in range(self.SAMPLES + 1)]
        self.times = [0.0]
        for x0, x1 in zip(self.xs, self.xs[1:]):
            length = math.hypot(x1 - x0, shape(x1) - shape(x0))
            self.times.append(self.times[-1] + length / pace((x0 + x1) / 2.0))
        self.duration = self.times[-1]

    def x_at(self, t: float) -> float:
        """Return where the object is along x at time ``t``, held at the ends."""
        t = min(max(t, 0.0), self.duration)
        k = min(bisect.bisect_right(self.times, t), self.SAMPLES)
        t0, t1 = self.times[k - 1], self.times[k]
        x0, x1 = self.xs[k - 1], self.xs[k]
        return x0 + (x1 - x0) * (t - t0) / (t1 - t0)

    def time_at(self, x: float) -> float:
        """Return when the object is at ``x`` along its path."""
        k = min(max(bisect.bisect_right(self.xs, x), 1), self.SAMPLES)
        x0, x1 = self.xs[k - 1], self.xs[k]
        t0, t1 = self.times[k - 1], self.times[k]
        return t0 + (t1 - t0) * (x - x0) / (x1 - x0)

    def position(self, t: float) -> tuple[float, float]:
        """Return the object's position (x, y) at time ``t``."""
        x = self.x_at(t)
        return x, self.shape(x)

    def velocity(self, t: float, step: float = 1e-4) -> tuple[float, float]:
        """Return the object's velocity [dx/dt, dy/dt] at time ``t``: along the path, its magnitude the pace there."""
        x = self.x_at(t)
        slope = (self.shape(x + step) - self.shape(x - step)) / (2.0 * step)
        speed = self.pace(x)
        norm = math.hypot(1.0, slope)
        return speed / norm, speed * slope / norm


MOTION_A = Motion(timespace.position_a, pace_a)
# B's steady pace: its path's length over A's time, so both arrive together.
B_PACE = Motion(timespace.position_b, lambda x: 1.0).duration / MOTION_A.duration
MOTION_B = Motion(timespace.position_b, lambda x: B_PACE)
MOTIONS = [MOTION_A, MOTION_B]
STOP_TIME = MOTION_A.time_at(STOP_X_A)


# The timeline, in seconds, following the narration; each step is followed by
# a pause for it. The plane fades in; the axes' names pulse; A and B trace
# their paths, sped up to
# TRACE_SECONDS; both run again, at REPLAY_RATE of their real pace,
# carrying their velocity vectors, until A is near the end of its steep
# stretch, so that B is still moving as the narration turns to its steady
# pace; the closing narration.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice. The run with the vectors keeps its pace: its start is
# set so that A reaches its steep stretch on the steep stretch's cue.
TRACE_SECONDS = 10.0
REPLAY_RATE = 0.75
REPLAY_SECONDS = STOP_TIME / REPLAY_RATE
# How long after the run starts A reaches its steep stretch.
STEEP_OFFSET = MOTION_A.time_at(STEEP_X_A) / REPLAY_RATE
DIAGRAM_START = 0.5
AXES_PULSE_START = beat("axes_pulse", 3.0, earliest=DIAGRAM_START + FADE_SECONDS)
TRACE_START = beat("trace", AXES_PULSE_START + PULSE_SECONDS + 1.0, earliest=AXES_PULSE_START + PULSE_SECONDS)
# The narration notes that time is not shown, while A and B trace their paths.
TIME_POINT = beat("time_hidden", TRACE_START + TRACE_SECONDS / 2.0, earliest=TRACE_START)
VECTOR_START = beat("vectors", TRACE_START + TRACE_SECONDS + 4.0, earliest=TRACE_START + TRACE_SECONDS)
MAGNITUDE_POINT = beat("magnitude", VECTOR_START + FADE_SECONDS + 5.0, earliest=VECTOR_START + FADE_SECONDS)
STEEP_POINT = beat("steep", VECTOR_START + FADE_SECONDS + 1.0 + STEEP_OFFSET, earliest=VECTOR_START + FADE_SECONDS + STEEP_OFFSET)
REPLAY_START = STEEP_POINT - STEEP_OFFSET
CLOSING_START = beat("closing", REPLAY_START + REPLAY_SECONDS + 4.0, earliest=REPLAY_START + REPLAY_SECONDS)
END = ending(CLOSING_START + 8.0, earliest=CLOSING_START + FADE_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)


DIAGRAM_OPACITY = fade_in(DIAGRAM_START)
# Both axes' names pulse together, swelling by up to PULSE_GROWTH of their
# size, as timespace_diagram_1's do.
AXES_PULSE = pulse(AXES_PULSE_START)
PULSE_GROWTH = timespace.PULSE_GROWTH
# The objects' time: run once, sped up, tracing the paths; then held at the
# end; then, for the vectors, run again from t = 0, at a steady rate, so the
# objects' motion on screen matches their vectors.
TRACE_TIME = Keyframes(0.0).hold(TRACE_START).to(MOTION_A.duration, TRACE_SECONDS)
REPLAY_TIME = Keyframes(0.0).hold(REPLAY_START).to(STOP_TIME, REPLAY_SECONDS)
OBJECT_OPACITY = fade_in(TRACE_START)
VECTOR_OPACITY = fade_in(VECTOR_START)


def path(index: int, until: float) -> ParametricCurve | None:
    """Return path ``index`` from x = 0 up to ``until``, or None before it starts."""
    if until <= 0.0:
        return None
    shape = PATH_SHAPES[index]
    return ParametricCurve(
        callback=lambda x: (x, shape(x)), p_min=0.0, p_max=until, steps=180, color=COLORS[index], thickness=WORLDLINE_THICKNESS,
    )


def axis_names() -> tuple[Label, Label]:
    """Return the axes' names, both in meters: x's below the horizontal axis's end, y's left of the vertical axis's top."""
    return (
        Label(9.15, -0.12, "x [m]", color=UNIT_COLOR),
        Label(-0.95, 9.85, "y [m]", color=UNIT_COLOR),
    )


def build_scene() -> tuple:
    """Build the scene; return the rest frame, the axes' names, and each object's dot."""
    coordinates = Observer(tag="coordinates", show_grid_coordinates=True)
    names = list(axis_names())
    dots = [event_marker(f"object_{index}", 0.0, 0.0, color=color) for index, color in enumerate(COLORS)]
    rest_frame = rest_frame_observer(
        show_grid_coordinates=False,
        show_axis_names=False,
        show_line_segments=True,
        show_parametric_curves=True,
        sub_observers=[coordinates, *dots],
    )
    return rest_frame, names, dots


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    rest_frame, names, dots = scene
    rest_frame.opacity = DIAGRAM_OPACITY.at(seconds)
    traced = TRACE_TIME.at(seconds)
    vector_opacity = VECTOR_OPACITY.at(seconds)
    # Once the vectors come, the objects run again from the start.
    t = REPLAY_TIME.at(seconds) if vector_opacity > 0.0 else traced
    object_opacity = OBJECT_OPACITY.at(seconds)
    done = traced >= MOTION_A.duration

    # The axes' names, swelling as they pulse, from their top-left corners,
    # which keeps them clear of the axes.
    for name in names:
        name.text_size = round(LABEL_TEXT_SIZE * (1.0 + PULSE_GROWTH * AXES_PULSE.at(seconds)))
    labels = list(names)
    pictures = []
    segments = []
    curves = []
    for index, (motion, color, name, vector_name, dot) in enumerate(zip(MOTIONS, COLORS, NAMES, VECTOR_NAMES, dots)):
        # The path, traced up to where the object has been.
        curve = path(index, END_X if done else motion.x_at(traced))
        if curve is not None and traced > 0.0:
            curves.append(curve)
        x, y = motion.position(t)
        dot.set_pos(x, y)
        dot.opacity = object_opacity
        # The path's name: beside the tracing dot as the path is revealed,
        # then left at the path's end, where the dot stops.
        name_x, name_y = motion.position(traced)
        labels.append(Label(name_x + 0.15, name_y + 0.15, name, color=color, opacity=object_opacity))
        # The velocity vector: [dx/dt, dy/dt], drawn from the object, as
        # long as the distance covered in one second at that speed.
        vx, vy = motion.velocity(t)
        segments.append(
            LineSegment(
                x, y, x + vx, y + vy, color=VECTOR_COLOR, thickness=VECTOR_THICKNESS,
                arrow_size=ARROW_SIZE, level=Level.VECTORS, opacity=vector_opacity,
            )
        )
        # Its name, beside its tip, on the side away from the path.
        length = math.hypot(vx, vy)
        pictures.append(
            formula(
                vector_name, x + vx - 0.3 * vy / length - 0.1, y + vy + 0.3 * vx / length + 0.15,
                opacity=vector_opacity, scale=VECTOR_NAME_SCALE,
            )
        )
    rest_frame.parametric_curves = curves
    rest_frame.line_segments = segments
    rest_frame.labels = labels
    rest_frame.pictures = pictures
    return rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        title="Euclidean Velocity",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
