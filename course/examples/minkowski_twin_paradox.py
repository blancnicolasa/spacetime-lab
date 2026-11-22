"""Illustrate the twin paradox, and why changing direction costs the traveller time.

The rest frame contains three inertial observers. Purple, A, is at rest, its
worldline the time axis. Orange leaves it at the origin, boosted by
``+BOOST``; green comes the other way, boosted by ``-BOOST``. With
``BOOST = 1.325`` (v = 0.87, a Lorentz factor of about 2), the three
worldlines form a triangle: the departure A, where orange leaves purple; B,
where orange meets green; and the reunion C, where green meets purple.
Measured by the metric, purple's side AC is 2.30, and orange's AB and green's
BC are 0.57 each: a traveller riding orange out and green back ages 1.14,
about half as much as purple between the same departure and reunion.
Between two events, the straight, inertial worldline has the most proper
time.

The slide's core is why. The traveller rides along A, B, C, carrying its
line of simultaneity: the events it calls "now". Where that line meets
purple's worldline is purple's "now" for the traveller.

- Going out, aboard orange, the traveller ages 0.57 while purple's "now"
  moves from 0 to 0.28: purple's clock runs slow, by the Lorentz factor.
- At B, the traveller turns, from orange to green. Its clock stands still,
  but its line of simultaneity swings, from orange's slope to green's, and
  purple's "now" leaps from 0.28 to 2.02: 1.74 years, in no time.
- Coming back, aboard green, the traveller ages another 0.57 while purple's
  "now" moves from 2.02 to 2.30: slow again.

So each leg is symmetric -- each finds the other's clock slow -- yet purple
ends older: 0.28 + 1.74 + 0.28 = 2.30. The years the traveller misses are
those its "now" skips at the turnaround. Purple's own line of simultaneity,
horizontal, drawn faintly along the traveller's path, never swings: purple
never turns.

The sides are measured with the metric, in place of the square grid: its
light cone, its hyperbolas and their distances.

The animation follows the narration, one step at a time. Purple, orange
and green and the corners A, B and C are shown from the start, and each
pulses as the narration names it. The triangle of worldline segments is
highlighted in blue -- following the series' colors, they are durations.
Then the metric appears, centered on A, to measure the sides: AC's and
AB's proper times appear on them, then the metric glides to B, and BC's
appears once it is there. The sides measured, the metric leaves. Then the
proper times stay, for the traveller's ride: out along AB, the swing
at B, back along BC, with purple's "now" running along its worldline.
Purple's "now" just before and just after the swing is marked, splitting
AC in three stretches, each bracketed with its length once the ride has
covered it: 0.28 going out, 1.74 skipped at the turnaround, 0.28 coming
back. They stay to the end. To close, the traveller's path pulses, and its two proper
times give way to their sum, 1.14, beside A's 2.30. The two clocks
compared pulse as the narration reads them, 1.14 then 2.30, and then the
three stretches of purple's worldline that add up to 2.30.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

from spacetime_lab import (
    frame_count,
    FADE_SECONDS,
    AnimationRenderer,
    Keyframes,
    Observer,
    event_marker,
    PULSE_SECONDS,
    fade_in,
    label_position,
    label_width,
    minkowski_metric_observer,
    pulse,
    rest_frame_observer,
    smoothstep,
)
from spacetime_lab.geometry import (
    BLACK,
    BLUE,
    GREEN,
    LABEL_TEXT_SIZE,
    MARKER_SIZE,
    ORANGE,
    PURPLE,
    WORLDLINE_THICKNESS,
    Label,
    LineSegment,
    tinted,
)
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30
BOOST = 1.325
# The view: time from -1.5 to 4.5, close around the triangle, which spans
# 2.3 in time, and space across the same 6 units, keeping the view square.
X_RANGE = (-3.0, 3.0)
T_RANGE = (-1.5, 4.5)
# The labels' offsets were set for an 11-unit view; a label keeps its size
# on screen, so in coordinate units they scale with the view.
VIEW_SCALE = (X_RANGE[1] - X_RANGE[0]) / 11.0
# The width of one label character in coordinate units: wider than
# label_character_width gives for this view, whose average suits labels of
# digits, as these labels' letters run wider and need the margin.
LABEL_CHARACTER_WIDTH = 0.15 * VIEW_SCALE

# The metric's hyperbolas, one unit of proper distance apart, running past
# the view's border; and the rest frame's axes, thinner than the worldlines.
METRIC_DISTANCES = range(1, 9)
METRIC_EXTENT = 9.0
AXIS_THICKNESS = 2

# The observers' identity colors, leaving blue for the proper times.
A_COLOR = PURPLE
B_COLOR = ORANGE
C_COLOR = GREEN
DURATION_COLOR = BLUE

# The triangle, in purple's frame: the traveller's speed, the proper time of
# each leg, and the events B (the turnaround) and C (the reunion).
SPEED = math.tanh(BOOST)
LEG = 1.0 / math.sinh(BOOST)
B_EVENT = (math.sinh(BOOST) * LEG, math.cosh(BOOST) * LEG)
C_EVENT = (0.0, 2.0 * math.cosh(BOOST) * LEG)

# The timeline, in seconds, following the narration. Every fade takes
# FADE_SECONDS, all eased, and each step is followed by a WAIT_SECONDS pause.
WAIT_SECONDS = 5.0
EMPTY_GRID_SECONDS = 2.0
# The traveller's ride: each leg takes LEG_SECONDS, at a steady pace of its
# own time; the swing at the turnaround, SWING_SECONDS.
LEG_SECONDS = 7.0
SWING_SECONDS = 4.0
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice.
A_START = beat("a", EMPTY_GRID_SECONDS, earliest=0.0)
B_START = beat("b", A_START + PULSE_SECONDS + WAIT_SECONDS, earliest=A_START + PULSE_SECONDS)
C_START = beat("c", B_START + PULSE_SECONDS + WAIT_SECONDS, earliest=B_START + PULSE_SECONDS)
REUNION_START = beat("reunion", C_START + PULSE_SECONDS + 1.0, earliest=C_START + PULSE_SECONDS)
TRIANGLE_START = beat("triangle", REUNION_START + PULSE_SECONDS + WAIT_SECONDS, earliest=REUNION_START + PULSE_SECONDS)
# The metric appears, centered on A, to measure the sides: AC's and AB's
# proper times appear on them as the narration reads them; then the metric
# glides to B, and BC's appears once it gets there.
METRIC_START = beat("metric", TRIANGLE_START + FADE_SECONDS + WAIT_SECONDS, earliest=TRIANGLE_START + FADE_SECONDS)
PROPER_TIMES_START = METRIC_START + FADE_SECONDS + 1.5
METRIC_B_START = beat("metric_b", PROPER_TIMES_START + FADE_SECONDS + 3.0, earliest=PROPER_TIMES_START + FADE_SECONDS)
MOVE_SECONDS = 2.0
BC_START = METRIC_B_START + MOVE_SECONDS
# The sides measured, the metric leaves as the narration compares them.
INEQUALITY_START = beat("inequality", BC_START + FADE_SECONDS + 2.0, earliest=BC_START)
# The ride: the traveller's line of
# simultaneity appears at A, and the traveller goes out along AB.
RIDE_START = beat("ride", INEQUALITY_START + FADE_SECONDS + WAIT_SECONDS, earliest=INEQUALITY_START + FADE_SECONDS)
OUT_START = RIDE_START + FADE_SECONDS + 1.0
OUT_END = OUT_START + LEG_SECONDS
# At B, the line swings from orange's slope to green's.
TURN_START = beat("turn", OUT_END + 1.0, earliest=OUT_END)
TURN_END = TURN_START + SWING_SECONDS
# Then back along BC.
BACK_START = beat("back", TURN_END + 2.0, earliest=TURN_END)
BACK_END = BACK_START + LEG_SECONDS
# Purple's line of simultaneity, which never swings.
PURPLE_START = beat("purple_now", BACK_END + 1.0, earliest=BACK_END)
# Back to the triangle: the traveller's path pulses, then its two proper
# times give way to their sum.
PATH_START = beat("path", PURPLE_START + FADE_SECONDS + WAIT_SECONDS, earliest=PURPLE_START + FADE_SECONDS)
SUM_START = PATH_START + PULSE_SECONDS + 0.5
# The clocks compared: the traveller's sum pulses as it appears, then the
# home twin's 2.30, then the three stretches of purple's worldline that
# add up to it.
HOME_START = beat("home", SUM_START + FADE_SECONDS + PULSE_SECONDS, earliest=SUM_START + FADE_SECONDS)
STRETCHES_START = beat("stretches", HOME_START + PULSE_SECONDS + 0.5, earliest=HOME_START + PULSE_SECONDS)
# The resolution.
LESSON_START = beat("lesson", STRETCHES_START + PULSE_SECONDS + 1.0, earliest=STRETCHES_START + PULSE_SECONDS)
END = ending(LESSON_START + FADE_SECONDS + WAIT_SECONDS, earliest=LESSON_START + FADE_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)

# The traveller's path is emphasized by drawing it bolder than the triangle.
TRAVELLER_THICKNESS = 5
# The ride's lines of simultaneity: the traveller's, light, in the color of
# the observer it rides, turning from orange to green as it swings; and
# purple's, horizontal, fainter. Both run across the view.
SIMULTANEITY_TINT = 0.4
PURPLE_NOW_TINT = 0.65
SIMULTANEITY_REACH = 12.0
# The brackets over the stretches of purple's time, just left of purple's
# worldline.
BRACKET_X = -0.3 * VIEW_SCALE
BRACKET_TICK = 0.12 * VIEW_SCALE


# The observers pulse as the narration names them; the corners as it names
# their events: A as orange crosses purple, B as green meets orange, C as
# green returns to purple. The corners are in build_scene's order: A, C, B.
A_PULSE = pulse(A_START)
B_PULSE = pulse(B_START)
C_PULSE = pulse(C_START)
CORNER_PULSES = [B_PULSE, pulse(REUNION_START), C_PULSE]
WORLDLINE_PULSE_GROWTH = 1.0
MARKER_PULSE_GROWTH = 1.0
LABEL_PULSE_GROWTH = 0.3
TRIANGLE_OPACITY = fade_in(TRIANGLE_START)
# The proper times, once measured, stay: the ride reads against them.
PROPER_TIMES_OPACITY = fade_in(PROPER_TIMES_START)
BC_OPACITY = fade_in(BC_START)
# The traveller's path appears, bolder, and pulses, thickening.
TRAVELLER_OPACITY = fade_in(PATH_START)
TRAVELLER_PULSE = pulse(PATH_START)
PATH_PULSE_GROWTH = 0.6
SUM_OPACITY = fade_in(SUM_START)
SUM_PULSE = pulse(SUM_START + FADE_SECONDS)
HOME_PULSE = pulse(HOME_START)
STRETCHES_PULSE = pulse(STRETCHES_START)
BRACKET_PULSE_GROWTH = 1.0
# The metric measures the sides, then leaves: the rest of the slide reads
# the proper times on them.
METRIC_AT_B = Keyframes(0.0).hold(METRIC_B_START).to(1.0, MOVE_SECONDS, ease=smoothstep)
METRIC_OPACITY = fade_in(METRIC_START).hold(INEQUALITY_START - METRIC_START - FADE_SECONDS).to(0.0, FADE_SECONDS, ease=smoothstep)


def shown_during_ride(start: float) -> Keyframes:
    """Return an opacity track: in from ``start``, out as the traveller's path is shown."""
    return fade_in(start).hold(PATH_START - start - FADE_SECONDS).to(0.0, FADE_SECONDS, ease=smoothstep)


