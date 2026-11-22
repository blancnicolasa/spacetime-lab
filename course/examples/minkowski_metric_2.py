"""Display the Minkowski metric at the vertices of a PQRS path.

The metric construction moves through the events P, Q, R, and S, named as on
slide 2.05's path, so they cannot be mistaken for observers A and B. Red
hyperbolas represent spacelike separations,

    dS^2 = dx^2 - dt^2,

and blue hyperbolas represent timelike separations,

    dT^2 = dt^2 - dx^2.

The light cone separates the two regions. The labels on the event path are
computed from the Minkowski metric, using units where the speed of light is
one. A spacelike side is labelled by ``dS`` and a timelike side by ``dT``,
and, following the series' colors, drawn red and blue respectively.

The events are placed so that every side has a whole-number length: with
the metric centered on a side's first event, the side's far event lands
exactly on one of the hyperbolas, and a small tick marks each hyperbola the
side crosses on the way, so its length can be counted.

Event Q has coordinates ``(2.25, 3.75)`` in the frame centered at P. Although
its coordinate time is 3.75, the proper temporal distance from P to Q is

    dT = sqrt(3.75^2 - 2.25^2) = 3:

PQ crosses the first two blue hyperbolas and ends on the third. With the
metric moved to Q, R lies on the second red hyperbola, so ``dS = 2``. From R,
S also lies on the second red hyperbola, ``dS = 2``, even though RS is by far
the longest side on screen: it runs close to the light cone, where the
Minkowski distance shrinks toward zero. Finally, from S, P lies on the
fourth red hyperbola, ``dS = 4``.

The metric is homogeneous: translations are isometries of flat Minkowski
spacetime. Therefore, the same metric construction can be centered at any
event. Sliding it across the diagram does not change its shape or the
distances it assigns; it only changes which event is placed at the origin.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from pathlib import Path

from spacetime_lab import (
    frame_count,
    FADE_SECONDS,
    FLASH_COUNT,
    FLASH_SECONDS,
    PULSE_SECONDS,
    AnimationRenderer,
    Keyframes,
    Observer,
    event_marker,
    fade_in,
    fade_out,
    label_character_width,
    label_width,
    minkowski_metric_observer,
    flash,
    label_position,
    pulse,
    rest_frame_observer,
    smoothstep,
)
from spacetime_lab.geometry import (
    BLUE,
    DARK_GREY,
    LABEL_TEXT_SIZE,
    LIGHT_GREY,
    MID_GREY,
    RED,
    Label,
    LineSegment,
    with_opacity,
)
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30

# The view spans -VIEW_EXTENT..VIEW_EXTENT on both axes.
VIEW_EXTENT = 5.0
VIEW_RANGE = (-VIEW_EXTENT, VIEW_EXTENT)
# The view, for this animation and for any slide showing it.
X_RANGE = VIEW_RANGE
T_RANGE = VIEW_RANGE

# Placed so that every side of the path has a whole-number Minkowski length
# (3, 2, 2 and 4): each side ends exactly on a hyperbola of the metric
# centered on its first event.
EVENTS = {"P": (0.0, 0.0), "Q": (2.25, 3.75), "R": (0.25, 3.75), "S": (-4.0, 0.0)}
# Where an event's label sits relative to it, where the default (just right
# of the event) would put it on a side of the path: R's left of the time
# axis, S's above the x axis.
EVENT_LABEL_OFFSETS = {"R": {"label_x": -0.45, "label_t": 0.6}, "S": {"label_x": -0.5, "label_t": 0.45}}
# The metric visits the events in this order, measuring one side of the path
# before each move.
TOUR = ["P", "Q", "R", "S", "P"]
# The width of one label character in coordinate units, for this view.
LABEL_CHARACTER_WIDTH = label_character_width(VIEW_RANGE)

# How far past the view's border the metric's hyperbolas run when it is at
# the origin, so they still cross the border wherever on the path it is.
METRIC_REACH = VIEW_EXTENT

# The timeline, in seconds. The points (with the path through them) fade in,
# then the metric at P. Then, for each side of the path in turn: the metric
# moves on to the side's first event, from the side before, but for the
# first side, starting where the metric already is; the side flashes and
# stays highlighted; and its distance fades in, once the metric is there.
# The metric stays there while the narration explains the side.
# The points and path are shown on their own for a moment first.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends, each segment too, so the
# narration can take its time over each; and the animation ends a moment
# after the voice.
POINTS_HOLD_SECONDS = 2.0
METRIC_START = beat("metric", FADE_SECONDS + POINTS_HOLD_SECONDS, earliest=FADE_SECONDS)
MOVE_SECONDS = 2.0
WAIT_SECONDS = 2.0
FLASH_DURATION = FLASH_COUNT * FLASH_SECONDS


def distance_start(index: int, start: float) -> float:
    """Return when the distance of side ``index``, started at ``start``, fades in: once the side has flashed and the metric has reached its first event."""
    arrival = start + (MOVE_SECONDS if index > 0 else 0.0)
    return max(start + FLASH_DURATION, arrival + FADE_SECONDS)


# Each segment starts on its cue, once the distance of the one before has
# appeared; so does the ending.
SIDE_STARTS = [beat("first_segment", METRIC_START + FADE_SECONDS + 0.5, earliest=METRIC_START + FADE_SECONDS)]
for segment_name in ("second_segment", "third_segment", "last_segment"):
    shown = distance_start(len(SIDE_STARTS) - 1, SIDE_STARTS[-1]) + FADE_SECONDS
    SIDE_STARTS.append(beat(segment_name, shown + WAIT_SECONDS, earliest=shown))
FIRST_SIDE_START = SIDE_STARTS[0]
# At the last side's first event, S, the metric fades out, leaving the
# measured path on its own.
LAST_SHOWN = distance_start(len(SIDE_STARTS) - 1, SIDE_STARTS[-1]) + FADE_SECONDS
ENDING_START = beat("ending", LAST_SHOWN + WAIT_SECONDS, earliest=LAST_SHOWN)
PATH_HOLD_SECONDS = 2.0
# Then, as the narration reduces the grid to labels, the grid and its
# values fade out, and the events take their coordinates, time first, as
# the chapter's later slides tag them; once in, the coordinates pulse.
LABELS_START = beat("labels", ENDING_START + FADE_SECONDS + 2.0, earliest=ENDING_START)
GRID_FADE_SECONDS = 1.5
COORDINATES_PULSE_START = LABELS_START + GRID_FADE_SECONDS
END = ending(COORDINATES_PULSE_START + PULSE_SECONDS + PATH_HOLD_SECONDS, earliest=COORDINATES_PULSE_START + PULSE_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)


POINTS_OPACITY = fade_in(0.0)
GRID_OPACITY = fade_out(LABELS_START, GRID_FADE_SECONDS)
COORDINATES_OPACITY = fade_in(LABELS_START, GRID_FADE_SECONDS)
COORDINATES_PULSE = pulse(COORDINATES_PULSE_START)
# How much the coordinates grow at the height of their pulse.
LABEL_PULSE_GROWTH = 0.2
METRIC_OPACITY = fade_in(METRIC_START).hold(ENDING_START - METRIC_START - FADE_SECONDS).to(0.0, FADE_SECONDS, ease=smoothstep)


def side_start(index: int) -> float:
    """Return when the metric starts measuring side ``index`` of the tour."""
    return SIDE_STARTS[index]


def metric_path() -> Keyframes:
    """Return the metric's (x, t) over time: at each side's first event while the side is measured, moving on to the next one on its cue."""
    path = Keyframes(EVENTS[TOUR[0]])
    for index in range(1, len(SIDE_STARTS)):
        path.hold(side_start(index) - path.duration)
        path.to(EVENTS[TOUR[index]], MOVE_SECONDS, ease=smoothstep)
    return path.hold(WAIT_SECONDS)


def metric_observer() -> Observer:
    """Build the local Minkowski metric: the library's, with its light cone, its hyperbolas in the series' lighter metric colors and the cross at its center, running past the view's border wherever it is."""
    return minkowski_metric_observer("observer_metric", range(1, 5), VIEW_EXTENT + METRIC_REACH, steps=240)


