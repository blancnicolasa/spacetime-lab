"""Show that, in Schwarzschild spacetime, measuring from P or from Q gives different results, and introduce the reverse metric.

Two events at the same time, P far from the horizon, at r = 4, and Q closer
to it, at r = 2. Measured from P, with the metric at P, its red hyperbolas
centered there, the distance to Q is 2.31; measured from Q, with the metric
at Q, the distance to P is 2.83: two tangent spaces, two metrics. Split
into smaller steps, each measured with the metric where it starts, the two
come closer: 2.38 and 2.64 in two steps, 2.43 and 2.56 in four, 2.45 and
2.52 in eight, both tending to the true distance, 2.49.

Then the reverse metric of Q, the head of PQ: its center, then, as it is
built, its curves, the events from which Q lies one, two or three units
away, each measured with its own metric -- lopsided curves, not
hyperbolas, a little darker than the metric's, its center four outlined
triangles pointing in. The tail P slides up and down with its vector to
Q, 2.31 away by its own metric all along, tracing the tails that far from
Q, between the curves of two and three, and comes back. P lies on the
reverse metric at 2.31, the distance measured from P. The two devices
are never shown together: the reverse metric fades out, and the metric of
Q fades in, which gives 2.83, the distance measured from Q; then the metric
fades out, and the reverse metric back in, its curves pulsing.

Distances and times are in units of the Schwarzschild radius,
``r_s = 2GM/c^2 = 1``, as in the chapter's other animations, in the same
orientation: the horizon on the right, r growing leftward.
"""

from __future__ import annotations

import math
from pathlib import Path

from spacetime_lab import (
    FADE_SECONDS,
    PULSE_SECONDS,
    AnimationRenderer,
    DiagramOrientation,
    Keyframes,
    Observer,
    center_cross,
    label_character_width,
    label_width,
    pulse,
    rest_frame_observer,
    reverse_distance_offset,
    schwarzschild_g00,
    schwarzschild_reverse_metric_observer,
    smoothstep,
    spacelike_hyperbolas,
    timelike_hyperbolas,
)
from spacetime_lab.geometry import (
    ARROW_SIZE,
    BLACK,
    BLUE,
    LABEL_TEXT_SIZE,
    MARKER_SIZE,
    RED,
    VECTOR_THICKNESS,
    Label,
    LineSegment,
    tinted,
)
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30

HORIZON_X = 1.0
# The two events, at the same time: P far from the horizon, Q closer to it.
P = (4.0, 2.5)
Q = (2.0, 2.5)

# The view, square so the metric keeps its shape, with the horizon and the
# time axis on the right.
X_RANGE = (-0.6, 7.0)
T_RANGE = (-1.3, 6.3)
ORIENTATION = DiagramOrientation.SPACETIME_X_INC_LEFT
ARROW = ARROW_SIZE * (X_RANGE[1] - X_RANGE[0]) / 10.0
CHARACTER_WIDTH = label_character_width(X_RANGE)

# The metric's curves and the reverse metric's: one, two and three units;
# the metric's hyperbolas run over this parameter range, the reverse
# metric's within this extent of its event, both ends fading.
DISTANCES = (1, 2, 3)
HYPERBOLA_EXTENT = 1.3
CURVE_FADE = 0.2
REVERSE_EXTENT = 3.6
# The reverse metric's curves, a little darker than the metric's, so the
# two read apart where they are drawn together; and its mark, four
# outlined triangles pointing in, a little apart.
REVERSE_TINT = 0.2
REVERSE_CROSS_SIZE = 0.1
REVERSE_CROSS_GAP = 0.03
SEGMENT_COLOR = RED
HORIZON_COLOR = BLACK
TIME_AXIS_NAME = "$t$ [$r_s$]"
SPACE_AXIS_NAME = "$r$ [$r_s$]"
HORIZON_NAME = "event horizon"
# How far above the vector being measured its distance is written.
VECTOR_LABEL_GAP = 0.3
# How far the events' letters sit from them, in coordinate units.
LETTER_GAP = 0.3
# How much a pulsing vector or curve thickens at the height of its pulse.
PULSE_THICKENING = 1.0
# The step counts the segment is split into, each shown STEP_SECONDS; the
# steps' vectors, thinner than the segment's, with smaller arrowheads.
STEP_COUNTS = (2, 4, 8)
STEP_SECONDS = 2.5
STEP_THICKNESS = 2
STEP_ARROW = 0.6 * ARROW
# The events' coordinates, smaller than their letters, above them.
COORDINATES_SIZE = round(0.8 * LABEL_TEXT_SIZE)
COORDINATES_GAP = 0.5
# How much the events' marks grow at the height of their pulse.
MARK_GROWTH = 0.8


