"""Show that the worldline built by parallel transport takes the most proper time, among fair paths.

Two steps of the free-falling worldline that ``schwarzschild_parallel_transport_1``
builds, its second and third, A -> B -> B', each one unit of proper time, two in all, are
compared with other paths from A to B'. First the grid's straight line,
the chord A -> B', in gold: measured in one leg, with the metric at A, it
seems longer, 2.025; but that measure is not fair, the metric at A
holding only near A. Split into two legs of equal proper time at M, each
measured with the metric where it starts, as the worldline's two steps
are, it takes 1.992, less than the worldline.

Then any fair path: a stop M, two legs of equal proper time, each
measured with the metric at the event where it starts. Above the one-unit
time curve of the metric at A, the first leg is longer than one unit;
below that of the reverse metric of B' (see
``schwarzschild_reverse_metric_1``), the second is. The two regions,
shaded in two light purples, each with its condition written in it: a
fair path longer than the worldline would need its stop in both, and they
meet only at B, which pulses; so no fair path takes more than 1 + 1 = 2,
and only the worldline reaches it, the chain's readout pulsing. With steps
this coarse the curves overlap by a hair, 2.003 at most, 0.04 beside B; as
the steps shrink, the difference vanishes like the square of the step, and
the curves touch exactly at B. M, the chord's fair split, fades with the
chord, leaving B alone where the regions meet.

No grid; the devices show their blue time curves only, on which the
argument rests.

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
    Level,
    Observer,
    center_cross,
    fade_in,
    fade_out,
    pulse,
    rest_frame_observer,
    reverse_time_offset,
    schwarzschild_reverse_metric_observer,
    Polygon,
    timelike_hyperbolas,
    triangle_fan,
)
from spacetime_lab.geometry import (
    ARROW_SIZE,
    BLACK,
    BLUE,
    GOLD,
    GREEN,
    LABEL_TEXT_SIZE,
    MARKER_SIZE,
    MID_GREY,
    PURPLE,
    RED,
    VECTOR_THICKNESS,
    Label,
    LineSegment,
    label_character_width,
    label_width,
    tinted,
)
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30

HORIZON_X = 1.0
# Two steps of the worldline built by schwarzschild_parallel_transport_1,
# its second and third, where its basis vectors are tilted already: A, the
# tip of the first step from the observer's start at rest at r = 2; B one
# unit of proper time along A's boosted time basis vector, and B' one unit
# along B's. The first step, from START to A, shows faintly below them.
START = (2.0, 0.0)
A = (2.0, math.sqrt(2.0))
B = (1.9225422140153854, 2.8368866922376306)
B_PRIME = (1.7725811420804187, 4.31391941052242)
# The first step's faintness.
START_OPACITY = 0.35

# The view, zoomed in on the two steps, square so the metric keeps its
# shape, with the horizon and the time axis on the right.
X_RANGE = (-0.55, 4.35)
T_RANGE = (-0.3, 4.6)
ORIENTATION = DiagramOrientation.SPACETIME_X_INC_LEFT
# The arrowheads, one size on screen with the chapter's full views.
ARROW = ARROW_SIZE * (X_RANGE[1] - X_RANGE[0]) / 10.0
CHARACTER_WIDTH = label_character_width(X_RANGE)

CHAIN_COLOR = GREEN
CHORD_COLOR = GOLD
STOP_COLOR = PURPLE
# The two devices, with their one-unit time curves only: the metric at A, its
# hyperbolas over this parameter range, and the reverse metric of B', its
# curves within this extent of B', a little darker, as on slide 4.03, its
# mark four triangles pointing in; both curves' ends fade over this
# fraction of their length.
UNIT = (1,)
HYPERBOLA_EXTENT = 1.2
REVERSE_EXTENT = 2.6
REVERSE_TINT = 0.2
REVERSE_CROSS_SIZE = 0.07
REVERSE_CROSS_GAP = 0.02
REVERSE_SPACE_COLOR = tinted(RED, REVERSE_TINT)
CURVE_FADE = 0.2
# The readouts' rows, from the view's top, in coordinate units.
READOUT_ROWS = (0.15, 0.46, 0.77)
# The events' coordinates, time first, as a small grey legend under the
# readouts, for the viewer who checks the numbers: from the top, the rows
# where A, B and B' are listed, three decimals, as the readouts.
LEGEND_ROWS = (0.85, 1.07, 1.29)
LEGEND_SIZE = round(0.8 * LABEL_TEXT_SIZE)
# The readouts' decimals: three, so the chord's 2.025 shows against the
# worldline's 2.000, and its two legs, 0.996 each, add up as written.
DECIMALS = 3
HORIZON_COLOR = BLACK
TIME_AXIS_NAME = "$t$ [$r_s$]"
SPACE_AXIS_NAME = "$r$ [$r_s$]"
HORIZON_NAME = "event horizon"
# How far the events' letters sit from them, in coordinate units.
LETTER_GAP = 0.17

# The regions where a leg is longer than one unit: above the metric at A's
# curve, the first; below the reverse metric of B''s, the second; two light
# purples, each with its condition, inside it; how much B's mark grows as
# the regions meet there; and how much the chain's readout grows as no fair
# path beats it.
A_REGION_FILL = tinted(PURPLE, 0.82)
B_REGION_FILL = tinted(PURPLE, 0.72)
REGION_TEXT_SIZE = LABEL_TEXT_SIZE
A_REGION_TEXT = "AM > 1"
B_REGION_TEXT = "MB' > 1"
REGION_TEXT_WIDTH = label_width(B_REGION_TEXT, CHARACTER_WIDTH)
A_REGION_TEXT_AT = (B[0] + 0.55, B[1] + 0.75)
B_REGION_TEXT_AT = (B[0] + 0.5, B[1] - 0.45)
MARK_GROWTH = 0.8
PULSE_GROWTH = 0.3


def g00(r: float) -> float:
    """Return the metric's time factor at r: 1 - r_s/r, with r_s = 1."""
    return 1.0 - HORIZON_X / r


