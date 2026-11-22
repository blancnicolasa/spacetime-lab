"""Measure an accelerated worldline's proper time with inscribed inertial segments.

Units use ``c = 1``. After the uniformly accelerated worldlines of
``minkowski_uniform_acceleration`` and its sequel, this takes an arbitrary
one: a traveller who leaves the origin, speeds up, slows down, turns round
and comes back, faster, to ``x = 0``,

    x(t) = A sin^2(π (t / T)^p),

with ``A = 2``, ``T = 10`` and ``p = 1.5``, so its acceleration changes in
size and direction along the way and its speed peaks at about 0.86. It
leaves and returns to a stay-at-home observer resting at ``x = 0``: this is
the twin paradox, with smooth acceleration instead of a sharp turn.

The proper time of any worldline is measured by cutting it into straight
timelike segments -- inertial motion -- and adding their proper times

    Δτ = sqrt(Δt^2 - Δx^2).

Here the segments are chords between events of the worldline at equal
coordinate-time steps ``T / N``. One chord is the stay-at-home's own
worldline, straight from the departure to the reunion, with the largest
proper time between them, ``τ = T = 10``. In Minkowski spacetime a straight
timelike segment has more proper time than any other worldline between its
ends, so every chord has more proper time than the piece of worldline it
replaces: unlike the lengths of chords of a Euclidean curve, which grow
toward the curve's length, the sums shrink toward the worldline's proper
time as the chords multiply,

    N = 1, 2, 4, 8:  τ = 10.000, 9.470, 9.039, 8.807  ->  8.690.

The traveller, back at the reunion, has aged less than the stay-at-home.

The animation shows the traveller's worldline in blue, with three events
tagged with their coordinates, (t, x), in place of the square grid: A the
departure, B the turnaround, the trip's farthest event, and C the reunion.
Then chains of 1, 2, 4 and 8 chords are drawn in turn,
in orange, purple, green and red so they are told apart at a glance, from
the departure, a small dot of the chain's color accompanying the growing tip,
each earlier chain dimming but staying in view. Beside the reunion, a table
gives each chain's number of chords ``N`` and the sum of their proper times
``τ``, in the chain's color, the sum growing live as the chords are drawn;
its rows dim with their chains, leaving a column of sums shrinking toward the exact value. Finally a blue
dot rides along the worldline itself, ``N → ∞``, at a steady pace of its own
time, its proper time counting up smoothly to 8.690. As in
``minkowski_twin_paradox``, it carries its line of simultaneity, of slope v,
light blue, which meets the stay-at-home's purple worldline at its "now" for
the traveller, a blue dot: going out and coming back, that "now" lags behind
the traveller's clock; through the turn, as the line swings, it races ahead
-- the sharp turn's jump, spread over a smooth one.

An inset in the diagram's empty lower right, drawn over it (see
``AnimationRenderer.add_inset``), plots the two clocks against each other:
across, the traveller's own time; up, the home clock it calls "now". Each
pass draws its curve there with it, in its color. Along a chord the curve
climbs below 45 degrees, the home clock running slow; at each kink it
steps straight up, or a little down, as the line of simultaneity swings.
Every curve ends at height 10, the reunion, further left as the chords
multiply: the traveller's age. The ride's curve is smooth, its steps
spread over the turn. After each chain, and the worldline, the animation
pauses for the narration, and it ends with a longer pause.
"""

from __future__ import annotations

import math
from pathlib import Path

from spacetime_lab import (
    FADE_SECONDS,
    AnimationRenderer,
    Keyframes,
    Observer,
    ParametricCurve,
    dim,
    event_marker,
    fade_in,
    fade_out,
    frame_count,
    pulse,
    growing_polyline,
    label_character_width,
    label_width,
    rest_frame_observer,
    smoothstep,
)
from spacetime_lab.geometry import BLACK, BLUE, DARK_GREY, GREEN, LABEL_TEXT_SIZE, ORANGE, PURPLE, RED, WORLDLINE_THICKNESS, Label, LineSegment, tinted
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30
# The traveller's round trip x(t) = AMPLITUDE sin^2(π (t / DURATION)^SKEW):
# a slow departure, the turn at t = 6.3 and a faster return.
AMPLITUDE = 2.0
DURATION = 10.0
SKEW = 1.5
# The number of chords of each chain: the stay-at-home's single one, then
# doubling.
CHORD_COUNTS = [1, 2, 4, 8]
# The view: the round trip, from t = 0 to 10, with the table to its right;
# 12 units across both ways, keeping the grid square.
X_RANGE = (-2.5, 9.5)
T_RANGE = (-1.0, 11.0)