def proper_distance(start: tuple[float, float], end: tuple[float, float], steps: int = 1) -> float:
    """Return the proper distance from ``start`` to ``end``, along r at one time, in ``steps`` equal steps, each measured with the metric where it starts."""
    total = 0.0
    for index in range(steps):
        r = start[0] + (end[0] - start[0]) * index / steps
        total += abs(end[0] - start[0]) / steps / math.sqrt(schwarzschild_g00(r, HORIZON_X))
    return total


def exact_distance(start: tuple[float, float], end: tuple[float, float]) -> float:
    """Return the true proper distance between two events at one time: the integral of dr / sqrt(g_00), in closed form."""
    def primitive(r: float) -> float:
        return math.sqrt(r * (r - 1.0)) + math.log(math.sqrt(r) + math.sqrt(r - 1.0))

    return abs(primitive(start[0]) - primitive(end[0]))


EXACT = exact_distance(P, Q)

# The timeline, in seconds, following the narration of slide 4.03: the
# axes and the horizon, with P and Q and their coordinates, from the start,
# P and Q pulsing as the narration takes them; the metric of P, with the
# vector P -> Q and its distance; the metric sliding to Q, deforming, then
# Q -> P and its distance; the steps, P -> Q in two, four and eight, then
# turned Q -> P, their distance following, then the true distance; the
# metric back at Q,
# gone for the reverse question, then, named, the reverse metric of Q, its
# mark and its curves, then P -> Q as it is built; P
# sliding up and down, tracing the tails 2.31 from Q, its distance holding;
# P -> Q, pulsing, read on it; the reverse metric fading out and the
# metric of Q in, then back, the reverse metric's curves pulsing: one
# device at a time, each in its colors. Each distance is written above
# the vector it measures, only while the narration is on it.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice.
EVENTS_START = beat("events", 12.0, earliest=0.5)
FROM_P_START = beat("from_p", EVENTS_START + 5.0, earliest=EVENTS_START + FADE_SECONDS)
FROM_Q_START = beat("from_q", FROM_P_START + 7.0, earliest=FROM_P_START + FADE_SECONDS)
# The metric slides from P to Q, then measures from Q.
SLIDE_SECONDS = 2.5
AT_Q = FROM_Q_START + SLIDE_SECONDS
STEPS_START = beat("steps", FROM_Q_START + 12.0, earliest=AT_Q + FADE_SECONDS)
STEPS_END = STEPS_START + len(STEP_COUNTS) * STEP_SECONDS
PQ_START = beat("pq", STEPS_END + 2.0, earliest=STEPS_END)
QP_START = beat("qp", PQ_START + 4.0, earliest=PQ_START + FADE_SECONDS)
LIMIT_START = beat("limit", QP_START + 3.0, earliest=QP_START + FADE_SECONDS)
# The metric at Q, as the narration asks what it answers; gone as the
# narration asks the reverse question; then, named, the reverse metric.
QUESTION_START = beat("question", LIMIT_START + 6.0, earliest=LIMIT_START + FADE_SECONDS)
REVERSE_START = beat("reverse", QUESTION_START + 4.0, earliest=QUESTION_START + FADE_SECONDS)
DEVICE_START = beat("device", REVERSE_START + 6.0, earliest=REVERSE_START + 2 * FADE_SECONDS)
BUILD_START = beat("build", DEVICE_START + 3.0, earliest=DEVICE_START + FADE_SECONDS)
TRACE_START = beat("trace", BUILD_START + 12.0, earliest=BUILD_START + FADE_SECONDS)
# P slides up, down past Q's time, and back, over TRACE_SECONDS.
TRACE_SECONDS = 8.0
TRACE_END = TRACE_START + TRACE_SECONDS
ON_REVERSE_START = beat("on_reverse", TRACE_END + 2.0, earliest=TRACE_END + FADE_SECONDS)
BOTH_START = beat("both", ON_REVERSE_START + 6.0, earliest=ON_REVERSE_START + PULSE_SECONDS)
NOT_HYPERBOLA_START = beat("not_hyperbola", BOTH_START + 7.0, earliest=BOTH_START + FADE_SECONDS)
END = ending(NOT_HYPERBOLA_START + 2 * FADE_SECONDS + PULSE_SECONDS + 10.0, earliest=NOT_HYPERBOLA_START + 2 * FADE_SECONDS + PULSE_SECONDS)
FRAME_COUNT = round(END * FRAME_RATE)