RIDE_OPACITY = shown_during_ride(RIDE_START)
PURPLE_NOW_OPACITY = shown_during_ride(PURPLE_START)
# The swing, eased, from orange's slope (0) to green's (1).
SWING = Keyframes(0.0).hold(TURN_START).to(1.0, SWING_SECONDS, ease=smoothstep)


def traveller_state(seconds: float) -> tuple[tuple[float, float], float, float, float]:
    """Return the traveller at ``seconds``: its event, in purple's frame, its line of simultaneity's slope, its own time, and the swing (0 orange, 1 green)."""
    swing = SWING.at(seconds)
    if seconds < BACK_START:
        progress = min(1.0, max(0.0, (seconds - OUT_START) / LEG_SECONDS))
        tau = LEG * progress
        event = (math.sinh(BOOST) * tau, math.cosh(BOOST) * tau)
    else:
        progress = min(1.0, (seconds - BACK_START) / LEG_SECONDS)
        tau = LEG * (1.0 + progress)
        event = (B_EVENT[0] - math.sinh(BOOST) * LEG * progress, B_EVENT[1] + math.cosh(BOOST) * LEG * progress)
    slope = SPEED * (1.0 - 2.0 * swing)
    return event, slope, tau, swing


def purple_now(event: tuple[float, float], slope: float) -> float:
    """Return purple's time where the line of simultaneity through ``event``, of ``slope``, meets purple's worldline, x = 0."""
    x, t = event
    return t - slope * x


