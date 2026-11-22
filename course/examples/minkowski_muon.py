"""Illustrate the muon's journey: time dilation for the ground, length contraction for the muon, one proper time for both.

A muon is created high in the atmosphere and falls straight down to the
ground at v = 0.6. In the ground's frame, the ground's worldline is the time
axis, and the top of the atmosphere, where the muon is created, stays 3 ly
away. The muon is created at the event B, 3 ly from the origin O on the
ground's line of simultaneity, and reaches the ground at C, at t = 5.

Three sides close the triangle O, B, C, each measured by the metric: the
space distance O-B, 3 ly, along the ground's simultaneity; the ground's
time O-C, 5 yr, along its worldline; and the muon's own time B-C,

    d_tau^2 = d_t^2 - d_x^2 = 5^2 - 3^2 = 4^2,

4 yr: a Minkowski Pythagoras. For the ground, the muon's clock runs slow,
4 years against 5: time dilation.

The muon has its own simultaneity. Its line through B, of slope -v in the
ground's frame, meets the ground's worldline not at O but at D, at
t = v * 3 = 1.8. Measured by the metric, B-D is

    d_sigma^2 = 3^2 - 1.8^2 = 2.4^2,

2.4 ly: in the muon's frame, the atmosphere is only 2.4 ly thick, 3 divided
by the Lorentz factor 1.25. That is length contraction. Boosted into the
muon's frame, the muon stands still, B-D lies horizontal, and the ground
comes up at 0.6 from 2.4 ly away: it arrives after 2.4 / 0.6 = 4 years of
the muon's time, the same proper time as before. From D to C, the ground's
clock runs only 1.8 years less, 3.2: for the muon, the ground's clock is the
slow one. The two frames tell two stories, time dilation and length
contraction; the muon's proper time, measured by the metric along its
worldline, is the one fact they share.

The numbers are a scaled illustration: real muons fall at about 0.995 of
the speed of light, from some 15 km, and live about 2.2 microseconds of
their own time.

The diagram shows no square grid: the metric takes its place, in the
series' colors -- its light cone, red space hyperbolas and blue time
hyperbolas -- its center marked with a cross. Centered on the origin, it shows B
on its space hyperbola 3 and C on its time hyperbola 5. As the muon's clock
is measured, it glides to B, where C lies on its time hyperbola 4, and
follows B through the boost, C staying on that hyperbola: 4 years in both
frames.

The animation follows the narration, one step at a time: the metric alone,
then the ground's worldline, gold; then the muon's worldline, purple, from B to C. In the
ground's view: the height O-B in red, the ground's time O-C and the muon's
time B-C in blue, each with its distance. Then the muon's line of
simultaneity through B, purple and light, and its meeting with the ground,
D; and B-D in red, with its distance. The scene is then boosted into the
muon's frame: the ground's view dims, and the ground's time from D to C
appears, with the ground's time before it, from O to D: 1.8 + 3.2 = 5,
the ground's clock started at D for the muon and at O for the ground. The
metric fades out, leaving the triangle with its distances.
To close, the muon's time B-C pulses: 4 years in both views.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

from spacetime_lab import (
    DIMMED_OPACITY,
    FADE_SECONDS,
    AnimationRenderer,
    Keyframes,
    Observer,
    minkowski_metric_observer,
    event_marker,
    fade_in,
    fade_out,
    frame_count,
    pulse,
    rest_frame_observer,
    smoothstep,
)
from spacetime_lab.geometry import (
    BLACK,
    BLUE,
    GOLD,
    LABEL_HEIGHT,
    PURPLE,
    RED,
    WORLDLINE_THICKNESS,
    Label,
    LineSegment,
    label_width,
    tinted,
    with_opacity,
)
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30

# The muon's speed, toward the ground, and where it is created: a 3-4-5
# triangle, with every distance a simple number.
SPEED = 0.6
HEIGHT = 3.0
GAMMA = 1.0 / math.sqrt(1.0 - SPEED**2)
RAPIDITY = math.atanh(SPEED)
# The events, in the ground's frame: the origin O, on the ground, the
# muon's creation B, its arrival C, and D, where the muon's line of
# simultaneity through B meets the ground.
O = (0.0, 0.0)
B = (HEIGHT, 0.0)
C = (0.0, HEIGHT / SPEED)
D = (0.0, SPEED * HEIGHT)

# The real muon, for the closing, where the distances are written with its
# values on the same sketch, not to scale: created some 15 km up by cosmic
# rays, it falls at 0.995 of the speed of light. With time in microseconds
# and c = 1, space is in light-microseconds: c * 1 us = 0.3 km.
REAL_SPEED = 0.995
REAL_HEIGHT_KM = 15.0
KM_PER_LIGHT_MICROSECOND = 0.299792458
REAL_GAMMA = 1.0 / math.sqrt(1.0 - REAL_SPEED**2)
REAL_HEIGHT = REAL_HEIGHT_KM / KM_PER_LIGHT_MICROSECOND
REAL_GROUND_TIME = REAL_HEIGHT / REAL_SPEED
REAL_D = REAL_SPEED * REAL_HEIGHT
REAL_TEXTS = {
    "height": rf"$|AB| = {REAL_HEIGHT_KM:g}$ km",
    "ground_time": rf"$|AC| = {REAL_GROUND_TIME:.1f}\ \mu$s",
    "muon_time": rf"$|BC| = {REAL_GROUND_TIME / REAL_GAMMA:.1f}\ \mu$s",
    "contracted": rf"$|BD| = {REAL_HEIGHT_KM / REAL_GAMMA:.1f}$ km",
    "ground_clock": rf"$|DC| = {REAL_GROUND_TIME - REAL_D:.1f}\ \mu$s",
    "ground_before": rf"$|AD| = {REAL_D:.1f}\ \mu$s",
}
CAPTION = "Muon: real values, not to scale"

# The view: square, holding the triangle in the ground's frame and in the
# muon's, where C rises to t = 6.25.
X_RANGE = (-1.5, 6.0)
T_RANGE = (-0.5, 7.0)
LABEL_CHARACTER_WIDTH = 0.12

# The metric, in place of the square grid, in the series' colors, as on
# slides 3.07 and 3.08 -- its light cone, its red space hyperbolas and its
# blue time hyperbolas, each with its distance in place of the axes'
# values -- its center marked with a cross: first on the origin, where B lies on its space hyperbola 3
# and C on its time hyperbola 5; then, as the muon's clock is measured, it
# glides over MOVE_SECONDS to B, where C lies on its time hyperbola 4, and
# follows B as the scene is boosted, C staying on that hyperbola. Its
# hyperbolas run past the view's border wherever it is centered.
METRIC_DISTANCES = range(1, 7)
METRIC_EXTENT = 9.0
MOVE_SECONDS = 2.0

# The observers' colors, per the series' worldlines: the ground gold; the
# muon purple, its line of simultaneity a lighter purple. Distances follow the series' colors:
# space red, time blue.
GROUND_COLOR = GOLD
MUON_COLOR = PURPLE
LIGHTER = 0.55
SPACE_COLOR = RED
TIME_COLOR = BLUE
# The sides are a little bolder than the worldlines, so they stand out on
# them; the muon's time swells further when it pulses.
SIDE_THICKNESS = 4
PULSE_GROWTH = 1.0
# The rest frame's axes, thinner than the worldlines drawn over them.
AXIS_THICKNESS = 2
# How far a distance sits clear of its side, in coordinate units.
LABEL_GAP = 0.15

# The timeline, in seconds, following the narration: each step is followed
# by a WAIT_SECONDS pause, every fade takes FADE_SECONDS, and the boost
# BOOST_SECONDS, eased.
WAIT_SECONDS = 4.0
BOOST_SECONDS = 4.0
EMPTY_GRID_SECONDS = 2.0
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice.
GROUND_START = beat("ground", EMPTY_GRID_SECONDS, earliest=FADE_SECONDS)
MUON_START = beat("muon", GROUND_START + FADE_SECONDS + WAIT_SECONDS, earliest=GROUND_START + FADE_SECONDS)
HEIGHT_START = beat("height", MUON_START + FADE_SECONDS + WAIT_SECONDS, earliest=MUON_START + FADE_SECONDS)
GROUND_TIME_START = beat("ground_time", HEIGHT_START + FADE_SECONDS + WAIT_SECONDS, earliest=HEIGHT_START + FADE_SECONDS)
MUON_TIME_START = beat("muon_time", GROUND_TIME_START + FADE_SECONDS + WAIT_SECONDS, earliest=GROUND_TIME_START + FADE_SECONDS)
SIMULTANEITY_START = beat("simultaneity", MUON_TIME_START + MOVE_SECONDS + WAIT_SECONDS, earliest=MUON_TIME_START + MOVE_SECONDS)
CONTRACTED_START = beat("contracted", SIMULTANEITY_START + FADE_SECONDS + WAIT_SECONDS, earliest=SIMULTANEITY_START + FADE_SECONDS)
MUON_VIEW_START = beat("muon_view", CONTRACTED_START + FADE_SECONDS + WAIT_SECONDS, earliest=CONTRACTED_START + FADE_SECONDS)
GROUND_CLOCK_START = beat("ground_clock", MUON_VIEW_START + BOOST_SECONDS + WAIT_SECONDS, earliest=MUON_VIEW_START + BOOST_SECONDS)
INVARIANT_START = beat("invariant", GROUND_CLOCK_START + FADE_SECONDS + WAIT_SECONDS, earliest=GROUND_CLOCK_START + FADE_SECONDS)
# The closing: the same sketch, with the real muon's values.
REAL_START = beat("real_values", INVARIANT_START + 2.0 + WAIT_SECONDS, earliest=INVARIANT_START + 2.0)
END = ending(REAL_START + FADE_SECONDS + 2.0 * WAIT_SECONDS, earliest=REAL_START + FADE_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)

GROUND_OPACITY = fade_in(GROUND_START)
# The event A, where A is as B starts, named with A's worldline, as the
# narration names A; it dims with the rest of A's view.
EVENT_A_OPACITY = (
    fade_in(GROUND_START)
    .hold(MUON_VIEW_START - GROUND_START - FADE_SECONDS)
    .to(DIMMED_OPACITY, FADE_SECONDS, ease=smoothstep)
    .hold(REAL_START - MUON_VIEW_START)
    .to(1.0, FADE_SECONDS, ease=smoothstep)
)
MUON_OPACITY = fade_in(MUON_START)
# The ground's view dims as the scene is boosted into the muon's.
# The height comes back bright with the real values: the atmosphere's 15 km.
HEIGHT_OPACITY = (
    fade_in(HEIGHT_START)
    .hold(MUON_VIEW_START - HEIGHT_START - FADE_SECONDS)
    .to(DIMMED_OPACITY, FADE_SECONDS, ease=smoothstep)
    .hold(REAL_START - MUON_VIEW_START)
    .to(1.0, FADE_SECONDS, ease=smoothstep)
)
# So does the ground's time, the fall's 50 microseconds, its label at
# least: its side lies under A-D and D-C.
GROUND_TIME_OPACITY = (
    fade_in(GROUND_TIME_START)
    .hold(MUON_VIEW_START - GROUND_TIME_START - FADE_SECONDS)
    .to(DIMMED_OPACITY, FADE_SECONDS, ease=smoothstep)
    .hold(REAL_START - MUON_VIEW_START)
    .to(1.0, FADE_SECONDS, ease=smoothstep)
)
# Its two sides dim to an opaque pale tint of their color, not to a partial
# opacity: A's time lies on A's gold worldline, and a transparent blue over
# gold turns brown.
GROUND_VIEW_DIM = Keyframes(0.0).hold(MUON_VIEW_START - FADE_SECONDS).to(1.0, FADE_SECONDS, ease=smoothstep)
HEIGHT_DIM = (
    Keyframes(0.0)
    .hold(MUON_VIEW_START - FADE_SECONDS)
    .to(1.0, FADE_SECONDS, ease=smoothstep)
    .hold(REAL_START - MUON_VIEW_START)
    .to(0.0, FADE_SECONDS, ease=smoothstep)
)
DIMMED_SIDES = {"height": (fade_in(HEIGHT_START), HEIGHT_DIM), "ground_time": (fade_in(GROUND_TIME_START), GROUND_VIEW_DIM)}
MUON_TIME_OPACITY = fade_in(MUON_TIME_START)
SIMULTANEITY_OPACITY = fade_in(SIMULTANEITY_START)
CONTRACTED_OPACITY = fade_in(CONTRACTED_START)
GROUND_CLOCK_OPACITY = fade_in(GROUND_CLOCK_START)
MUON_TIME_PULSE = pulse(INVARIANT_START)
# The real values cross-fade in, and the axes' names, in light-years, give
# way to the caption.
REAL_OPACITY = fade_in(REAL_START)
# The metric's center, in the ground's frame: the origin, then B.
METRIC_CENTER = Keyframes(O).hold(MUON_TIME_START).to(B, MOVE_SECONDS, ease=smoothstep)
# Once the muon's view is read, the metric fades out, leaving the triangle
# with its distances.
METRIC_OPACITY = fade_out(GROUND_CLOCK_START)
# The scene's boost into the muon's frame: +RAPIDITY sets its worldline,
# moving at -SPEED, upright.
FRAME_BOOST = Keyframes(0.0).hold(MUON_VIEW_START).to(RAPIDITY, BOOST_SECONDS, ease=smoothstep)


def lighter(color: list[int], amount: float = LIGHTER) -> list[int]:
    """Return ``color`` mixed ``amount`` (0..1) of the way to white."""
    return [round(c + (255 - c) * amount) for c in color[:3]]


def metric_observer() -> Observer:
    """Return the metric, to be centered on an event: its light cone, its hyperbolas and their distances, behind everything, and a cross at its center."""
    return minkowski_metric_observer("metric", METRIC_DISTANCES, METRIC_EXTENT, show_values=True)


def boosted(point: tuple[float, float], rapidity: float) -> tuple[float, float]:
    """Return where ``point``, in the ground's frame, lies on screen when the scene is boosted by ``rapidity``."""
    x, t = point
    return math.cosh(rapidity) * x + math.sinh(rapidity) * t, math.sinh(rapidity) * x + math.cosh(rapidity) * t