def shown(*switches: tuple[float, float], start: float = 0.0) -> Keyframes:
    """Return a track from ``start``, easing to each (time, value) of ``switches``, in order, over FADE_SECONDS: an opacity, or a fade to grey."""
    track = Keyframes(start)
    for time, value in switches:
        track.hold(time - track.duration).to(value, FADE_SECONDS, ease=smoothstep)
    return track


EVENTS_OPACITY = shown((0.5, 1.0))
EVENTS_PULSE = pulse(EVENTS_START)
# The metric: at P, sliding to Q, then gone; back at Q as the narration
# asks what it answers, and again after the reverse metric, one device at
# a time.
METRIC_OPACITY = shown(
    (FROM_P_START, 1.0), (STEPS_START, 0.0), (QUESTION_START, 1.0), (REVERSE_START, 0.0),
    (BOTH_START + FADE_SECONDS, 1.0), (NOT_HYPERBOLA_START, 0.0),
)
METRIC_POSITION = Keyframes(P).hold(FROM_Q_START).to(Q, SLIDE_SECONDS, ease=smoothstep)
ARROW_PQ_OPACITY = shown((FROM_P_START, 1.0), (FROM_Q_START, 0.0), (BUILD_START, 1.0), (BOTH_START, 0.0))
# The metric of Q and the reverse metric of Q, one at a time: as the
# narration turns from one to the other, the first fades out, then the
# second in.
SWAP_IN = FADE_SECONDS
ARROW_QP_OPACITY = shown((AT_Q, 1.0), (STEPS_START, 0.0))
# The steps' vectors: P -> Q, then turned Q -> P as the narration turns to
# QP.
PQ_STEPS_OPACITY = shown((STEPS_START, 1.0), (QP_START, 0.0))
QP_STEPS_OPACITY = shown((QP_START, 1.0), (QUESTION_START, 0.0))
PQ_STEPS_PULSE = pulse(PQ_START)
QP_STEPS_PULSE = pulse(QP_START)
# The distances written above the vectors, one at a time: from P, while
# P -> Q is measured, stepped, and slid; from Q, while Q -> P is; and the
# true distance, in the limit.
PQ_LABEL_OPACITY = shown((FROM_P_START, 1.0), (FROM_Q_START, 0.0), (STEPS_START, 1.0), (QP_START, 0.0), (BUILD_START, 1.0), (BOTH_START, 0.0))
QP_LABEL_OPACITY = shown((AT_Q, 1.0), (STEPS_START, 0.0), (QP_START, 1.0), (LIMIT_START, 0.0))
EXACT_LABEL_OPACITY = shown((LIMIT_START, 1.0), (QUESTION_START, 0.0))
REVERSE_OPACITY = shown((DEVICE_START, 1.0), (BOTH_START, 0.0), (NOT_HYPERBOLA_START + SWAP_IN, 1.0))
# The reverse metric's curves, all of them, with its mark, as it is named.
REVERSE_CURVES_OPACITY = shown((DEVICE_START, 1.0))
# The curve P traces as it slides, faint, gone once P is back.
TRACED_OPACITY = shown((TRACE_START, 0.6), (TRACE_END, 0.0))
# How far in time P slides, either side of Q's time.
TRACE_REACH = 1.5
TAIL_TIME = (
    Keyframes(0.0)
    .hold(TRACE_START)
    .to(TRACE_REACH, TRACE_SECONDS / 4, ease=smoothstep)
    .to(-TRACE_REACH, TRACE_SECONDS / 2, ease=smoothstep)
    .to(0.0, TRACE_SECONDS / 4, ease=smoothstep)
)
METRIC_P_DOTS_OPACITY = shown((FROM_P_START, 1.0), (FROM_Q_START, 0.0))
METRIC_Q_DOTS_OPACITY = shown((AT_Q, 1.0), (STEPS_START, 0.0), (BOTH_START + SWAP_IN, 1.0), (NOT_HYPERBOLA_START, 0.0))
REVERSE_DOTS_OPACITY = shown((ON_REVERSE_START, 1.0), (BOTH_START, 0.0), (NOT_HYPERBOLA_START + SWAP_IN, 1.0))
ON_REVERSE_PULSE = pulse(ON_REVERSE_START)
# The reverse metric's curves pulse once back.
NOT_HYPERBOLA_PULSE = pulse(NOT_HYPERBOLA_START + SWAP_IN + FADE_SECONDS)