# Purple's "now" for the traveller just before and just after the swing.
NOW_BEFORE_TURN = purple_now(B_EVENT, SPEED)
NOW_AFTER_TURN = purple_now(B_EVENT, -SPEED)
# Those two events split purple's worldline, AC, in three: the stretch read
# going out, the one skipped at the turnaround, and the one read coming
# back. Each is bracketed, with its length, once the ride has covered it,
# and stays. Each length sits level with the stretch's top, but the
# skipped one's, lower, clear of the top one's, and above AC's own.
PURPLE_STRETCHES = [
    (0.0, NOW_BEFORE_TURN, NOW_BEFORE_TURN, fade_in(OUT_END)),
    (NOW_BEFORE_TURN, NOW_AFTER_TURN, (NOW_BEFORE_TURN + NOW_AFTER_TURN) / 2 + 0.5 * VIEW_SCALE, fade_in(TURN_END)),
    (NOW_AFTER_TURN, C_EVENT[1], C_EVENT[1], fade_in(BACK_END)),
]


# How far a proper-time label sits outside the triangle, in coordinate units.
LABEL_OFFSET = 0.35 * VIEW_SCALE


def shown_text(text: str) -> str:
    """Return ``text`` as it reads on screen, each math command as one letter, to size it."""
    return re.sub(r"\\[a-z]+", "x", text).replace("$", "")


