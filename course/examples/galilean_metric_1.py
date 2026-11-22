"""The Galilean metric: read off the transformation, then carried to any event to measure distances.

The Galilean transformation, time first, from A's coordinates to those of
an observer B through the origin O at any speed v_B,

    [t_B; x_B] = [[1, 0], [-v_B, 1]] [t_A; x_A],

says which events in A's grid are one unit from O for B. First in time:
B's vector tau, [d_tau; 0], gives t_A = d_tau and x_A = v_B d_tau, for any
speed. So the events one hour from O fill the whole line t = 1, two hours
the line t = 2, and so on, on both sides of O: time is measured between any
events, d_tau = |Delta t| if Delta t != 0. Then in space: B's vector sigma,
[0; d_sigma], gives t_A = 0 and x_A = d_sigma, whatever B's speed. So the
events one kilometer from O are only two, on t = 0, two kilometers two
more, and so on: space is measured only between simultaneous events,
d_sigma = |Delta x| if Delta t = 0. That is the metric.

The diagram shows A's grid only: the transformation, on the slide, does
the reasoning, and the diagram draws its results.

Drawn whole, the metric is a layer of blue lines, one per hour, and red
dots, one per kilometer on t = 0, both running to the view's border.
Spacetime is flat, so the layer can be centered on any event, and measures
the distances from it: carried around the path P, Q, R, S, it measures each
segment from the segment's first event -- PQ 3 hours, QR 3 kilometers, RS 1 hour,
SP 2 hours. A segment joining events at different times measures time,
however far apart they are in space; only QR, at one time, measures space.

The view and the axes' names are slide 2.02's, from
``galilean_event_a``, in km and hours; time is blue and space red.

The animation follows the narration, one step at a time, with a pause after
each. The diagram fades in. In time: the lines one, two, three and four
hours away, one after another, each named. In space: the events one to
four kilometers away, likewise. Then the whole metric layer, as the lines
and events drawn one by one fade; the path; and, segment by segment, the
layer gliding on to the segment's first event as the narration names it,
the segment's highlight, with a tick at each unit it crosses, and its
distance, once the layer is there. Then the layer fades, leaving the
measured path; then it returns, centered on P, the origin, as the narration turns to the
events equidistant from it.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import galilean_event_a as event

from spacetime_lab import (
    FADE_SECONDS,
    AnimationRenderer,
    Keyframes,
    Observer,
    event_marker,
    fade_in,
    frame_count,
    galilean_metric_observer,
    label_position,
    rest_frame_observer,
    smoothstep,
)
from spacetime_lab.geometry import BLUE, DARK_GREY, RED, Label, LineSegment
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30
# The view, for this animation and for any slide showing it: slide 2.02's,
# in km and hours.
X_RANGE = event.X_RANGE
T_RANGE = event.T_RANGE
VIEW_EXTENT = X_RANGE[1]

TIME_COLOR = BLUE
SPACE_COLOR = RED
# The labels' size, in pixels: the coordinates' size, as the narration reads
# them alike.
NAME_SIZE = event.COORDINATE_SIZE

# The distances drawn, line by line and dot by dot, before the whole metric,
# on both sides of O, each named with its distance.
DISTANCES = (1, 2, 3, 4)
DISTANCE_SECONDS = 1.5

# The path the metric measures, its events at whole-number coordinates, so
# every far event lies exactly on a line or a dot of the metric centered on
# the segment's first event; and where an event's name sits where the default,
# just right of it, would put it on a segment.
EVENTS = {"P": (0.0, 0.0), "Q": (2.0, 3.0), "R": (-1.0, 3.0), "S": (-2.0, 2.0)}
EVENT_LABEL_OFFSETS = {"R": {"label_x": -0.15, "label_t": 0.6}}
# The metric visits the events in this order, measuring one segment of the path
# before each move.
TOUR = ["P", "Q", "R", "S", "P"]

# How far a segment's distance sits outside the path, in coordinate units.
DISTANCE_OFFSET = 0.45

# The timeline, in seconds, following the narration; each step is followed by
# a pause for it. The diagram fades in, with the slide's transformation. In
# time: the heading, the equation, its solution, the formula it gives, and then
# the lines the formula draws, one by one. In space: likewise, with the events.
# Then, on the slide, the metric's short formula; then the whole metric
# layer; the path; then, segment by segment, the layer's move to its first
# event, from the segment before, as it highlights, and its distance, once
# the layer is there; the layer fades; and, centered on P, the origin, it
# returns.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; each segment of the path too, so
# the narration can take its time over each; and the animation ends a
# moment after the voice.


def item_starts(start: float, name: str) -> list[float]:
    """Return when each line, or pair of events, of a series starting at ``start`` appears: the first at ``start``, the others one every DISTANCE_SECONDS, or, narrated, each on its own cue, ``name``_2, ``name``_3 and so on, once the one before has faded in."""
    starts = [start]
    for number in range(2, len(DISTANCES) + 1):
        starts.append(beat(f"{name}_{number}", starts[-1] + DISTANCE_SECONDS, earliest=starts[-1] + FADE_SECONDS))
    return starts


DIAGRAM_START = 0.5
TIME_HEADING_START = beat("time_heading", DIAGRAM_START + FADE_SECONDS + 5.0, earliest=DIAGRAM_START + FADE_SECONDS)
TIME_EQUATION_START = beat("time_equation", TIME_HEADING_START + FADE_SECONDS + 3.0, earliest=TIME_HEADING_START + FADE_SECONDS)
TIME_SOLUTION_START = beat("time_solution", TIME_EQUATION_START + FADE_SECONDS + 5.0, earliest=TIME_EQUATION_START + FADE_SECONDS)
TIME_RULE_START = beat("time_rule", TIME_SOLUTION_START + FADE_SECONDS + 5.0, earliest=TIME_SOLUTION_START + FADE_SECONDS)
TIME_LINES_START = beat("time_lines", TIME_RULE_START + FADE_SECONDS + 2.0, earliest=TIME_RULE_START + FADE_SECONDS)
TIME_LINE_STARTS = item_starts(TIME_LINES_START, "time_line")
TIME_LINES_END = TIME_LINE_STARTS[-1] + DISTANCE_SECONDS
SPACE_HEADING_START = beat("space_heading", TIME_LINES_END + 4.0, earliest=TIME_LINES_END)
SPACE_EQUATION_START = beat("space_equation", SPACE_HEADING_START + FADE_SECONDS + 3.0, earliest=SPACE_HEADING_START + FADE_SECONDS)
SPACE_SOLUTION_START = beat("space_solution", SPACE_EQUATION_START + FADE_SECONDS + 5.0, earliest=SPACE_EQUATION_START + FADE_SECONDS)
SPACE_RULE_START = beat("space_rule", SPACE_SOLUTION_START + FADE_SECONDS + 5.0, earliest=SPACE_SOLUTION_START + FADE_SECONDS)
SPACE_DOTS_START = beat("space_dots", SPACE_RULE_START + FADE_SECONDS + 2.0, earliest=SPACE_RULE_START + FADE_SECONDS)
SPACE_DOT_STARTS = item_starts(SPACE_DOTS_START, "space_dot")
SPACE_DOTS_END = SPACE_DOT_STARTS[-1] + DISTANCE_SECONDS
SUMMARY_START = beat("summary", SPACE_DOTS_END + 4.0, earliest=SPACE_DOTS_END)
METRIC_START = beat("metric", SUMMARY_START + FADE_SECONDS + 3.0, earliest=SUMMARY_START + FADE_SECONDS)
POINTS_START = beat("points", METRIC_START + FADE_SECONDS + 6.0, earliest=METRIC_START + FADE_SECONDS)
# Within a segment: on its cue, the layer moves to its first event, from
# the segment before, but for the first segment, starting where the layer
# already is; once there, its distance appears.
MOVE_SECONDS = 2.0
DISTANCE_DELAY = FADE_SECONDS + 0.5


def distance_start(index: int, start: float) -> float:
    """Return when the distance of segment ``index``, started at ``start``, fades in: DISTANCE_DELAY after the layer reaches its first event."""
    return start + (MOVE_SECONDS if index > 0 else 0.0) + DISTANCE_DELAY


# Each segment starts on its cue, once the distance of the segment before
# has appeared; so does the ending.
SEGMENT_STARTS = [beat("first_segment", POINTS_START + FADE_SECONDS + 3.0, earliest=POINTS_START + FADE_SECONDS)]
for segment_name in ("second_segment", "third_segment", "last_segment"):
    shown = distance_start(len(SEGMENT_STARTS) - 1, SEGMENT_STARTS[-1]) + FADE_SECONDS
    SEGMENT_STARTS.append(beat(segment_name, shown + 3.0, earliest=shown))
FIRST_SEGMENT_START = SEGMENT_STARTS[0]
LAST_SHOWN = distance_start(len(SEGMENT_STARTS) - 1, SEGMENT_STARTS[-1]) + FADE_SECONDS
ENDING_START = beat("ending", LAST_SHOWN + 3.0, earliest=LAST_SHOWN)
METRIC_AGAIN_START = beat("slides", ENDING_START + FADE_SECONDS + 2.0, earliest=ENDING_START + FADE_SECONDS)
END = ending(METRIC_AGAIN_START + FADE_SECONDS + 5.0, earliest=METRIC_AGAIN_START + FADE_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)

DIAGRAM_OPACITY = fade_in(DIAGRAM_START)
# The lines and events drawn one by one, until the whole metric, which
# draws those too, takes over.
CONSTRUCTION_OPACITY = Keyframes(1.0).hold(METRIC_START).to(0.0, FADE_SECONDS, ease=smoothstep)
METRIC_OPACITY = (
    Keyframes(0.0).hold(METRIC_START).to(1.0, FADE_SECONDS, ease=smoothstep).hold(ENDING_START - METRIC_START - FADE_SECONDS).to(0.0, FADE_SECONDS, ease=smoothstep)
    .hold(METRIC_AGAIN_START - ENDING_START - FADE_SECONDS).to(1.0, FADE_SECONDS, ease=smoothstep)
)
POINTS_OPACITY = fade_in(POINTS_START)


def distance_opacity(starts: list[float], index: int) -> Keyframes:
    """Return the opacity track of the ``index``-th line or event of a series appearing at ``starts``."""
    return fade_in(starts[index])


def name(x: float, t: float, text: str, opacity: float, color=event.EVENT_COLOR) -> Label:
    """Return the label ``text``, with math, at (x, t), at NAME_SIZE."""
    return Label(x, t, text, text_size=NAME_SIZE, color=color, opacity=opacity)


def metric_observer() -> Observer:
    """Build the metric layer: blue lines one hour apart, and red dots one kilometer apart on t = 0, running to the view's border wherever on the path it is; its center marked with a black cross."""
    return galilean_metric_observer("metric", VIEW_EXTENT, reach=2 * VIEW_EXTENT, center_color=event.EVENT_COLOR)