def leg_from(start: tuple[float, float], end: tuple[float, float]) -> float:
    """Return the proper length of the leg from ``start`` to ``end``, measured with the metric at ``start``."""
    g = schwarzschild_g00(start[0], HORIZON_X)
    dx, dt = end[0] - start[0], end[1] - start[1]
    return math.sqrt(abs(dx * dx / g - g * dt * dt))


# How far Q lies from P, measured from P: the reverse metric of Q's curve
# through P, which P traces.
TAIL_DISTANCE = leg_from(P, Q)


def tail_at(dt: float) -> tuple[float, float]:
    """Return the tail P, ``dt`` of coordinate time from Q, on the reverse metric's curve through it: Q lies TAIL_DISTANCE from it, by its own metric."""
    return reverse_distance_offset(dt, Q[0], 1.0, TAIL_DISTANCE, HORIZON_X), Q[1] + dt


def step_count(seconds: float) -> int:
    """Return how many steps the segment is split into at ``seconds``: one, then each of STEP_COUNTS in turn, then one again."""
    if STEPS_START <= seconds < QUESTION_START:
        index = min(int((seconds - STEPS_START) / STEP_SECONDS), len(STEP_COUNTS) - 1)
        return STEP_COUNTS[index]
    return 1


def metric_observer(tag: str, event: tuple[float, float]) -> Observer:
    """Return the metric at ``event``: its hyperbolas, one, two and three units away, and its cross, the cross the series' metrics carry."""
    style = {"p_min": -HYPERBOLA_EXTENT, "p_max": HYPERBOLA_EXTENT, "fade_start": CURVE_FADE, "fade_end": CURVE_FADE}
    metric = Observer(
        tag=tag,
        x=event[0],
        t=event[1],
        show_parametric_curves=True,
        parametric_curves=timelike_hyperbolas(DISTANCES, **style) + spacelike_hyperbolas(DISTANCES, **style),
        line_segments=center_cross(),
        show_line_segments=True,
    )
    metric.set_schwarzschild_transform(boost=0.0, x0=event[0], horizon_x=HORIZON_X)
    return metric


def dot(x: float, t: float, opacity: float) -> LineSegment:
    """Return a small dot at (x, t), where the segment crosses a curve, as a very short, thick segment."""
    return LineSegment(x - 0.01, t, x + 0.01, t, color=SEGMENT_COLOR, thickness=9, opacity=opacity)


def arrow(start: tuple[float, float], end: tuple[float, float], opacity: float, thickening: float = 0.0) -> LineSegment:
    """Return the vector from ``start`` to ``end``, red, a space distance, thickened by ``thickening`` (0..1)."""
    return LineSegment(*start, *end, color=SEGMENT_COLOR, thickness=VECTOR_THICKNESS * (1.0 + PULSE_THICKENING * thickening), arrow_size=ARROW, opacity=opacity)


def step_vectors(start: tuple[float, float], end: tuple[float, float], steps: int, opacity: float, thickening: float) -> list[LineSegment]:
    """Return the segment from ``start`` to ``end`` as ``steps`` vectors, each from where the last ends, thickened by ``thickening`` (0..1)."""
    points = [(start[0] + (end[0] - start[0]) * index / steps, start[1] + (end[1] - start[1]) * index / steps) for index in range(steps + 1)]
    thickness = STEP_THICKNESS * (1.0 + PULSE_THICKENING * thickening)
    return [LineSegment(*a, *b, color=SEGMENT_COLOR, thickness=thickness, arrow_size=STEP_ARROW, opacity=opacity) for a, b in zip(points, points[1:])]


