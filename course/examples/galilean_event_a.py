"""One event in observer A's grid: the left half of the Galilean transformation.

Observer A is at rest; observer B moves at v_B = 1 km/h, and the two meet at
the origin. An event E, one place at one time, is read off A's grid, along
guide lines to its axes: x_A = 3 km and t_A = 2 h, each written where its
guide meets its axis. The Galilean transformation

    t_B = t_A,    x_B = x_A - v_B t_A

turns these into B's coordinates, and ``galilean_event_b`` shows the same
event in B's grid, where the drawing already gives what the formula
computes.

This module also holds what both views share, so they stay one picture: the
view, in km and hours, centered on the origin like slide 2.01's; the
observers' colors, A gold and B purple; the event; the timeline, which the
slide's formula follows too; and the helpers drawing a view's worldlines,
names, velocity, event, guides and coordinates.

The animation follows the narration, one step at a time, with a pause after
each. A's grid fades in complete: A's gold worldline on the time axis, B's
purple one through the origin, its velocity v_B beside it, and E, with its
guides and coordinates. As the narration introduces them, A pulses at rest
in its grid, then B in its own, then E in both. As the slide's formula
takes E's values one at a time, x_A pulses, with its guide, then t_A, with its guide, then v_B.
Everything else is black and grey: the series' colors for time and space
come later.
"""

from __future__ import annotations

from pathlib import Path

from spacetime_lab import (
    FADE_SECONDS,
    PULSE_SECONDS,
    AnimationRenderer,
    Observer,
    event_marker,
    fade_in,
    frame_count,
    label_character_width,
    label_position,
    label_width,
    pulse,
    rest_frame_observer,
)
from spacetime_lab.geometry import BLACK, GOLD, LABEL_TEXT_SIZE, MARKER_SIZE, MID_GREY, PURPLE, WORLDLINE_THICKNESS, Label, LineSegment
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30
# The view, for both observers' animations and for any slide showing them:
# centered on the origin, in km and hours.
X_RANGE = (-5.0, 5.0)
T_RANGE = (-5.0, 5.0)

# The observers' identity colors, leaving blue and red to time and space;
# names, events and guides are black and grey.
A_COLOR = GOLD
B_COLOR = PURPLE
NAME_COLOR = BLACK
EVENT_COLOR = BLACK
GUIDE_COLOR = MID_GREY
# The guides from an event to the axes: thinner than worldlines. As a
# coordinate pulses, its guide thickens, and its name and a velocity grow,
# by up to these fractions of their size.
GUIDE_THICKNESS = 2
GUIDE_PULSE_THICKENING = 1.0
LABEL_PULSE_GROWTH = 0.2
# As the observer at rest pulses, its worldline thickens; as the event
# pulses, its dot swells; by up to these fractions, their names growing
# with them.
WORLDLINE_PULSE_THICKENING = 1.0
EVENT_PULSE_SWELLING = 0.8
# The coordinates' and velocities' sizes, in pixels: the coordinates a
# little larger than the diagram's other labels, as they are read off it.
COORDINATE_SIZE = 28
VELOCITY_SIZE = 24
# How far the coordinates are written from the axes, on the side away from
# the grid's numbers: x's below the x axis, t's left of the time axis.
COORDINATE_GAP = 0.1
# Where the x axis's name starts: far enough from the view's right edge for
# it to fit in the slide's small grids, whose labels keep their size.
SPACE_NAME_X = X_RANGE[1] - 0.95

# B's velocity relative to A, in km/h, and the event, in A's coordinates
# and, by the Galilean transformation, in B's.
SPEED = 1.0
EVENT_A = (3.0, 2.0)
EVENT_B = (EVENT_A[0] - SPEED * EVENT_A[1], EVENT_A[1])
# Where along each moving worldline its name and its velocity are written:
# the velocity below the worldline, clear of the time axis.
NAME_T = 4.2
VELOCITY_T = -3.5