def galilean_distance(x0: float, t0: float, x1: float, t1: float) -> tuple[str, float]:
    """Return the kind and Galilean distance of an event separation: space only at equal times."""
    if t0 == t1:
        return "space", abs(x1 - x0)
    return "time", abs(t1 - t0)


@dataclass
class PathSegment:
    """One segment of the path: its thin grey line, its highlight, its unit ticks and its distance."""

    path_line: LineSegment
    highlight: LineSegment
    ticks: list[Observer]
    distance: Label


def segment_start(index: int) -> float:
    """Return when the metric starts measuring segment ``index`` of the tour."""
    return SEGMENT_STARTS[index]


def build_path_segments() -> list[PathSegment]:
    """Return the segments of the path, in tour order, with their Galilean distances.

    A segment of whole-number length n crosses the lines, or dots, 1..n-1 of
    the metric centered on its first event at 1/n, 2/n, ... of the way along
    it: each crossing gets a tick, and the far event itself lies on line, or
    dot, n.
    """
    center_x = sum(x for x, _ in EVENTS.values()) / len(EVENTS)
    center_t = sum(t for _, t in EVENTS.values()) / len(EVENTS)
    path_segments = []
    for index, (first, second) in enumerate(zip(TOUR, TOUR[1:])):
        (x0, t0), (x1, t1) = EVENTS[first], EVENTS[second]
        kind, distance = galilean_distance(x0, t0, x1, t1)
        color = TIME_COLOR if kind == "time" else SPACE_COLOR
        length = round(distance)
        ticks = [
            event_marker(f"segment_{index}_tick_{k}", x0 + (x1 - x0) * k / length, t0 + (t1 - t0) * k / length, color=color)
            for k in range(1, length)
        ]
        text = (r"$\mathrm{{d}}\tau = {}$ h" if kind == "time" else r"$\mathrm{{d}}\sigma = {}$ km").format(f"{distance:g}")
        middle_x, middle_t = (x0 + x1) / 2, (t0 + t1) / 2
        label_x, label_t = label_position(middle_x, middle_t, middle_x - center_x, middle_t - center_t, text, DISTANCE_OFFSET)
        path_segments.append(
            PathSegment(
                # A thin construction line, under the highlight.
                path_line=LineSegment(x0, t0, x1, t1, color=DARK_GREY, thickness=2),
                highlight=LineSegment(x0, t0, x1, t1, color=color),
                ticks=ticks,
                distance=name(label_x, label_t, text, 0.0, color),
            )
        )
    return path_segments