def letter(event: tuple[float, float], text: str, opacity: float) -> Label:
    """Return an event's letter, right of it on screen, x growing leftward, a little below it."""
    return Label(event[0] - LETTER_GAP, event[1] - LETTER_GAP, text, color=BLACK, opacity=opacity)


def number(value: float) -> str:
    """Return ``value`` as the coordinates write it: two decimals at most, no trailing zeros."""
    return f"{round(value, 2):g}"


def coordinates(event: tuple[float, float], opacity: float) -> Label:
    """Return an event's coordinates, time first, small, centered above it: the grid is off."""
    text = f"t = {number(event[1])}, r = {number(event[0])}"
    width = label_width(text, CHARACTER_WIDTH) * COORDINATES_SIZE / LABEL_TEXT_SIZE
    return Label(event[0] + width / 2, event[1] + COORDINATES_GAP, text, color=BLACK, opacity=opacity, text_size=COORDINATES_SIZE)


def vector_label(start: tuple[float, float], end: tuple[float, float], distance: float, opacity: float) -> Label:
    """Return ``distance``, written centered just above the middle of the vector from ``start`` to ``end``, as the slide's formulas write it, Delta s."""
    shown = f"{distance:.2f}"
    text = f"$\\Delta s = {shown}$"
    middle = ((start[0] + end[0]) / 2, (start[1] + end[1]) / 2)
    # Centered on what is read, not on the LaTeX source.
    width = label_width(f"Ds = {shown}", CHARACTER_WIDTH)
    return Label(middle[0] + width / 2, middle[1] + VECTOR_LABEL_GAP, text, color=SEGMENT_COLOR, opacity=opacity, text_size=LABEL_TEXT_SIZE)


# Where the segment crosses each device's curves: the metric of P's toward
# Q, the metric of Q's toward P, and the reverse metric of Q's toward P.
METRIC_P_CROSSINGS = [P[0] - d * math.sqrt(schwarzschild_g00(P[0], HORIZON_X)) for d in DISTANCES if d < proper_distance(P, Q)]
METRIC_Q_CROSSINGS = [Q[0] + d * math.sqrt(schwarzschild_g00(Q[0], HORIZON_X)) for d in DISTANCES if d < proper_distance(Q, P)]
REVERSE_CROSSINGS = [reverse_distance_offset(0.0, Q[0], 1.0, d, HORIZON_X) for d in DISTANCES if d < TAIL_DISTANCE]
REVERSE_TIME_COLOR = tinted(BLUE, REVERSE_TINT)
REVERSE_SPACE_COLOR = tinted(RED, REVERSE_TINT)