# One color per chain, so the paths are told apart at a glance: orange and
# purple as in minkowski_twin_paradox, then the library's green and red. The
# exact worldline is blue. Each proper time in the table takes its path's
# color, an exception to the series' blue for times.
CHAIN_COLORS = [ORANGE, PURPLE, GREEN, RED]
WORLDLINE_COLOR = BLUE
EVENT_COLOR = BLACK
# The stay-at-home's worldline, x = 0, purple as in minkowski_twin_paradox.
HOME_COLOR = PURPLE
# The ride's line of simultaneity, light, in the traveller's color, across
# the view, and the stay-at-home's "now" for it, a dot on its worldline.
SIMULTANEITY_TINT = 0.5
SIMULTANEITY_REACH = 15.0
# The table beside the reunion: its top-left corner, the height of a row,
# and the gap between its two columns, in coordinate units.
TABLE_X = 3.0
TABLE_T = 10.4
TABLE_ROW_HEIGHT = 0.45
TABLE_GAP = 0.4
# The width of one label character in coordinate units, for this view.
LABEL_CHARACTER_WIDTH = label_character_width(X_RANGE)
# The inset: the two clocks against each other, in the diagram's empty
# lower right: its box in the diagram's
# coordinates, and the range it shows, from 0 to 10 years both ways, with
# room for its axes' names.
CLOCKS_X_BOX = (3.3, 9.3)
CLOCKS_T_BOX = (-0.9, 5.1)
CLOCKS_RANGE = (-2.5, 12.0)
# How far the name across sits below the values, in the inset's units.
CLOCKS_NAME_DROP = 1.1
CLOCKS_THICKNESS = 2
# A label character's width in the inset's units: its labels keep their
# size on screen, and its units are smaller.
CLOCKS_SCALE = (CLOCKS_RANGE[1] - CLOCKS_RANGE[0]) / (CLOCKS_X_BOX[1] - CLOCKS_X_BOX[0])
CLOCKS_CHARACTER_WIDTH = LABEL_CHARACTER_WIDTH * CLOCKS_SCALE
# How far an event's tag sits beside it, and above it, in coordinate units.
EVENT_LABEL_GAP = 0.25
EVENT_LABEL_RISE = 0.35
# The proper times are always written with three decimals, so they keep one
# width as they count up.
PROPER_TIME_DECIMALS = 3

# The timeline, in seconds. The traveller's worldline fades in, with the
# departure and reunion, and NARRATION_SECONDS leave time to present it.
# Then each chain in turn, in two steps: on its cue the previous chain dims
# and the new one is split, all its chords and their sum shown at once;
# then, on a second cue, the traveller moves along it, carrying its line of
# simultaneity and drawing its curve in the inset, slowly, until just
# before the next chain's cue, at least MOVE_SECONDS. Finally the integral,
# and the ride along the worldline itself; the narration gets
# END_NARRATION_SECONDS more at the end.
WORLDLINE_START = 0.5
MOVE_SECONDS = 8.0
# How long before the next cue a moving traveller arrives, and how long
# after its split the last chain's traveller starts, its paragraph having
# no second cue.
MOVE_END_LEAD = 1.5
# How long after its cue the second chain's traveller reaches the reunion.
CURVE_END_LAG = 1.0
LAST_MOVE_DELAY = 1.0
# The worldline's own pass is a ride, as in minkowski_twin_paradox: slower,
# carrying its line of simultaneity, at a steady pace of the traveller's own
# time on each of its three legs -- out until the turn begins, through the
# turn, and back -- each timed to the narration. RIDE_SECONDS is its
# length without narration; with it, the ride reaches the reunion
# RIDE_END_LEAD seconds before the narration moves on.
RIDE_SECONDS = 12.0
RIDE_END_LEAD = 1.5
NARRATION_SECONDS = 7.0
END_NARRATION_SECONDS = 5.0
#
# Narrated (see ``spacetime_lab.narration``), each step starts on its cue,
# but never before the step before it can end; and the animation ends a
# moment after the voice. Each chain is split on its cue, PASS_STARTS, and
# its traveller moves from its own cue, MOVE_STARTS -- for the first three,
# the narration's pointers at the inset: its axes, the second chain's
# curve, the fourth's step down.
PASS_NAMES = ["one_chord", "two_chords", "four_chords", "eight_chords", "worldline_pass"]
MOVE_NAMES = ["inset", "look", "step_down", None]
# First, as the narration recalls the previous slide, the triangle A, B, C
# that replaced such a worldline there, until the first chain.
TRIANGLE_START = beat("triangle", WORLDLINE_START + FADE_SECONDS + 2.0, earliest=WORLDLINE_START + FADE_SECONDS)
PASS_STARTS = []
MOVE_STARTS = []
previous_end = WORLDLINE_START + FADE_SECONDS
for name, move_name in zip(PASS_NAMES, MOVE_NAMES):
    PASS_STARTS.append(beat(name, previous_end + NARRATION_SECONDS, earliest=previous_end))
    split = PASS_STARTS[-1] + FADE_SECONDS
    MOVE_STARTS.append(beat(move_name, split + LAST_MOVE_DELAY, earliest=split) if move_name else split + LAST_MOVE_DELAY)
    previous_end = MOVE_STARTS[-1] + MOVE_SECONDS