def minkowski_distance(x0: float, t0: float, x1: float, t1: float) -> tuple[str, float]:
    """Return the type and proper distance of an event separation."""
    dx = x1 - x0
    dt = t1 - t0
    interval = dx * dx - dt * dt
    tolerance = 1e-12
    if interval > tolerance:
        return "dS", math.sqrt(interval)
    if interval < -tolerance:
        return "dT", math.sqrt(-interval)
    return "dL", 0.0


@dataclass
class Side:
    """One side of the ABCD path: its thin grey line, its highlight, its unit ticks and its distance label."""

    path_line: LineSegment
    highlight: LineSegment
    ticks: list[Observer]
    distance_label: Label


# How far a distance label sits outside the path, in coordinate units.
LABEL_OFFSET = 0.45


def distance_label_position(x0: float, t0: float, x1: float, t1: float, text: str) -> tuple[float, float]:
    """Return where to anchor a side's distance label: just outside the path, beside the side's midpoint."""
    center_x = sum(x for x, _ in EVENTS.values()) / len(EVENTS)
    center_t = sum(t for _, t in EVENTS.values()) / len(EVENTS)
    midpoint_x, midpoint_t = (x0 + x1) / 2, (t0 + t1) / 2
    return label_position(midpoint_x, midpoint_t, midpoint_x - center_x, midpoint_t - center_t, text, LABEL_OFFSET)