def metric_path() -> Keyframes:
    """Return the metric's (x, t) over time: at each segment's first event while the segment is measured, moving on to the next one on its cue; and back at P, unseen, once the layer has faded."""
    path = Keyframes(EVENTS[TOUR[0]])
    for index in range(1, len(SEGMENT_STARTS)):
        path.hold(segment_start(index) - path.duration)
        path.to(EVENTS[TOUR[index]], MOVE_SECONDS, ease=smoothstep)
    path.hold(ENDING_START + FADE_SECONDS - path.duration)
    path.to(EVENTS[TOUR[-1]], 0.0)
    return path


METRIC_PATH = metric_path()


def build_scene() -> tuple:
    """Build the scene; return the rest frame, the metric layer, the events drawn one by one in space, the path's events, and its segments."""
    grid_coordinates = Observer(tag="grid_coordinates", show_grid_coordinates=True)
    metric = metric_observer()
    space_dots = [event_marker(f"space_dot_{sign}{k}", sign * k, 0.0, color=SPACE_COLOR) for k in DISTANCES for sign in (1, -1)]
    path_segments = build_path_segments()
    points = [event_marker(f"event_{key.lower()}", x, t, key, **EVENT_LABEL_OFFSETS.get(key, {})) for key, (x, t) in EVENTS.items()]
    ticks = [tick for path_segment in path_segments for tick in path_segment.ticks]
    rest_frame = rest_frame_observer(show_grid_coordinates=False, show_axis_names=False, show_line_segments=True, sub_observers=[grid_coordinates, metric, *space_dots, *ticks, *points])
    return rest_frame, metric, space_dots, points, path_segments


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    rest_frame, metric, space_dots, points, path_segments = scene
    rest_frame.opacity = DIAGRAM_OPACITY.at(seconds)
    construction = CONSTRUCTION_OPACITY.at(seconds)

    segments = []
    labels = event.axis_names()

    # In time: the lines one to four hours away, one by one, on both sides of
    # O, each named with its distance: above the line in the future, below
    # it in the past.
    for index, k in enumerate(DISTANCES):
        opacity = distance_opacity(TIME_LINE_STARTS, index).at(seconds) * construction
        for time in (k, -k):
            segments.append(LineSegment(X_RANGE[0], time, X_RANGE[1], time, color=TIME_COLOR, thickness=2, opacity=opacity))
        labels.append(name(X_RANGE[0] + 0.2, k + 0.45, rf"$\mathrm{{d}}\tau = {k}$", opacity, TIME_COLOR))
        labels.append(name(X_RANGE[0] + 0.2, -k - 0.1, rf"$\mathrm{{d}}\tau = {k}$", opacity, TIME_COLOR))

    # In space: the events one to four kilometers away, one by one, on both
    # sides of O, each named with its distance below it, clear of the x
    # axis's name.
    for dot_index, dot in enumerate(space_dots):
        index = dot_index // 2
        dot.opacity = distance_opacity(SPACE_DOT_STARTS, index).at(seconds) * construction
    for index, k in enumerate(DISTANCES):
        opacity = distance_opacity(SPACE_DOT_STARTS, index).at(seconds) * construction
        for space in (k, -k):
            labels.append(name(space - 0.4, -0.45, rf"$\mathrm{{d}}\sigma = {k}$", opacity, SPACE_COLOR))

    # The whole metric layer, moving along the path; the path's events; and
    # each segment, highlighted with its ticks, then its distance.
    metric.opacity = METRIC_OPACITY.at(seconds)
    metric.set_pos(*METRIC_PATH.at(seconds))
    points_opacity = POINTS_OPACITY.at(seconds)
    for point in points:
        point.opacity = points_opacity
    for index, path_segment in enumerate(path_segments):
        path_segment.path_line.opacity = points_opacity
        path_segment.highlight.opacity = fade_in(segment_start(index)).at(seconds)
        for tick in path_segment.ticks:
            tick.opacity = path_segment.highlight.opacity
        path_segment.distance.opacity = fade_in(distance_start(index, segment_start(index))).at(seconds)
        segments += [path_segment.path_line, path_segment.highlight]
        labels.append(path_segment.distance)

    rest_frame.line_segments = segments
    rest_frame.labels = labels
    return rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        title="Galilean Metric",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