INTEGRAL_START = beat("integral", previous_end + NARRATION_SECONDS, earliest=previous_end)
PASS_STARTS.append(beat("worldline_pass", INTEGRAL_START + NARRATION_SECONDS, earliest=INTEGRAL_START + FADE_SECONDS))
# Each traveller arrives just before the next step's cue, the next chain's
# or, for the last, the integral's.
MOVE_ENDS = [max(move + MOVE_SECONDS, following - MOVE_END_LEAD) for move, following in zip(MOVE_STARTS, [*PASS_STARTS[1:-1], INTEGRAL_START])]
INSET_START, LOOK_START, STEP_DOWN_START = MOVE_STARTS[:3]
# The second chain's traveller, though, arrives as the narration says its
# curve ends at ten, a moment after that cue, where its curve and the first
# chain's pulse, ending apart.
CURVE_END_START = beat("curve_end", LOOK_START + MOVE_SECONDS, earliest=LOOK_START + 1.0)
MOVE_ENDS[1] = CURVE_END_START + CURVE_END_LAG
# The ride: out until the narration turns to the turn, then through it and
# back until just before it moves on to the lesson.
RIDE_START = PASS_STARTS[-1] + FADE_SECONDS
TURN_START = beat("turn", RIDE_START + 0.4 * RIDE_SECONDS, earliest=RIDE_START)
BACK_START = beat("back", TURN_START + 0.35 * RIDE_SECONDS, earliest=TURN_START)
RIDE_END = max(BACK_START + 1.0, beat("lesson", RIDE_START + RIDE_SECONDS + RIDE_END_LEAD, earliest=BACK_START) - RIDE_END_LEAD)
COMPLETE_TIMES = [*MOVE_ENDS, RIDE_END]
END = ending(RIDE_END + NARRATION_SECONDS + END_NARRATION_SECONDS, earliest=RIDE_END)
FRAME_COUNT = frame_count(END, FRAME_RATE)