def side(start: tuple[float, float], end: tuple[float, float], color: list[int]) -> LineSegment:
    """Return a side of the triangle, in the ground's frame, hidden until shown."""
    return LineSegment(*start, *end, color=color, thickness=SIDE_THICKNESS, opacity=0.0)


def simultaneity_line() -> LineSegment:
    """Return the muon's line of simultaneity through B, in the ground's frame, across the view in either frame."""
    reach = 12.0
    x, t = B
    return LineSegment(x - reach, t + SPEED * reach, x + reach, t - SPEED * reach, color=lighter(MUON_COLOR), thickness=2, opacity=0.0)


# The triangle's sides, and where their distances are written: each beside
# its middle, away from the triangle O, B, C (and D) as it is on screen.
# Each is named by its ends, as the narration names them, |DC| for the
# distance from D to C, measured with the metric: time in yr, space in ly,
# so the kind of distance shows without tau or sigma. The event at O is A,
# the observer at rest there.
SIDES = {
    "height": (O, B, SPACE_COLOR, rf"$|AB| = {HEIGHT:g}$ ly"),
    "ground_time": (O, C, TIME_COLOR, rf"$|AC| = {C[1]:g}$ yr"),
    "muon_time": (B, C, TIME_COLOR, rf"$|BC| = {C[1] / GAMMA:g}$ yr"),
    "contracted": (B, D, SPACE_COLOR, rf"$|BD| = {HEIGHT / GAMMA:g}$ ly"),
    "ground_clock": (D, C, TIME_COLOR, rf"$|DC| = {C[1] - D[1]:g}$ yr"),
    "ground_before": (O, D, TIME_COLOR, rf"$|AD| = {D[1]:g}$ yr"),
}
# The events' letters, on screen beside their dots, whatever the view: the
# offset of each letter's top-left corner from its event, in the view's
# units, away from the triangle.
LETTERS = {"O": ("A", (-0.45, -0.1)), "B": ("B", (0.2, -0.1)), "C": ("C", (-0.4, 0.35)), "D": ("D", (-0.45, 0.4))}
OPACITIES = {
    "height": HEIGHT_OPACITY,
    "ground_time": GROUND_TIME_OPACITY,
    "muon_time": MUON_TIME_OPACITY,
    "contracted": CONTRACTED_OPACITY,
    "ground_clock": GROUND_CLOCK_OPACITY,
    "ground_before": GROUND_CLOCK_OPACITY,
}
# Which side of its line each distance sits on, in the ground's frame: away
# from the triangle's inside, the ground's two times on the left of the
# ground's worldline, outside every triangle. Carried by the boost, it picks
# the side on screen.
SIDE_AWAY = {
    "height": (0.0, -1.0),
    "ground_time": (-1.0, 0.0),
    "muon_time": (1.0, 0.6),
    "contracted": (-0.6, 1.0),
    "ground_clock": (-1.0, 0.0),
    "ground_before": (-1.0, 0.0),
}