def leg(start: tuple[float, float], end: tuple[float, float]) -> float:
    """Return the proper time of the straight leg from ``start`` to ``end``, measured with the metric at ``start``; 0 if it is not timelike."""
    dx, dt = end[0] - start[0], end[1] - start[1]
    g = g00(start[0])
    square = g * dt * dt - dx * dx / g
    return math.sqrt(square) if square > 0.0 and dt > 0.0 else 0.0


def chord_split() -> tuple[float, float]:
    """Return M, the event on the chord A -> B' whose two legs, A -> M and M -> B', take the same proper time, each measured with the metric where it starts."""
    low, high = 0.01, 0.99
    for _ in range(60):
        middle = (low + high) / 2
        m = (A[0] + middle * (B_PRIME[0] - A[0]), A[1] + middle * (B_PRIME[1] - A[1]))
        if leg(A, m) < leg(m, B_PRIME):
            low = middle
        else:
            high = middle
    return m


M = chord_split()
CHORD_ONE_LEG = leg(A, B_PRIME)
CHORD_LEG = leg(A, M)


def metric_at_a() -> Observer:
    """Return the metric at A, its one-unit time hyperbola, blue, and its cross."""
    style = {"p_min": -HYPERBOLA_EXTENT, "p_max": HYPERBOLA_EXTENT, "fade_start": CURVE_FADE, "fade_end": CURVE_FADE}
    metric = Observer(
        tag="metric_a",
        x=A[0],
        t=A[1],
        show_parametric_curves=True,
        # Its future branch only: the argument never uses the past one.
        parametric_curves=[curve for curve in timelike_hyperbolas(UNIT, **style) if curve.points()[0][1] > 0.0],
        line_segments=center_cross(size=0.07),
        show_line_segments=True,
    )
    metric.set_schwarzschild_transform(boost=0.0, x0=A[0], horizon_x=HORIZON_X)
    return metric


def reverse_metric_of_b_prime() -> Observer:
    """Return the reverse metric of B', its one-unit time curves, blue, a little darker than the metric's, and its triangles."""
    reverse = schwarzschild_reverse_metric_observer(
        "reverse_b_prime", *B_PRIME, UNIT, REVERSE_EXTENT, horizon_x=HORIZON_X,
        center_size=REVERSE_CROSS_SIZE, center_gap=REVERSE_CROSS_GAP,
        time_color=tinted(BLUE, REVERSE_TINT), space_color=REVERSE_SPACE_COLOR,
    )
    # Its time curves only: the argument rests on them.
    reverse.parametric_curves = [curve for curve in reverse.parametric_curves if curve.color != REVERSE_SPACE_COLOR]
    return reverse