def side_label(ends: tuple[tuple[float, float], tuple[float, float]], triangle_center: tuple[float, float], text: str, opacity: float) -> Label:
    """Return the label for one side of the triangle, just outside it, beside the side's midpoint."""
    (x0, t0), (x1, t1) = ends
    x, t = (x0 + x1) / 2, (t0 + t1) / 2
    normal_x, normal_t = -(t1 - t0), x1 - x0
    if normal_x * (x - triangle_center[0]) + normal_t * (t - triangle_center[1]) < 0:
        normal_x, normal_t = -normal_x, -normal_t
    label_x, label_t = label_position(x, t, normal_x, normal_t, shown_text(text), LABEL_OFFSET, LABEL_CHARACTER_WIDTH, x_range=X_RANGE, t_range=T_RANGE)
    return Label(label_x, label_t, text, color=DURATION_COLOR, opacity=opacity)


def corner_label(corner: tuple[float, float], triangle_center: tuple[float, float], text: str, opacity: float) -> Label:
    """Return a label just outside the triangle, beside one of its corners."""
    x, t = corner
    label_x, label_t = label_position(x, t, x - triangle_center[0], t - triangle_center[1], shown_text(text), LABEL_OFFSET, LABEL_CHARACTER_WIDTH, x_range=X_RANGE, t_range=T_RANGE)
    return Label(label_x, label_t, text, color=DURATION_COLOR, opacity=opacity)


def event_coordinates(event: tuple[float, float]) -> str:
    """Return the coordinates of ``event``, given as (x, t), written time first, as the series writes them: (t, x), zeros bare."""
    x, t = event
    return "(" + ", ".join("0" if abs(value) < 1e-9 else f"{value:.2f}" for value in (t, x)) + ")"