def shown_text(text: str) -> str:
    """Return ``text`` as it reads on screen, each math command as one letter, to size it."""
    return re.sub(r"\\[a-z]+", "x", text).replace("$", "")


def distance_label(name: str, rapidity: float, opacity: float, text: str | None = None) -> Label:
    """Return a side's distance, or ``text`` in its place, beside the middle of the side as it is on screen, LABEL_GAP clear of it, on its own side."""
    start, end, color, own_text = SIDES[name]
    text = own_text if text is None else text
    (x0, t0), (x1, t1) = boosted(start, rapidity), boosted(end, rapidity)
    length = math.hypot(x1 - x0, t1 - t0)
    normal_x, normal_t = (t0 - t1) / length, (x1 - x0) / length
    side_x, side_t = boosted(SIDE_AWAY[name], rapidity)
    if normal_x * side_x + normal_t * side_t < 0.0:
        normal_x, normal_t = -normal_x, -normal_t
    width, height = label_width(shown_text(text), LABEL_CHARACTER_WIDTH), LABEL_HEIGHT
    # The text's center, far enough along the normal for its box to clear
    # the side by LABEL_GAP.
    reach = LABEL_GAP + (width * abs(normal_x) + height * abs(normal_t)) / 2.0
    center_x, center_t = (x0 + x1) / 2.0 + reach * normal_x, (t0 + t1) / 2.0 + reach * normal_t
    return Label(center_x - width / 2.0, center_t + height / 2.0, text, color=color, opacity=opacity)