WORLDLINE_OPACITY = fade_in(WORLDLINE_START)
# How far each chain's traveller has moved, from 0 to 1 of the round trip's
# coordinate time, from its cue to just before the next; the ride's
# progress, of the traveller's own, is set once its proper time is
# tabulated (see RIDE_PROGRESS).
PROGRESSES = [Keyframes(0.0).hold(move).to(1.0, move_end - move) for move, move_end in zip(MOVE_STARTS, MOVE_ENDS)]
# Each chain, and its table row, shows whole from its split; its traveller,
# with its line of simultaneity, from its move. Each chain dims when the
# next pass starts, its traveller fading out while its row dims with it.
SHOWN = [fade_in(start) for start in PASS_STARTS]
MOVING = [fade_in(move) for move in MOVE_STARTS]
DIMMINGS = [dim(start) for start in PASS_STARTS[1:]]
DOT_FADES_OUT = [fade_out(start) for start in PASS_STARTS[1:]]
# The inset appears with the first pass; then its axes' names pulse as the
# narration introduces them, the second pass's curve as it is explained,
# and the fourth's steps down as they are pointed at.
CLOCKS_OPACITY = fade_in(PASS_STARTS[0])
# The recalled triangle, in from its cue, out as the first chain is split.
TRIANGLE_OPACITY = fade_in(TRIANGLE_START).hold(PASS_STARTS[0] - TRIANGLE_START - FADE_SECONDS).to(0.0, FADE_SECONDS, ease=smoothstep)
TRIANGLE_COLOR = DARK_GREY
INSET_PULSE = pulse(INSET_START)
LOOK_PULSE = pulse(LOOK_START)
CURVE_END_PULSE = pulse(CURVE_END_START)
STEP_DOWN_PULSE = pulse(STEP_DOWN_START)
CLOCKS_PULSE_GROWTH = 1.5
NAME_PULSE_GROWTH = 0.3


def traveller_x(t: float) -> float:
    """Return the traveller's position at coordinate time ``t``."""
    return AMPLITUDE * math.sin(math.pi * (t / DURATION) ** SKEW) ** 2


def traveller_speed(t: float) -> float:
    """Return the traveller's velocity dx/dt at coordinate time ``t``."""
    phase = t / DURATION
    return AMPLITUDE * math.pi * SKEW * phase ** (SKEW - 1.0) * math.sin(2.0 * math.pi * phase**SKEW) / DURATION


def traveller_proper_time(t: float, steps: int = 400) -> float:
    """Return the traveller's proper time from the departure to coordinate time ``t``: the integral of sqrt(1 - v^2)."""
    step = t / steps
    return sum(math.sqrt(1.0 - traveller_speed((index + 0.5) * step) ** 2) for index in range(steps)) * step


# The turnaround, the trip's farthest event: where (t / DURATION)^SKEW = 1/2.
TURNAROUND_TIME = DURATION * 0.5 ** (1.0 / SKEW)


def event_coordinates(x: float, t: float) -> str:
    """Return an event's coordinates written time first, as the series writes them: (t, x), zeros bare."""
    return "(" + ", ".join("0" if abs(value) < 1e-9 else f"{value:.2f}" for value in (t, x)) + ")"


# The traveller's proper time along the trip, tabulated, to ride it at a
# steady pace of its own time: the coordinate time at which it has aged a
# given fraction of the whole.
RIDE_STEPS = 400
RIDE_TIMES = [index * DURATION / RIDE_STEPS for index in range(RIDE_STEPS + 1)]
RIDE_PROPER_TIMES = [traveller_proper_time(t, 100) for t in RIDE_TIMES]
# The ride's progress, the fraction of the traveller's own time, steady on
# each leg: out to the turn's beginning, where its speed away peaks and its
# acceleration turns toward home, reached on the turn's cue; through the
# turn to its end, where its speed back peaks, reached on the way back's
# cue; then back to the reunion.
TURN_FRACTION = max(zip(RIDE_TIMES, RIDE_PROPER_TIMES), key=lambda pair: traveller_speed(pair[0]))[1] / RIDE_PROPER_TIMES[-1]
BACK_FRACTION = min(zip(RIDE_TIMES, RIDE_PROPER_TIMES), key=lambda pair: traveller_speed(pair[0]))[1] / RIDE_PROPER_TIMES[-1]
RIDE_PROGRESS = (
    Keyframes(0.0)
    .hold(RIDE_START)
    .to(TURN_FRACTION, TURN_START - RIDE_START)
    .to(BACK_FRACTION, BACK_START - TURN_START)
    .to(1.0, RIDE_END - BACK_START)
)


def ride_time(fraction: float) -> float:
    """Return the coordinate time at which the traveller has aged ``fraction`` (0..1) of its whole proper time."""
    target = fraction * RIDE_PROPER_TIMES[-1]
    for index in range(RIDE_STEPS):
        if RIDE_PROPER_TIMES[index + 1] >= target:
            t0, t1 = RIDE_TIMES[index], RIDE_TIMES[index + 1]
            tau0, tau1 = RIDE_PROPER_TIMES[index], RIDE_PROPER_TIMES[index + 1]
            return t0 + (t1 - t0) * (target - tau0) / (tau1 - tau0)
    return DURATION