def build_scene() -> tuple:
    """Build the scene; return the rest frame, observers A, B and C, the triangle's sides, its corners, the traveller's path, the metric and the ride."""
    # The triangle's sides, each in its own observer's frame: A's from the
    # origin to the reunion, B's from the origin to the meeting with C, and
    # C's from that meeting to the reunion.
    a_side = LineSegment(0.0, 0.0, *C_EVENT, color=DURATION_COLOR)
    b_side = LineSegment(0.0, 0.0, 0.0, LEG, color=DURATION_COLOR)
    c_side = LineSegment(0.0, LEG, 0.0, 2.0 * LEG, color=DURATION_COLOR)
    # The traveller's path, B's side then C's, drawn bolder over them.
    b_path = LineSegment(b_side.x0, b_side.t0, b_side.x1, b_side.t1, color=DURATION_COLOR, thickness=TRAVELLER_THICKNESS)
    c_path = LineSegment(c_side.x0, c_side.t0, c_side.x1, c_side.t1, color=DURATION_COLOR, thickness=TRAVELLER_THICKNESS)

    observer_a = Observer(
        tag="observer_a",
        show_time_axis=True,
        time_axis_color=A_COLOR,
        show_line_segments=True,
    )
    observer_b = Observer(
        tag="observer_b",
        show_time_axis=True,
        time_axis_color=B_COLOR,
        line_segments=[b_side, b_path],
        show_line_segments=True,
    )
    observer_c = Observer(
        tag="observer_c",
        x=2.0 * B_EVENT[0],
        t=0.0,
        show_time_axis=True,
        time_axis_color=C_COLOR,
        line_segments=[c_side, c_path],
        show_line_segments=True,
    )
    observer_b.set_hyperbolic_transform(BOOST)
    observer_c.set_hyperbolic_transform(-BOOST)
    # The triangle's corners, black dots on top of its sides, named as the
    # narration names them: A the departure, B the meeting, C the reunion.
    # Each is tagged with its coordinates, (t, x), time first, so the
    # proper times can be checked against the metric. A's tag sits left of
    # the time axis and below the space axis, clear of both and of the
    # brackets above.
    departure_text = f"A {event_coordinates((0.0, 0.0))}"
    departure = event_marker(
        "departure", 0.0, 0.0, departure_text, color=BLACK,
        label_x=-0.15 * VIEW_SCALE - label_width(departure_text, LABEL_CHARACTER_WIDTH), label_t=-0.1 * VIEW_SCALE,
    )
    reunion = event_marker("reunion", *C_EVENT, f"C {event_coordinates(C_EVENT)}", color=BLACK, label_x=0.25 * VIEW_SCALE, label_t=0.45 * VIEW_SCALE)
    meeting = event_marker("meeting", *B_EVENT, f"B {event_coordinates(B_EVENT)}", color=BLACK, label_x=0.3 * VIEW_SCALE, label_t=0.35 * VIEW_SCALE)
    corners = [departure, reunion, meeting]
    # The ride, in purple's frame: the traveller's line of simultaneity and
    # purple's, the traveller's event, purple's "now" for it; the marks of
    # purple's "now" just before and just after the turnaround; and the
    # brackets over the three stretches they split purple's worldline in.
    traveller_line = LineSegment(0.0, 0.0, 0.0, 0.0, thickness=2, opacity=0.0)
    purple_line = LineSegment(0.0, 0.0, 0.0, 0.0, color=tinted(A_COLOR, PURPLE_NOW_TINT), thickness=2, opacity=0.0)
    traveller = event_marker("traveller", 0.0, 0.0, color=BLACK)
    now = event_marker("purple_now", 0.0, 0.0, color=DURATION_COLOR)
    turn_marks = [
        event_marker("now_before_turn", 0.0, NOW_BEFORE_TURN, color=DURATION_COLOR),
        event_marker("now_after_turn", 0.0, NOW_AFTER_TURN, color=DURATION_COLOR),
    ]
    brackets = [
        [
            LineSegment(BRACKET_X, start, BRACKET_X, end, color=DURATION_COLOR, thickness=2, opacity=0.0),
            LineSegment(BRACKET_X, start, BRACKET_X + BRACKET_TICK, start, color=DURATION_COLOR, thickness=2, opacity=0.0),
            LineSegment(BRACKET_X, end, BRACKET_X + BRACKET_TICK, end, color=DURATION_COLOR, thickness=2, opacity=0.0),
        ]
        for start, end, _, _ in PURPLE_STRETCHES
    ]
    observer_a.line_segments = [a_side, purple_line, traveller_line, *(segment for bracket in brackets for segment in bracket)]
    observer_a.sub_observers = [observer_b, observer_c, *corners, *turn_marks, traveller, now]
    # The metric, in place of the square grid: its light cone, its
    # hyperbolas and their distances, centered on A, then on B.
    metric = minkowski_metric_observer("metric", METRIC_DISTANCES, METRIC_EXTENT, show_values=True, show_center=False)
    rest_frame = rest_frame_observer(
        time_axis_name="t [yr]",
        spatial_axis_name="x [ly]",
        # The metric carries the distances, so neither the grid nor the
        # axes' values are shown; the axes, thinner than the worldlines, so
        # the purple worldline covers the time axis cleanly.
        show_grid=False,
        show_grid_coordinates=False,
        time_axis_thickness=AXIS_THICKNESS,
        spatial_axis_thickness=AXIS_THICKNESS,
        sub_observers=[metric, observer_a],
    )
    ride = (traveller_line, purple_line, traveller, now, turn_marks, brackets)
    return rest_frame, observer_a, observer_b, observer_c, [a_side, b_side, c_side], corners, [b_path, c_path], metric, ride