def build_scene() -> tuple:
    """Build the scene; return the rest frame, the ground's frame, the metric, the muon's worldline, its line of simultaneity, the sides and the events."""
    muon = LineSegment(*B, *C, color=MUON_COLOR, thickness=WORLDLINE_THICKNESS, opacity=0.0)
    line = simultaneity_line()
    sides = {name: side(start, end, color) for name, (start, end, color, _) in SIDES.items()}
    # The events' dots; their letters are written on screen (see LETTERS).
    events = {name: event_marker(f"event_{name.lower()}", *point, color=BLACK) for name, point in (("O", O), ("B", B), ("C", C), ("D", D))}
    # The ground's frame, with the ground's worldline as its time axis: the
    # whole scene is drawn in it, so boosting it carries everything.
    ground = Observer(
        tag="ground",
        show_time_axis=True,
        time_axis_color=GROUND_COLOR,
        line_segments=[line, muon, *sides.values()],
        show_line_segments=True,
        sub_observers=list(events.values()),
    )
    # In the rest frame, so it keeps its shape as it follows its center.
    metric = metric_observer()
    rest_frame = rest_frame_observer(
        time_axis_name="t [yr]",
        spatial_axis_name="x [ly]",
        # The metric carries the distances, so neither the grid nor the
        # axes' values are shown.
        show_grid=False,
        show_grid_coordinates=False,
        # Thinner than the worldlines, so A's gold worldline, lying on the
        # time axis in A's view, covers it, edges included: a black fringe
        # would darken the gold.
        time_axis_thickness=AXIS_THICKNESS,
        spatial_axis_thickness=AXIS_THICKNESS,
        sub_observers=[metric, ground],
    )
    return rest_frame, ground, metric, muon, line, sides, events


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    rest_frame, ground, metric, muon, line, sides, events = scene
    rapidity = FRAME_BOOST.at(seconds)
    ground.set_hyperbolic_transform(rapidity)
    metric.set_pos(*boosted(METRIC_CENTER.at(seconds), rapidity))
    metric.opacity = METRIC_OPACITY.at(seconds)
    ground.opacity = GROUND_OPACITY.at(seconds)
    muon.opacity = MUON_OPACITY.at(seconds)
    line.opacity = SIMULTANEITY_OPACITY.at(seconds)
    for name in ("B", "C"):
        events[name].opacity = muon.opacity
    events["O"].opacity = EVENT_A_OPACITY.at(seconds)
    events["D"].opacity = line.opacity
    for name, segment in sides.items():
        if name in DIMMED_SIDES:
            shown, dim = DIMMED_SIDES[name]
            segment.opacity = shown.at(seconds)
            segment.color = tinted(SIDES[name][2], (1.0 - DIMMED_OPACITY) * dim.at(seconds))
        else:
            segment.opacity = OPACITIES[name].at(seconds)
    sides["muon_time"].thickness = SIDE_THICKNESS * (1.0 + PULSE_GROWTH * MUON_TIME_PULSE.at(seconds))
    real = REAL_OPACITY.at(seconds)
    rest_frame.labels = [
        label
        for name in SIDES
        for label in (
            distance_label(name, rapidity, OPACITIES[name].at(seconds) * (1.0 - real)),
            distance_label(name, rapidity, OPACITIES[name].at(seconds) * real, REAL_TEXTS[name]),
        )
    ] + [
        Label(*(a + b for a, b in zip(boosted(point, rapidity), LETTERS[name][1])), LETTERS[name][0], color=BLACK, opacity=events[name].opacity)
        for name, point in (("O", O), ("B", B), ("C", C), ("D", D))
    ] + [
        # Where the space axis's name was, at the view's lower right, clear
        # of the axes.
        Label(X_RANGE[1] - 0.15 - label_width(CAPTION, LABEL_CHARACTER_WIDTH), -0.15, CAPTION, color=BLACK, opacity=real)
    ]
    rest_frame.axis_names_color = with_opacity(BLACK, 1.0 - real)
    return rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        title="Minkowski Muon",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