def home_now(t: float) -> float:
    """Return the stay-at-home's "now" for the traveller at coordinate time ``t``: where its line of simultaneity, of slope v, meets x = 0."""
    return t - traveller_speed(t) * traveller_x(t)


def chain(chord_count: int, progress: float, color: list[int], opacity: float) -> tuple[list[LineSegment], tuple[float, float], float]:
    """Return a chain's chords, drawn from the departure up to ``progress`` (0..1) of the trip, its tip and the proper time drawn so far.

    The chords join the traveller's events at equal coordinate-time steps;
    each one's proper time is sqrt(Δt^2 - Δx^2). The chord being drawn grows
    from its start, and adds its proper time in proportion, so the sum
    grows live.
    """
    times = [index * DURATION / chord_count for index in range(chord_count + 1)]
    points = [(traveller_x(t), t) for t in times]
    segments, tip, completed = growing_polyline(points, progress, color, opacity)
    chord_proper_times = [math.sqrt((t1 - t0) ** 2 - (x1 - x0) ** 2) for (x0, t0), (x1, t1) in zip(points, points[1:])]
    proper_time = sum(chord_proper_times[:completed])
    if completed < chord_count:
        proper_time += max(progress * chord_count - completed, 0.0) * chord_proper_times[completed]
    return segments, tip, proper_time


def table_row(row: int, count_text: str, color: list[int], proper_time: float, opacity: float) -> list[Label]:
    """Return one row of the table: the number of chords and the proper time, both in its path's color.

    An exception to the series' blue for times: here each row must point to
    its path at a glance.
    """
    t = TABLE_T - row * TABLE_ROW_HEIGHT
    proper_time_x = TABLE_X + label_width("N → ∞", LABEL_CHARACTER_WIDTH) + TABLE_GAP
    return [
        Label(TABLE_X, t, count_text, color=color, opacity=opacity),
        Label(proper_time_x, t, f"τ = {proper_time:.{PROPER_TIME_DECIMALS}f}", color=color, opacity=opacity),
    ]


def build_scene() -> tuple[Observer, ParametricCurve, list[Observer], list[Observer]]:
    """Build the rest frame; return it, the traveller's worldline, the departure and reunion, and the passes' dots.

    The chains and the table are set each frame.
    """
    worldline = ParametricCurve(
        callback=lambda t: (traveller_x(t), t),
        p_min=0.0,
        p_max=DURATION,
        steps=200,
        color=WORLDLINE_COLOR,
        thickness=WORLDLINE_THICKNESS,
    )
    # Drawn at the top level, over the worldlines they sit on, as in
    # minkowski_twin_paradox.
    # Named and tagged with their coordinates, (t, x), as in
    # minkowski_twin_paradox: A the departure and C the reunion, both
    # tagged left of the stay-at-home's worldline, clear of the chains; and
    # B the turnaround, the trip's farthest event, tagged to its right.
    events = []
    for tag, letter, (x, t), label_x in (
        ("departure", "A", (0.0, 0.0), None),
        ("turnaround", "B", (traveller_x(TURNAROUND_TIME), TURNAROUND_TIME), EVENT_LABEL_GAP),
        ("reunion", "C", (0.0, DURATION), None),
    ):
        text = f"{letter} {event_coordinates(x, t)}"
        if label_x is None:
            label_x = -EVENT_LABEL_GAP - label_width(text, LABEL_CHARACTER_WIDTH)
        events.append(event_marker(tag, x, t, text, color=EVENT_COLOR, label_x=label_x, label_t=EVENT_LABEL_RISE))
    # One dot per chain, in its color, then the worldline's own, blue.
    dots = [
        event_marker(f"chain_tip_{index}", 0.0, 0.0, color=color)
        for index, color in enumerate(CHAIN_COLORS)
    ]
    dots.append(event_marker("worldline_tip", 0.0, 0.0, color=WORLDLINE_COLOR))
    # The stay-at-home, its worldline the time axis, drawn over it; and,
    # for each pass, its "now" for the traveller, in the pass's color.
    home = Observer(tag="home", show_time_axis=True, time_axis_color=HOME_COLOR)
    home_now_dots = [event_marker(f"home_now_{index}", 0.0, 0.0, color=color) for index, color in enumerate(CHAIN_COLORS)]
    home_now_dots.append(event_marker("home_now_ride", 0.0, 0.0, color=WORLDLINE_COLOR))
    rest_frame = rest_frame_observer(
        time_axis_name="t [yr]",
        spatial_axis_name="x [ly]",
        # The events carry their coordinates, so neither the grid nor the
        # axes' values are shown.
        show_grid=False,
        show_grid_coordinates=False,
        show_line_segments=True,
        parametric_curves=[worldline],
        sub_observers=[home, *dots, *home_now_dots, *events],
    )
    return rest_frame, worldline, events, dots, home_now_dots, build_clocks()