def build_scene() -> tuple:
    """Build the scene; return the diagram's root, the events' marks, the metric, and the reverse metric of Q."""
    marks = [
        Observer(tag=f"mark_{name}", x=x, t=t, show_observer_position_mark=True, observer_position_mark_color=BLACK)
        for name, (x, t) in (("p", P), ("q", Q))
    ]
    metric = metric_observer("metric", P)
    reverse_q = schwarzschild_reverse_metric_observer(
        "reverse_q", *Q, DISTANCES, REVERSE_EXTENT, horizon_x=HORIZON_X, center_size=REVERSE_CROSS_SIZE, center_gap=REVERSE_CROSS_GAP,
        time_color=REVERSE_TIME_COLOR, space_color=REVERSE_SPACE_COLOR,
    )
    horizon = Observer(tag="horizon", x=HORIZON_X, show_time_axis=True, time_axis_color=HORIZON_COLOR)
    # No grid: the events carry their coordinates.
    root = rest_frame_observer(
        show_axis_names=False,
        show_grid=False,
        show_grid_coordinates=False,
        show_labels=True,
        show_line_segments=True,
        sub_observers=[horizon, metric, reverse_q, *marks],
    )
    return root, marks, metric, reverse_q


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root, to draw."""
    root, marks, metric, reverse_q = scene
    events_opacity = EVENTS_OPACITY.at(seconds)
    # P, where it is, or sliding along the reverse metric's curve through it.
    tail = tail_at(TAIL_TIME.at(seconds))
    marks[0].set_pos(*tail)
    for mark in marks:
        mark.opacity = events_opacity
        mark.observer_position_mark_size = MARKER_SIZE * (1.0 + MARK_GROWTH * EVENTS_PULSE.at(seconds))
    # The metric where it is, its shape that of the metric there.
    position = METRIC_POSITION.at(seconds)
    metric.set_pos(*position)
    metric.set_schwarzschild_transform(boost=0.0, x0=position[0], horizon_x=HORIZON_X)
    metric.opacity = METRIC_OPACITY.at(seconds)
    reverse_q.opacity = REVERSE_OPACITY.at(seconds)
    thickening = NOT_HYPERBOLA_PULSE.at(seconds)
    for curve in reverse_q.parametric_curves:
        curve.opacity = REVERSE_CURVES_OPACITY.at(seconds)
        curve.thickness = round(2 * (1.0 + PULSE_THICKENING * thickening))

    # The vectors, the crossings, and the steps.
    steps = step_count(seconds)
    segments = [
        arrow(tail, Q, ARROW_PQ_OPACITY.at(seconds), ON_REVERSE_PULSE.at(seconds)),
        arrow(Q, P, ARROW_QP_OPACITY.at(seconds)),
    ]
    if steps > 1:
        segments += step_vectors(P, Q, steps, PQ_STEPS_OPACITY.at(seconds), PQ_STEPS_PULSE.at(seconds))
        segments += step_vectors(Q, P, steps, QP_STEPS_OPACITY.at(seconds), QP_STEPS_PULSE.at(seconds))
    segments += [dot(r, P[1], METRIC_P_DOTS_OPACITY.at(seconds)) for r in METRIC_P_CROSSINGS]
    segments += [dot(r, P[1], METRIC_Q_DOTS_OPACITY.at(seconds)) for r in METRIC_Q_CROSSINGS]
    segments += [dot(r, P[1], REVERSE_DOTS_OPACITY.at(seconds)) for r in REVERSE_CROSSINGS]
    # The curve P has traced so far, either side of Q's time.
    reached = [TAIL_TIME.at(TRACE_START + TRACE_SECONDS * index / 80) for index in range(81) if TRACE_START + TRACE_SECONDS * index / 80 <= seconds]
    if len(reached) > 1:
        samples = [-TRACE_REACH + 2 * TRACE_REACH * index / 60 for index in range(61)]
        traced = [tail_at(dt) for dt in samples if min(reached) - 1e-9 <= dt <= max(reached) + 1e-9]
        traced_opacity = TRACED_OPACITY.at(seconds)
        segments += [LineSegment(*a, *b, color=REVERSE_SPACE_COLOR, thickness=2, opacity=traced_opacity) for a, b in zip(traced, traced[1:])]
    root.line_segments = segments

    # The distances: from P, measured live as P slides, holding at 2.31, in
    # steps while the steps run P -> Q; from Q, in steps once they turn;
    # and the true distance.
    from_p = proper_distance(P, Q, steps) if steps > 1 else leg_from(tail, Q)
    q_steps = steps if seconds >= QP_START else 1
    root.labels = [
        # The time axis's name left of it on screen, the view's margin right
        # of it being too narrow.
        Label(0.08 + label_width("t [rs]", CHARACTER_WIDTH), T_RANGE[1] - 0.25, TIME_AXIS_NAME),
        Label(X_RANGE[1] - 0.1, 0.3, SPACE_AXIS_NAME),
        # The horizon's name low on its line, clear of the events and curves.
        Label(HORIZON_X + 0.08 + label_width(HORIZON_NAME, CHARACTER_WIDTH), -0.6, HORIZON_NAME, color=HORIZON_COLOR),
        letter(tail, "P", events_opacity),
        letter(Q, "Q", events_opacity),
        coordinates(tail, events_opacity),
        coordinates(Q, events_opacity),
        vector_label(tail, Q, from_p, PQ_LABEL_OPACITY.at(seconds)),
        vector_label(Q, P, proper_distance(Q, P, q_steps), QP_LABEL_OPACITY.at(seconds)),
        vector_label(P, Q, EXACT, EXACT_LABEL_OPACITY.at(seconds)),
    ]
    return root


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        orientation=ORIENTATION,
        title="Schwarzschild Reverse Metric",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