# The timeline, in seconds, following the narration, shared by both views and
# the slide's formula; each step is followed by a pause for it. Both grids
# fade in complete, with the transformation; A pulses, at rest in its grid,
# then B in its own, then E in both; the narration's points: A's
# coordinates turned into B's, time the same for both, position shifted by
# B's travel. Then the formula takes E's values one at a time, each pulsing
# in A's grid: x_A, t_A, then v_B; the substituted formula holds, then the
# result replaces it, and B's coordinates pulse, matching it. After a hold,
# the general formula returns.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice. B's coordinates pulse as the result fades in, on no cue
# of their own.
DIAGRAMS_START = 0.5
A_REST_START = beat("a_rest", DIAGRAMS_START + FADE_SECONDS + 3.0, earliest=DIAGRAMS_START + FADE_SECONDS)
B_REST_START = beat("b_rest", A_REST_START + PULSE_SECONDS + 2.0, earliest=A_REST_START + PULSE_SECONDS)
EVENT_START = beat("same_event", B_REST_START + PULSE_SECONDS + 2.0, earliest=B_REST_START + PULSE_SECONDS)
COORDINATES_START = beat("coordinates", EVENT_START + PULSE_SECONDS + 3.0, earliest=EVENT_START + PULSE_SECONDS)
TIME_START = beat("time", COORDINATES_START + 5.0, earliest=COORDINATES_START)
SHIFT_START = beat("shift", TIME_START + 5.0, earliest=TIME_START)
X_START = beat("x_value", SHIFT_START + 5.0, earliest=SHIFT_START)
T_START = beat("t_value", X_START + PULSE_SECONDS + 1.0, earliest=X_START + PULSE_SECONDS)
V_START = beat("v_value", T_START + PULSE_SECONDS + 1.0, earliest=T_START + PULSE_SECONDS)
RESULT_START = beat("result", V_START + FADE_SECONDS + 3.0, earliest=V_START + PULSE_SECONDS)
MATCH_START = RESULT_START + FADE_SECONDS
GENERAL_START = beat("general", MATCH_START + PULSE_SECONDS + 5.0, earliest=MATCH_START + PULSE_SECONDS)
END = ending(GENERAL_START + FADE_SECONDS + 3.0, earliest=GENERAL_START + FADE_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)

DIAGRAMS_OPACITY = fade_in(DIAGRAMS_START)
A_REST_PULSE = pulse(A_REST_START)
B_REST_PULSE = pulse(B_REST_START)
EVENT_PULSE = pulse(EVENT_START)
X_PULSE = pulse(X_START)
T_PULSE = pulse(T_START)
V_PULSE = pulse(V_START)


def axis_names() -> list[Label]:
    """Return the axes' names, each on the side of its axis away from its coordinates: t's left of the time axis, at its top; x's below the space axis, at its right."""
    character_width = label_character_width(X_RANGE)
    time_name, space_name = "t [h]", "x [km]"
    return [
        Label(-0.15 - label_width(time_name, character_width), T_RANGE[1] - 0.15, time_name, color=NAME_COLOR),
        Label(SPACE_NAME_X, -0.15, space_name, color=NAME_COLOR),
    ]


def moving_worldline(speed: float, color) -> LineSegment:
    """Return the worldline through the origin at ``speed``, in km/h, across the view."""
    # Where it enters and leaves the view: through its bottom and top, or
    # through its sides.
    t_low, t_high = sorted((X_RANGE[0] / speed, X_RANGE[1] / speed))
    t_start, t_end = max(T_RANGE[0], t_low), min(T_RANGE[1], t_high)
    return LineSegment(speed * t_start, t_start, speed * t_end, t_end, color=color)


def beside(speed: float, t: float, text: str) -> tuple[float, float]:
    """Return where to write ``text`` beside the worldline at ``speed``, at time ``t``, on its right."""
    return label_position(
        speed * t, t, 1.0, -speed, text, 0.25, character_width=label_character_width(X_RANGE), x_range=X_RANGE, t_range=T_RANGE,
    )


def velocity(text: str, speed: float, color, emphasis: float) -> Label:
    """Return the velocity ``text``, with math, below the worldline at ``speed``, at VELOCITY_T, in ``color``, grown by ``emphasis`` (0..1): starting right of a worldline leaning right, ending left of one leaning left, so it stays clear of the time axis."""
    x = speed * VELOCITY_T + (0.25 if speed > 0 else -0.25)
    size = VELOCITY_SIZE * (1.0 + LABEL_PULSE_GROWTH * emphasis)
    return Label(x, VELOCITY_T - 0.1, text, text_size=size, color=color, align_right=speed < 0)


def guides(x: float, t: float, x_emphasis: float, t_emphasis: float) -> list[LineSegment]:
    """Return the guides from the event (x, t) to the axes, down or up to the x axis and across to the time axis, each thickened by its coordinate's emphasis (0..1)."""
    return [
        LineSegment(x, t, x, 0.0, color=GUIDE_COLOR, thickness=GUIDE_THICKNESS * (1.0 + GUIDE_PULSE_THICKENING * x_emphasis)),
        LineSegment(x, t, 0.0, t, color=GUIDE_COLOR, thickness=GUIDE_THICKNESS * (1.0 + GUIDE_PULSE_THICKENING * t_emphasis)),
    ]