def build_clocks() -> tuple[Observer, list[Observer], list[Label]]:
    """Build the inset's scene, the two clocks against each other; return its root, the passes' tips and its axes' names.

    Not spacetime: across, the traveller's own time; up, the stay-at-home's
    clock the traveller calls "now". Only the axes' values 5 and 10 are
    written, enough to read the curves' ends, the reunion, at height 10.
    """
    tips = [event_marker(f"clocks_tip_{index}", 0.0, 0.0, color=color) for index, color in enumerate(CHAIN_COLORS)]
    tips.append(event_marker("clocks_tip_ride", 0.0, 0.0, color=WORLDLINE_COLOR))
    gap = EVENT_LABEL_GAP * CLOCKS_SCALE
    labels = []
    for value in (5, 10):
        text = str(value)
        labels.append(Label(value - label_width(text, CLOCKS_CHARACTER_WIDTH) / 2, -gap, text))
        labels.append(Label(-gap - label_width(text, CLOCKS_CHARACTER_WIDTH), value + gap, text))
    # The axes' names, placed here rather than by the library, whose
    # placement assumes a full-size diagram: across, under the values,
    # ending at the right edge; up, beside the axis's top.
    # Both are proper times: across, the accelerated traveller's; up, the
    # inertial stay-at-home's, read on the traveller's line of
    # simultaneity, which the narration explains. Sized by the text they
    # show, not their LaTeX source.
    across = r"$\tau_{\text{accelerated}}$ [yr]"
    across_width = label_width("τaccelerated [yr]", CLOCKS_CHARACTER_WIDTH)
    names = [
        Label(CLOCKS_RANGE[1] - gap - across_width, -gap - CLOCKS_NAME_DROP, across),
        Label(gap, CLOCKS_RANGE[1] - gap, r"$\tau_{\text{inertial}}$ [yr]"),
    ]
    labels += names
    frame = rest_frame_observer(
        tag="clocks",
        show_grid=False,
        show_grid_coordinates=False,
        show_axis_names=False,
        show_line_segments=True,
        labels=labels,
        sub_observers=tips,
    )
    return frame, tips, names


def chain_clocks(
    chord_count: int, progress: float, color: list[int], opacity: float, thickness: float = CLOCKS_THICKNESS, step_down_thickness: float | None = None,
) -> tuple[list[LineSegment], tuple[float, float]]:
    """Return a chain's two clocks against each other, in the inset, up to ``progress`` (0..1) of the trip, and its tip.

    The curve is drawn ``thickness`` thick, and its steps down
    ``step_down_thickness``, to point at them; as thick by default.

    Along each chord the traveller ages sqrt(1 - v^2) per unit of
    coordinate time, while the home "now", t - v x, rises more slowly: the
    curve climbs below 45 degrees. At each kink v changes, the line of
    simultaneity swings, and the home "now" jumps, up or down, by -x Δv: a
    vertical step.
    """
    step = DURATION / chord_count
    times = [index * step for index in range(chord_count + 1)]
    xs = [traveller_x(t) for t in times]
    velocities = [(x1 - x0) / step for x0, x1 in zip(xs, xs[1:])]
    segments = []
    tip = (0.0, 0.0)
    aged = 0.0
    for index, v in enumerate(velocities):
        covered = min(1.0, progress * chord_count - index)
        if covered <= 0.0:
            break
        t0 = times[index]
        t1 = t0 + covered * step
        start = (aged, t0 - v * xs[index])
        aged += math.sqrt(1.0 - v * v) * (t1 - t0)
        tip = (aged, t1 - v * (xs[index] + v * (t1 - t0)))
        segments.append(LineSegment(*start, *tip, color=color, thickness=thickness, opacity=opacity))
        if covered >= 1.0 and index + 1 < chord_count and progress * chord_count > index + 1:
            after = (aged, times[index + 1] - velocities[index + 1] * xs[index + 1])
            step_thickness = step_down_thickness if step_down_thickness is not None and after[1] < tip[1] else thickness
            segments.append(LineSegment(*tip, *after, color=color, thickness=step_thickness, opacity=opacity))
            tip = after
    return segments, tip