# The proper times written on the triangle, each named by its segment as
# the key point writes them, |AB| + |BC| < |AC|: each moving side's, the
# stay-at-home's, and the traveller's sum.
AB_TEXT = rf"$|AB| = {LEG:.2f}$ yr"
BC_TEXT = rf"$|BC| = {LEG:.2f}$ yr"
STATIONARY_TEXT = rf"$|AC| = {C_EVENT[1]:.2f}$ yr"
TRAVELLER_TEXT = rf"$|AB| + |BC| = {2.0 * LEG:.2f}$ yr"


def blend(color0: list[int], color1: list[int], amount: float) -> list[int]:
    """Return the color ``amount`` (0..1) of the way from ``color0`` to ``color1``."""
    return [round(a + (b - a) * amount) for a, b in zip(color0, color1)]


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    rest_frame, observer_a, observer_b, observer_c, sides, corners, traveller_path, metric, ride = scene
    traveller_line, purple_line, traveller, now, turn_marks, brackets = ride
    # The observers and the corners, shown from the start, pulse as the
    # narration names them: each worldline thickens, each corner's dot and
    # name swell.
    for observer, track in ((observer_a, A_PULSE), (observer_b, B_PULSE), (observer_c, C_PULSE)):
        observer.time_axis_thickness = WORLDLINE_THICKNESS * (1.0 + WORLDLINE_PULSE_GROWTH * track.at(seconds))
    for corner, track in zip(corners, CORNER_PULSES):
        emphasis = track.at(seconds)
        corner.observer_position_mark_size = MARKER_SIZE * (1.0 + MARKER_PULSE_GROWTH * emphasis)
        corner.labels[0].text_size = round(LABEL_TEXT_SIZE * (1.0 + LABEL_PULSE_GROWTH * emphasis))
    for side in sides:
        side.opacity = TRIANGLE_OPACITY.at(seconds)
    for segment in traveller_path:
        segment.opacity = TRAVELLER_OPACITY.at(seconds)
        segment.thickness = TRAVELLER_THICKNESS * (1.0 + PATH_PULSE_GROWTH * TRAVELLER_PULSE.at(seconds))
    at_b = METRIC_AT_B.at(seconds)
    metric.set_pos(at_b * B_EVENT[0], at_b * B_EVENT[1])
    metric.opacity = METRIC_OPACITY.at(seconds)

    # The ride: the traveller's line of simultaneity through its event,
    # turning from orange to green as it swings; purple's, horizontal,
    # through the same event; and purple's "now" for the traveller.
    event, slope, _, swing = traveller_state(seconds)
    x, t = event
    reach = SIMULTANEITY_REACH
    ride_opacity = RIDE_OPACITY.at(seconds)
    traveller_line.x0, traveller_line.t0 = x - reach, t - slope * reach
    traveller_line.x1, traveller_line.t1 = x + reach, t + slope * reach
    traveller_line.color = blend(tinted(B_COLOR, SIMULTANEITY_TINT), tinted(C_COLOR, SIMULTANEITY_TINT), swing)
    traveller_line.opacity = ride_opacity
    purple_line.x0, purple_line.t0, purple_line.x1, purple_line.t1 = x - reach, t, x + reach, t
    purple_line.opacity = PURPLE_NOW_OPACITY.at(seconds)
    now_t = purple_now(event, slope)
    traveller.set_pos(x, t)
    now.set_pos(0.0, now_t)
    traveller.opacity = now.opacity = ride_opacity
    # Purple's stretches, each bracketed with its length left of the
    # bracket once the ride has covered it; the marks between them appear
    # with the stretch they end. All three pulse together as the narration
    # adds them up: the brackets thicken, the lengths swell, kept right
    # against their brackets.
    observer_a.labels = []
    emphasis = STRETCHES_PULSE.at(seconds)
    growth = 1.0 + LABEL_PULSE_GROWTH * emphasis
    for (start, end, label_t, track), bracket in zip(PURPLE_STRETCHES, brackets):
        opacity = track.at(seconds)
        for segment in bracket:
            segment.opacity = opacity
            segment.thickness = 2 * (1.0 + BRACKET_PULSE_GROWTH * emphasis)
        text = f"{end - start:.2f} yr"
        observer_a.labels.append(
            Label(
                BRACKET_X - 0.15 * VIEW_SCALE - growth * label_width(text, LABEL_CHARACTER_WIDTH),
                label_t,
                text,
                text_size=round(LABEL_TEXT_SIZE * growth),
                color=DURATION_COLOR,
                opacity=opacity,
            )
        )
    for mark, (_, _, _, track) in zip(turn_marks, PURPLE_STRETCHES):
        mark.opacity = track.at(seconds)

    # The proper times, placed beside the triangle's sides; the traveller's
    # two give way to their sum, placed beside the turnaround.
    center = ((B_EVENT[0] + C_EVENT[0]) / 3, (B_EVENT[1] + C_EVENT[1]) / 3)
    opacity = PROPER_TIMES_OPACITY.at(seconds)
    sum_opacity = SUM_OPACITY.at(seconds)
    stationary = side_label(((0.0, 0.0), C_EVENT), center, STATIONARY_TEXT, opacity)
    traveller_sum = corner_label(B_EVENT, center, TRAVELLER_TEXT, sum_opacity)
    # The two clocks compared: each pulses as the narration reads it; the
    # home twin's, left of AC, swells leftward, clear of the brackets.
    home_growth = 1.0 + LABEL_PULSE_GROWTH * HOME_PULSE.at(seconds)
    stationary.text_size = round(LABEL_TEXT_SIZE * home_growth)
    stationary.x -= (home_growth - 1.0) * label_width(shown_text(STATIONARY_TEXT), LABEL_CHARACTER_WIDTH)
    traveller_sum.text_size = round(LABEL_TEXT_SIZE * (1.0 + LABEL_PULSE_GROWTH * SUM_PULSE.at(seconds)))
    rest_frame.labels = [
        stationary,
        side_label(((0.0, 0.0), B_EVENT), center, AB_TEXT, opacity * (1.0 - sum_opacity)),
        side_label((B_EVENT, C_EVENT), center, BC_TEXT, BC_OPACITY.at(seconds) * (1.0 - sum_opacity)),
        traveller_sum,
    ]
    return rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        title="Minkowski Twin Paradox",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