# The timeline, in seconds, following the narration of slide 4.05: the
# axes and the horizon from the start; the chain, A -> B -> B', with its
# readout; the chord, in gold, one leg measured with the metric at A; split
# at M into two fair legs; then any fair path: the chord and M fade,
# as the two devices appear, the metric at A and the reverse metric of B';
# the region above the first's curve, then the region below the second's,
# each shaded with its condition; B's mark pulsing as the narration says
# they meet only there; and the chain's readout pulsing, no fair path
# beating it.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice.
CHAIN_START = beat("chain", 0.5, earliest=0.0)
CHORD_START = beat("chord", CHAIN_START + 5.0, earliest=CHAIN_START + FADE_SECONDS)
SPLIT_START = beat("split", CHORD_START + 8.0, earliest=CHORD_START + FADE_SECONDS)
KISS_START = beat("kiss", SPLIT_START + 5.0, earliest=SPLIT_START + FADE_SECONDS)
ABOVE_START = beat("above", KISS_START + 8.0, earliest=KISS_START + FADE_SECONDS)
BELOW_START = beat("below", ABOVE_START + 6.0, earliest=ABOVE_START + FADE_SECONDS)
BOTH_START = beat("both", BELOW_START + 6.0, earliest=BELOW_START + FADE_SECONDS)
MEET_START = beat("meet", BOTH_START + 7.0, earliest=BOTH_START + FADE_SECONDS)
NONE_START = beat("none", MEET_START + 4.0, earliest=MEET_START + PULSE_SECONDS)
END = ending(NONE_START + PULSE_SECONDS + 10.0, earliest=NONE_START + PULSE_SECONDS)
FRAME_COUNT = round(END * FRAME_RATE)

CHAIN_OPACITY = fade_in(CHAIN_START)
CHORD_OPACITY = fade_in(CHORD_START)
SPLIT_PROGRESS = fade_in(SPLIT_START)
CHORD_FADE = fade_out(KISS_START)
CURVES_OPACITY = fade_in(KISS_START)
A_REGION_OPACITY = fade_in(ABOVE_START)
B_REGION_OPACITY = fade_in(BELOW_START)
MEET_PULSE = pulse(MEET_START)
NONE_PULSE = pulse(NONE_START)


def region_inside(outline: list[tuple[float, float]], center: tuple[float, float]) -> list[Polygon]:
    """Return the region within the closed ``outline``, as a fan of triangles from ``center``, a point that sees all of it."""
    return triangle_fan(center, [*outline, outline[0]], (0, 0, 0))


def bisect(function, low: float, high: float) -> float:
    """Return where ``function``, of opposite signs at ``low`` and ``high``, crosses 0."""
    low_sign = function(low) < 0.0
    for _ in range(80):
        middle = (low + high) / 2
        if (function(middle) < 0.0) == low_sign:
            low = middle
        else:
            high = middle
    return (low + high) / 2


def curve_of_a() -> list[tuple[float, float]]:
    """Return the metric at A's future unit hyperbola, in the diagram's coordinates, up to the view's top: its region runs out of the view, open."""
    scale = math.sqrt(g00(A[0]))
    reach = math.acosh((T_RANGE[1] - A[1]) * scale)
    return [
        (A[0] + math.sinh(eta) * scale, A[1] + math.cosh(eta) / scale)
        for eta in (-reach + 2 * reach * index / 160 for index in range(161))
    ]


def curve_of_b_prime() -> list[tuple[float, float]]:
    """Return the reverse metric of B''s past unit curve, in the diagram's coordinates, down to the view's bottom: its region runs out of the view, open."""
    def height(r: float) -> float:
        return B_PRIME[1] - reverse_time_offset(r, B_PRIME[0], 1.0, HORIZON_X) - T_RANGE[0]

    inner = bisect(height, HORIZON_X + 1e-6, B_PRIME[0])
    # Away from the horizon, the curve may leave the view's side first.
    outer = bisect(height, B_PRIME[0], X_RANGE[1]) if height(X_RANGE[1]) < 0.0 else X_RANGE[1]
    return [(r, height(r) + T_RANGE[0]) for r in (inner + (outer - inner) * index / 160 for index in range(161))]