def ride_clocks(t: float, opacity: float) -> tuple[list[LineSegment], tuple[float, float]]:
    """Return the ride's two clocks against each other, in the inset, up to coordinate time ``t``, and its tip: a smooth curve, its jumps spread over the turn."""
    points = [(tau, home_now(time)) for time, tau in zip(RIDE_TIMES, RIDE_PROPER_TIMES) if time < t]
    points.append((traveller_proper_time(t), home_now(t)))
    segments = [LineSegment(*p0, *p1, color=WORLDLINE_COLOR, thickness=CLOCKS_THICKNESS, opacity=opacity) for p0, p1 in zip(points, points[1:])]
    return segments, points[-1]


def chord_velocity(chord_count: int, progress: float) -> float:
    """Return the velocity of a chain's chord being drawn at ``progress`` (0..1) of the trip: the previous chord's until the tip passes a kink."""
    step = DURATION / chord_count
    index = min(chord_count - 1, max(0, math.ceil(progress * chord_count) - 1))
    return (traveller_x((index + 1) * step) - traveller_x(index * step)) / step


def simultaneity_line(x: float, t: float, v: float, color: list[int], opacity: float) -> LineSegment:
    """Return the line of simultaneity through the event (x, t) of an observer moving at ``v``, of slope v, light, in its color, across the view."""
    reach = SIMULTANEITY_REACH
    return LineSegment(x - reach, t - v * reach, x + reach, t + v * reach, color=tinted(color, SIMULTANEITY_TINT), thickness=2, opacity=opacity)