def coordinates(observer: str, x: float, t: float, x_emphasis: float, t_emphasis: float) -> list[Label]:
    """Return the event (x, t)'s coordinates in ``observer``'s grid, "a" or "b", named where its guides meet the axes, each grown by its emphasis (0..1): x's just below the x axis, right of its guide; t's just left of the time axis, level with its guide."""
    name = observer.upper()
    return [
        Label(x + COORDINATE_GAP, 0.0, f"$x_{name}$", text_size=COORDINATE_SIZE * (1.0 + LABEL_PULSE_GROWTH * x_emphasis)),
        Label(-COORDINATE_GAP, t + 0.3, f"$t_{name}$", text_size=COORDINATE_SIZE * (1.0 + LABEL_PULSE_GROWTH * t_emphasis), align_right=True),
    ]


def build_view(observer: str, event: tuple[float, float]) -> tuple:
    """Build ``observer``'s view, "a" or "b", the event at ``event`` in its coordinates; return its rest frame."""
    grid_coordinates = Observer(tag=f"{observer}_grid_coordinates", show_grid_coordinates=True)
    marker = event_marker(f"{observer}_event", event[0], event[1], label="E", color=EVENT_COLOR, label_x=0.2, label_t=0.45)
    rest_frame = rest_frame_observer(show_grid_coordinates=False, show_axis_names=False, tag=f"{observer}_rest_frame", show_line_segments=True, sub_observers=[grid_coordinates, marker])
    return rest_frame, marker


def update_view(
    scene: tuple,
    seconds: float,
    *,
    observer: str,
    rest: tuple[str, list[int]],
    moving: tuple[str, list[int], float, str],
    event: tuple[float, float],
    x_emphasis: float,
    t_emphasis: float,
    velocity_emphasis: float,
    rest_emphasis: float,
    event_emphasis: float,
) -> Observer:
    """Set one observer's view, "a" or "b", to its state at ``seconds``; return its rest frame, to draw.

    ``rest`` is the observer at rest, (name, color), on the time axis;
    ``moving`` the other, (name, color, speed, velocity text), through the
    origin. The emphases (0..1) pulse the event's x and t coordinates,
    each with its guide, the moving observer's velocity, the observer at
    rest, and the event.
    """
    rest_frame, marker = scene
    rest_frame.opacity = DIAGRAMS_OPACITY.at(seconds)
    rest_name, rest_color = rest
    moving_name, moving_color, speed, velocity_text = moving
    # The worldlines, the event's guides, and the names: the resting
    # observer's right of the time axis, near its top; the moving one's
    # beside its worldline.
    rest_frame.line_segments = [
        LineSegment(0.0, T_RANGE[0], 0.0, T_RANGE[1], color=rest_color, thickness=WORLDLINE_THICKNESS * (1.0 + WORLDLINE_PULSE_THICKENING * rest_emphasis)),
        moving_worldline(speed, moving_color),
    ] + guides(*event, x_emphasis, t_emphasis)
    rest_frame.labels = axis_names() + [
        Label(0.15, NAME_T + 0.3, rest_name, text_size=LABEL_TEXT_SIZE * (1.0 + LABEL_PULSE_GROWTH * rest_emphasis), color=rest_color),
        Label(*beside(speed, NAME_T, moving_name), moving_name, color=moving_color),
        velocity(velocity_text, speed, moving_color, velocity_emphasis),
    ] + coordinates(observer, *event, x_emphasis, t_emphasis)
    marker.observer_position_mark_size = MARKER_SIZE * (1.0 + EVENT_PULSE_SWELLING * event_emphasis)
    (name,) = marker.labels
    name.text_size = LABEL_TEXT_SIZE * (1.0 + LABEL_PULSE_GROWTH * event_emphasis)
    return rest_frame


def build_scene() -> tuple:
    """Build A's view; return its rest frame."""
    return build_view("a", EVENT_A)


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set A's view, built by ``build_scene``, to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    return update_view(
        scene,
        seconds,
        observer="a",
        rest=("A", A_COLOR),
        moving=("B", B_COLOR, SPEED, "$v_B = 1$ km/h"),
        event=EVENT_A,
        x_emphasis=X_PULSE.at(seconds),
        t_emphasis=T_PULSE.at(seconds),
        velocity_emphasis=V_PULSE.at(seconds),
        rest_emphasis=A_REST_PULSE.at(seconds),
        event_emphasis=EVENT_PULSE.at(seconds),
    )


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        title="Galilean Transformation: A's Grid",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