def arrow(start: tuple[float, float], end: tuple[float, float], color, opacity: float, level: int = Level.LINE_SEGMENTS) -> LineSegment:
    """Return a vector from ``start`` to ``end``, with its arrowhead, drawn at ``level``."""
    return LineSegment(*start, *end, color=color, thickness=VECTOR_THICKNESS, arrow_size=ARROW, opacity=opacity, level=level)


def letter(event: tuple[float, float], text: str, color, opacity: float) -> Label:
    """Return an event's letter, right of it on screen, x growing leftward, a little below it."""
    return Label(event[0] - LETTER_GAP, event[1] - LETTER_GAP, text, color=color, opacity=opacity)


def legs_text(each: float, first: str, second: str) -> str:
    """Return the readout of two legs of ``each`` and their sum, the sum being that of the legs as written, so the readout adds up."""
    shown = round(each, DECIMALS)
    return f"$|{first}| + |{second}| = {shown:.{DECIMALS}f} + {shown:.{DECIMALS}f} = {2 * shown:.{DECIMALS}f}$"


def readout(row: int, text: str, color, opacity: float, size: int = LABEL_TEXT_SIZE) -> Label:
    """Return a readout in the view's top left, on ``row``."""
    return Label(X_RANGE[1] - 0.1, T_RANGE[1] - READOUT_ROWS[row], text, color=color, opacity=opacity, text_size=size)


def legend(opacity: float) -> list[Label]:
    """Return the events' coordinates, time first, small and grey, under the readouts."""
    return [
        Label(X_RANGE[1] - 0.1, T_RANGE[1] - row, f"{name}: t = {t:.3f}, r = {r:.3f}", color=MID_GREY, opacity=opacity, text_size=LEGEND_SIZE)
        for row, (name, (r, t)) in zip(LEGEND_ROWS, (("A", A), ("B", B), ("B'", B_PRIME)))
    ]