def build_sides() -> list[Side]:
    """Return the sides of the path, in tour order, with their Minkowski distances.

    Following the series' colors, a timelike side and its distance are
    blue, a spacelike one red. A side of whole-number length n crosses the
    hyperbolas 1..n-1 of the metric centered on its first event at 1/n,
    2/n, ... of the way along it: each crossing gets a tick, and the far
    event itself lies on hyperbola n.
    """
    sides = []
    for index, (first, second) in enumerate(zip(TOUR, TOUR[1:])):
        x0, t0 = EVENTS[first]
        x1, t1 = EVENTS[second]
        kind, distance = minkowski_distance(x0, t0, x1, t1)
        color = BLUE if kind == "dT" else RED
        length = round(distance)
        ticks = [
            event_marker(
                f"side_{index}_tick_{k}",
                x0 + (x1 - x0) * k / length,
                t0 + (t1 - t0) * k / length,
                color=color,
            )
            for k in range(1, length)
        ]
        # Named by its ends, as the narration names the side, with its
        # unit: time in yr, space in ly.
        text = f"|{first}{second}| = {distance:g} {'yr' if kind == 'dT' else 'ly'}"
        label_x, label_t = distance_label_position(x0, t0, x1, t1, text)
        sides.append(
            Side(
                # A thin construction line, under the highlight.
                path_line=LineSegment(x0, t0, x1, t1, color=DARK_GREY, thickness=2),
                highlight=LineSegment(x0, t0, x1, t1, color=color),
                ticks=ticks,
                distance_label=Label(x=label_x, t=label_t, text=text, color=color),
            )
        )
    return sides


def event_coordinates(x: float, t: float) -> str:
    """Return an event's coordinates written time first, as the series writes them: (t, x), zeros bare."""
    return "(" + ", ".join("0" if abs(value) < 1e-9 else f"{value:.2f}" for value in (t, x)) + ")"


def build_scene() -> tuple:
    """Build the scene; return the rest frame, the moving metric, the events, the tour's sides, the metric's path, and the sides' highlight and distance opacity tracks."""
    sides = build_sides()
    observer_metric = metric_observer()
    # The event dots, like the ticks, sit above the highlighted sides.
    points = [
        event_marker(f"fixed_event_{name.lower()}", x, t, name, **EVENT_LABEL_OFFSETS.get(name, {}))
        for name, (x, t) in EVENTS.items()
    ]
    # Each event's coordinates, (t, x), time first and bare, shown once the
    # grid is gone: right after its name, except where a line would cross
    # them -- R's left of its name, clear of the time axis, and S's below
    # the x axis, under its name, clear of the side RS.
    for point, (event, (x, t)) in zip(points, EVENTS.items()):
        name = point.labels[0]
        text = event_coordinates(x, t)
        if event == "R":
            position = (name.x - label_width(text + " ", LABEL_CHARACTER_WIDTH), name.t)
        elif event == "S":
            position = (name.x, -0.15)
        else:
            position = (name.x + label_width(name.text + " ", LABEL_CHARACTER_WIDTH), name.t)
        point.labels.append(Label(*position, text, opacity=0.0))
    rest_frame = rest_frame_observer(
        time_axis_name="t [yr]",
        spatial_axis_name="x [ly]",
        # Below the axis, clear of the path's sides SP, along it, and RS.
        x_coordinates_below_axis=True,
        # The grey path first, so every highlight is drawn over it.
        line_segments=[side.path_line for side in sides] + [side.highlight for side in sides],
        show_line_segments=True,
        labels=[side.distance_label for side in sides],
        sub_observers=[observer_metric, *(tick for side in sides for tick in side.ticks), *points],
    )
    path = metric_path()
    highlight_opacities = [flash(side_start(index)) for index in range(len(sides))]
    distance_opacities = [fade_in(distance_start(index, side_start(index))) for index in range(len(sides))]
    return rest_frame, observer_metric, points, sides, path, highlight_opacities, distance_opacities


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    rest_frame, observer_metric, points, sides, path, highlight_opacities, distance_opacities = scene
    points_opacity = POINTS_OPACITY.at(seconds)
    for point in points:
        point.opacity = points_opacity
    observer_metric.opacity = METRIC_OPACITY.at(seconds)
    grid_opacity = GRID_OPACITY.at(seconds)
    rest_frame.grid_color = with_opacity(LIGHT_GREY, grid_opacity)
    rest_frame.grid_coordinates_color = with_opacity(MID_GREY, grid_opacity)
    coordinates_size = LABEL_TEXT_SIZE * (1.0 + LABEL_PULSE_GROWTH * COORDINATES_PULSE.at(seconds))
    for point in points:
        point.labels[1].opacity = COORDINATES_OPACITY.at(seconds)
        point.labels[1].text_size = coordinates_size
    observer_metric.set_pos(*path.at(seconds))
    for side, highlight_opacity, distance_opacity in zip(sides, highlight_opacities, distance_opacities):
        side.path_line.opacity = points_opacity
        side.highlight.opacity = highlight_opacity.at(seconds)
        for tick in side.ticks:
            tick.opacity = side.highlight.opacity
        side.distance_label.opacity = distance_opacity.at(seconds)
    return rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        title="Minkowski Metric",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