def update_scene(scene: tuple, seconds: float) -> tuple[Observer, Observer]:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observers, the diagram's and the inset's, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    rest_frame, worldline, events, dots, home_now_dots, clocks = scene
    worldline_opacity = WORLDLINE_OPACITY.at(seconds)
    worldline.opacity = worldline_opacity
    for event in events:
        event.opacity = worldline_opacity

    segments = []
    labels = []
    for index, chord_count in enumerate(CHORD_COUNTS):
        dimming = DIMMINGS[index].at(seconds)
        # The chain, split whole at once, and its sum; then its traveller,
        # moving along it.
        chain_segments, _, proper_time = chain(chord_count, 1.0, CHAIN_COLORS[index], SHOWN[index].at(seconds) * dimming)
        segments += chain_segments
        _, tip, _ = chain(chord_count, PROGRESSES[index].at(seconds), CHAIN_COLORS[index], 0.0)
        dots[index].set_pos(*tip)
        tip_opacity = MOVING[index].at(seconds) * DOT_FADES_OUT[index].at(seconds)
        dots[index].opacity = tip_opacity
        # The chain's line of simultaneity through its tip, of the slope of
        # the chord being drawn: it swings at once at each kink, and the
        # home "now" jumps. It leaves with the tip.
        v = chord_velocity(chord_count, PROGRESSES[index].at(seconds))
        segments.append(simultaneity_line(*tip, v, CHAIN_COLORS[index], tip_opacity))
        home_now_dots[index].set_pos(0.0, tip[1] - v * tip[0])
        home_now_dots[index].opacity = tip_opacity
        labels += table_row(index, f"N = {chord_count}", CHAIN_COLORS[index], proper_time, SHOWN[index].at(seconds) * dimming)
    # Last, the ride along the worldline itself, at a steady pace of the
    # traveller's own time: its proper time counts up smoothly, and it
    # carries its line of simultaneity, of slope v, which meets the
    # stay-at-home's worldline at its "now" for the traveller. Going out
    # and coming back, that "now" lags; through the turn, as the line
    # swings, it races ahead.
    t = ride_time(RIDE_PROGRESS.at(seconds))
    x = traveller_x(t)
    ride_opacity = SHOWN[-1].at(seconds)
    dots[-1].set_pos(x, t)
    dots[-1].opacity = ride_opacity
    segments.append(simultaneity_line(x, t, traveller_speed(t), WORLDLINE_COLOR, ride_opacity))
    home_now_dots[-1].set_pos(0.0, home_now(t))
    home_now_dots[-1].opacity = ride_opacity
    # The recalled triangle's two straight sides, A to B and B to C; its
    # third, A to C, is the purple worldline.
    triangle_opacity = TRIANGLE_OPACITY.at(seconds)
    if triangle_opacity > 0.0:
        turnaround = (traveller_x(TURNAROUND_TIME), TURNAROUND_TIME)
        segments.append(LineSegment(0.0, 0.0, *turnaround, color=TRIANGLE_COLOR, thickness=2, opacity=triangle_opacity))
        segments.append(LineSegment(*turnaround, 0.0, DURATION, color=TRIANGLE_COLOR, thickness=2, opacity=triangle_opacity))
    rest_frame.line_segments = segments
    labels += table_row(len(CHORD_COUNTS), "N → ∞", WORLDLINE_COLOR, traveller_proper_time(t), ride_opacity)
    rest_frame.labels = labels

    # The inset: each pass's two clocks against each other, drawn with it,
    # in its color, and dimming with it.
    # It shows from the first pass on; before, it is hidden. Its axes'
    # names pulse as the narration introduces them, the second pass's
    # curve as it is explained, and the fourth's steps down.
    clocks_frame, clocks_tips, clocks_names = clocks
    if seconds < PASS_STARTS[0]:
        return rest_frame, None
    clocks_frame.opacity = CLOCKS_OPACITY.at(seconds)
    for name in clocks_names:
        name.text_size = round(LABEL_TEXT_SIZE * (1.0 + NAME_PULSE_GROWTH * INSET_PULSE.at(seconds)))
    thicknesses = [CLOCKS_THICKNESS] * len(CHORD_COUNTS)
    thicknesses[1] = CLOCKS_THICKNESS * (1.0 + CLOCKS_PULSE_GROWTH * LOOK_PULSE.at(seconds))
    # As the narration says the second curve ends at ten, left of the
    # first, the diagonal, both pulse.
    curve_end_emphasis = CLOCKS_PULSE_GROWTH * CURVE_END_PULSE.at(seconds)
    thicknesses[0] *= 1.0 + curve_end_emphasis
    thicknesses[1] *= 1.0 + curve_end_emphasis
    step_down_thickness = CLOCKS_THICKNESS * (1.0 + 2.0 * CLOCKS_PULSE_GROWTH * STEP_DOWN_PULSE.at(seconds))
    clock_segments = []
    for index, chord_count in enumerate(CHORD_COUNTS):
        opacity = SHOWN[index].at(seconds) * DIMMINGS[index].at(seconds)
        chain_curve, tip = chain_clocks(
            chord_count, PROGRESSES[index].at(seconds), CHAIN_COLORS[index], opacity, thicknesses[index],
            step_down_thickness if index == 2 else None,
        )
        clock_segments += chain_curve
        clocks_tips[index].set_pos(*tip)
        clocks_tips[index].opacity = MOVING[index].at(seconds) * DOT_FADES_OUT[index].at(seconds)
    ride_curve, tip = ride_clocks(t, ride_opacity)
    clock_segments += ride_curve
    clocks_tips[-1].set_pos(*tip)
    clocks_tips[-1].opacity = ride_opacity
    clocks_frame.line_segments = clock_segments
    return rest_frame, clocks_frame


def add_clocks(animation: AnimationRenderer, host) -> None:
    """Add the inset, the two clocks against each other, over the lower right of ``host``, the animation's or a slide's diagram."""
    animation.add_inset(host, x_box=CLOCKS_X_BOX, t_box=CLOCKS_T_BOX, x_range=CLOCKS_RANGE, t_range=CLOCKS_RANGE)


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        title="Minkowski Acceleration",
        frame_rate=FRAME_RATE,
    ) as animation:
        add_clocks(animation, animation.diagram)
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(*update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