def build_scene() -> tuple:
    """Build the scene; return the diagram's root, the chain's marks, M's, the two devices, and the two regions."""
    marks = [
        Observer(tag=f"mark_{name}", x=x, t=t, show_observer_position_mark=True, observer_position_mark_color=CHAIN_COLOR)
        for name, (x, t) in (("a", A), ("b", B), ("b_prime", B_PRIME))
    ]
    split = Observer(tag="split", x=M[0], t=M[1], show_observer_position_mark=True, observer_position_mark_color=CHORD_COLOR)
    horizon = Observer(tag="horizon", x=HORIZON_X, show_time_axis=True, time_axis_color=HORIZON_COLOR)
    metric_a = metric_at_a()
    reverse_b_prime = reverse_metric_of_b_prime()
    root = rest_frame_observer(
        show_axis_names=False,
        show_grid=False,
        show_grid_coordinates=False,
        show_labels=True,
        show_line_segments=True,
        sub_observers=[horizon, metric_a, reverse_b_prime, *marks, split],
    )
    # The regions where a leg is longer than one unit, inside each device's
    # curve, behind everything.
    # Each closed along the view's border, through its corner where the
    # curve leaves by the side.
    a_region = region_inside(curve_of_a(), (B[0], (B[1] + T_RANGE[1]) / 2))
    b_outline = curve_of_b_prime()
    if b_outline[-1][1] > T_RANGE[0] + 1e-6:
        b_outline.append((X_RANGE[1], T_RANGE[0]))
    b_region = region_inside(b_outline, (B[0] + 0.3, (B[1] + T_RANGE[0]) / 2))
    for polygon in a_region:
        polygon.fill = A_REGION_FILL
    for polygon in b_region:
        polygon.fill = B_REGION_FILL
    root.polygons = a_region + b_region
    return root, marks, split, metric_a, reverse_b_prime, a_region, b_region


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root, to draw."""
    root, marks, split, metric_a, reverse_b_prime, a_region, b_region = scene
    chain_opacity = CHAIN_OPACITY.at(seconds)
    chord_opacity = CHORD_OPACITY.at(seconds) * CHORD_FADE.at(seconds)
    split_progress = SPLIT_PROGRESS.at(seconds)
    # M, the chord's fair split, fades with the chord, leaving B alone
    # where the regions meet.
    m_opacity = chord_opacity * split_progress

    for mark in marks:
        mark.opacity = chain_opacity
    # B's mark pulses as the regions meet there.
    marks[1].observer_position_mark_size = MARKER_SIZE * (1.0 + MARK_GROWTH * MEET_PULSE.at(seconds))
    split.opacity = m_opacity

    # The two devices and their regions.
    metric_a.opacity = CURVES_OPACITY.at(seconds)
    reverse_b_prime.opacity = CURVES_OPACITY.at(seconds)
    a_opacity, b_opacity = A_REGION_OPACITY.at(seconds), B_REGION_OPACITY.at(seconds)
    for polygon in a_region:
        polygon.opacity = a_opacity
    for polygon in b_region:
        polygon.opacity = b_opacity

    # The chord, one leg until it is split at M, then its two legs, on top
    # of the chain it runs beside; the chain.
    root.line_segments = [
        arrow(A, B_PRIME, CHORD_COLOR, chord_opacity * (1.0 - split_progress), Level.VECTORS),
        arrow(A, M, CHORD_COLOR, chord_opacity * split_progress, Level.VECTORS),
        arrow(M, B_PRIME, CHORD_COLOR, chord_opacity * split_progress, Level.VECTORS),
        arrow(START, A, CHAIN_COLOR, chain_opacity * START_OPACITY),
        arrow(A, B, CHAIN_COLOR, chain_opacity),
        arrow(B, B_PRIME, CHAIN_COLOR, chain_opacity),
    ]

    # The readouts: the chain's, pulsing as no fair path beats it; the
    # chord's, one leg, then two.
    if seconds < SPLIT_START:
        chord_text = f"$|AB'| = {CHORD_ONE_LEG:.{DECIMALS}f}$"
    else:
        chord_text = legs_text(CHORD_LEG, "AM", "MB'")
    chain_size = round(LABEL_TEXT_SIZE * (1.0 + PULSE_GROWTH * NONE_PULSE.at(seconds)))
    root.labels = [
        # The time axis's name left of it on screen, the view's margin right
        # of it being too narrow.
        Label(0.08 + label_width("t [rs]", CHARACTER_WIDTH), T_RANGE[1] - 0.25, TIME_AXIS_NAME),
        Label(X_RANGE[1] - 0.1, 0.25, SPACE_AXIS_NAME),
        # The horizon's name low on its line, clear of the steps and the curves.
        Label(HORIZON_X + 0.08 + label_width(HORIZON_NAME, CHARACTER_WIDTH), 1.0, HORIZON_NAME, color=HORIZON_COLOR),
        letter(A, "A", CHAIN_COLOR, chain_opacity),
        letter(B, "B", CHAIN_COLOR, chain_opacity),
        letter(B_PRIME, "B'", CHAIN_COLOR, chain_opacity),
        Label(M[0] + 0.14 + label_width("M", CHARACTER_WIDTH), M[1] + 0.17, "M", color=CHORD_COLOR, opacity=m_opacity),
        # The regions' conditions, centered where written.
        Label(A_REGION_TEXT_AT[0] + REGION_TEXT_WIDTH / 2, A_REGION_TEXT_AT[1], A_REGION_TEXT, color=STOP_COLOR, opacity=a_opacity, text_size=REGION_TEXT_SIZE),
        Label(B_REGION_TEXT_AT[0] + REGION_TEXT_WIDTH / 2, B_REGION_TEXT_AT[1], B_REGION_TEXT, color=STOP_COLOR, opacity=b_opacity, text_size=REGION_TEXT_SIZE),
        readout(0, legs_text(1.0, "AB", "BB'"), CHAIN_COLOR, chain_opacity, chain_size),
        readout(1, chord_text, CHORD_COLOR, chord_opacity),
        *legend(chain_opacity),
    ]
    return root


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        orientation=ORIENTATION,
        title="Schwarzschild Fair Stop",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
