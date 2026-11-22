"""Proper time, proper distance and B's frame: the spacetime velocity vector.

Observer A at rest on the time axis, observer B moving at v_B = 3 km/h, the
two meeting at the origin O. Sheared upright, as on slide 2.03, B stands
still, and the grid is B's: B's own clock and ruler. One hour later on B's
clock, B is at the event E_tau: E_tau(x_B, t_B) = (0, 1 h), where B is; the
vector tau goes from O to it, straight up, one square tall. The event
E_sigma is one kilometer away, at t = 0, and the vector sigma goes from O
to it: ||tau|| = t_B = 1 h and ||sigma|| = x_B = 1 km. They are B's basis
vectors, and B's grid, in purple, is the square one; they give proper time
and proper distance, on B's own clock and ruler.

Sheared back to A's view, B's grid leans with B, and E_tau slides along
the line t = 1, where A reads it: E_tau(x_A, t_A) = (3 km, 1 h). Tau looks
longer on the diagram, but it is still one hour on B's clock, its length
written beside it; sigma, on the line t = 0, stays where it was. Tau lies
along B's worldline, tangent to it: it is called B's spacetime velocity
vector, [Delta t, Delta x] = [1, v_B], the vector slide 1.04 drew without
saying why Delta t had to be 1. Every observer's has length 1: all
observers move with velocity 1 in spacetime.

The view and colors are slide 2.02's, from ``galilean_event_a``, and so are
the guides and coordinates E_tau is read with, A gold and B purple; and
from this slide on, the series' colors apply to time and space: tau blue,
sigma red. Every label with math is typeset in the labels' font, by LaTeX
(see ``spacetime_lab.latex_text``).

The animation follows the narration, one step at a time, with a pause after
each. The diagram fades in, with A, B and B's velocity. Later, the shear,
setting B upright as A dims; E_tau, with its guides and coordinates in B's
grid, which pulse; tau, from O; E_sigma, which pulses; sigma; the vectors'
lengths; B's grid; the shear back, as B's reading fades; E_tau's reading
in A's grid, which pulses; tau's length, pulsing, as tau looks longer;
tau, pulsing, tangent to B's worldline; and a hold for the closing
narration.
"""

from __future__ import annotations

import math
from pathlib import Path

import galilean_event_a as event

from spacetime_lab import (
    DIMMED_OPACITY,
    FADE_SECONDS,
    PULSE_SECONDS,
    AnimationRenderer,
    Keyframes,
    Level,
    Observer,
    event_marker,
    fade_in,
    frame_count,
    pulse,
    rest_frame_observer,
    smoothstep,
)
from spacetime_lab.geometry import ARROW_SIZE, BLUE, MARKER_SIZE, RED, VECTOR_THICKNESS, Label, LineSegment
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = event.FRAME_RATE
# The view, for this animation and for any slide showing it: slide 2.02's.
X_RANGE = event.X_RANGE
T_RANGE = event.T_RANGE

# B's speed, in km/h; the event E_tau on B's worldline, one hour on B's
# clock, in A's coordinates and in B's; and the event E_sigma, one kilometer
# away on B's ruler, at t = 0.
SPEED = 3.0
EVENT_TAU_A = (SPEED * 1.0, 1.0)
EVENT_TAU_B = (EVENT_TAU_A[0] - SPEED * EVENT_TAU_A[1], EVENT_TAU_A[1])
EVENT_SIGMA = (1.0, 0.0)
# The series' colors, from this slide on: time blue, space red.
TIME_COLOR = BLUE
SPACE_COLOR = RED
# B's grid, as on slide 2.03: B's purple, light and a little thick.
B_GRID_COLOR = [*event.B_COLOR, 100]
B_GRID_THICKNESS = 2
# How the events' dots swell, tau thickens and tau's length swells as they
# pulse.
EVENT_PULSE_SWELLING = 0.8
VECTOR_PULSE_THICKENING = 1.0
NORM_PULSE_GROWTH = 0.2
# The size, in pixels, of the events' and vectors' names and lengths: the
# coordinates' size, as the narration reads them alike.
NAME_SIZE = event.COORDINATE_SIZE
# Where the names and lengths are written: B's name beside its worldline,
# within the view; O left of the origin, below the x axis; E_tau's name
# above right of it, clear of its guides, and in B's grid clear of the time
# axis's numbers; E_sigma's below right of it, below the x axis; tau's name
# left of its middle, its length above its tip, ending left of it, both
# following the tip as it shears; sigma's name above it, its length below
# the x axis, low enough to leave room for x_B, at the origin once B is
# upright.
B_NAME_T = 1.5
ORIGIN_NAME_POSITION = (-0.12, 0.0)
EVENT_TAU_NAME_OFFSET_A = (0.2, 0.15)
EVENT_TAU_NAME_OFFSET_B = (0.55, 0.0)
EVENT_SIGMA_NAME_OFFSET = (0.08, 0.0)
TAU_NAME_OFFSET = (-0.15, 0.3)
TAU_NORM_OFFSET = (-0.2, 0.9)
SIGMA_NAME_POSITION = (0.4, 0.55)
SIGMA_NORM_POSITION = (0.3, -0.6)
# How much further left of B's time axis t_B is written than A's t_A, clear
# of E_tau's dot and tau's tip there.
B_TIME_COORDINATE_SHIFT = 0.25

# The shear that sets B upright: its angle, whose tangent is B's speed.
ALPHA = math.atan(SPEED)
SHEAR_SECONDS = 6.0
# The shear back is quicker: the narration reads E_tau in A's grid right after.
BACK_SHEAR_SECONDS = 2.5

# The timeline, in seconds, following the narration; each step is followed by
# a pause for it. The diagram fades in, with the slide's transformation;
# the shear, over SHEAR_SECONDS, setting B upright; E_tau, read off B's
# grid, then its reading pulses; tau, from O; E_sigma, pulsing; sigma; the
# vectors' lengths; B's grid; proper time and distance; the shear back, as
# B's reading fades; E_tau read off A's grid, then its reading pulses;
# tau's length pulses, as tau looks longer; tau tangent to B's worldline,
# pulsing; tau, the spacetime velocity vector; and every observer's.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice. The readings of E_tau pulse a moment after they appear,
# on no cue of their own.
DIAGRAM_START = 0.5
SHEAR_START = beat("shear", DIAGRAM_START + FADE_SECONDS + 6.0, earliest=DIAGRAM_START + FADE_SECONDS)
EVENT_TAU_START = beat("event_tau", SHEAR_START + SHEAR_SECONDS + 3.0, earliest=SHEAR_START + SHEAR_SECONDS)
B_PULSE_START = EVENT_TAU_START + FADE_SECONDS + 1.0
TAU_START = beat("tau", B_PULSE_START + PULSE_SECONDS + 4.0, earliest=B_PULSE_START + PULSE_SECONDS)
EVENT_SIGMA_START = beat("event_sigma", TAU_START + FADE_SECONDS + 4.0, earliest=TAU_START + FADE_SECONDS)
SIGMA_START = beat("sigma", EVENT_SIGMA_START + FADE_SECONDS + PULSE_SECONDS + 2.0, earliest=EVENT_SIGMA_START + FADE_SECONDS + PULSE_SECONDS)
NORMS_START = beat("norms", SIGMA_START + FADE_SECONDS + 4.0, earliest=SIGMA_START + FADE_SECONDS)
FRAME_START = beat("frame", NORMS_START + FADE_SECONDS + 4.0, earliest=NORMS_START + FADE_SECONDS)
PROPER_START = beat("proper", FRAME_START + FADE_SECONDS + 4.0, earliest=FRAME_START + FADE_SECONDS)
BACK_START = beat("back", PROPER_START + 4.0, earliest=PROPER_START)
A_READING_START = beat("a_reading", BACK_START + BACK_SHEAR_SECONDS + 1.0, earliest=BACK_START + BACK_SHEAR_SECONDS)
A_PULSE_START = A_READING_START + FADE_SECONDS
LONGER_START = beat("longer", A_PULSE_START + PULSE_SECONDS + 4.0, earliest=A_PULSE_START + PULSE_SECONDS)
TANGENT_START = beat("tangent", LONGER_START + PULSE_SECONDS + 3.0, earliest=LONGER_START + PULSE_SECONDS)
VELOCITY_START = beat("velocity", TANGENT_START + PULSE_SECONDS + 3.0, earliest=TANGENT_START + PULSE_SECONDS)
ALL_START = beat("all", VELOCITY_START + FADE_SECONDS + 5.0, earliest=VELOCITY_START + FADE_SECONDS)
END = ending(ALL_START + FADE_SECONDS + 8.0, earliest=ALL_START + FADE_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)

DIAGRAM_OPACITY = fade_in(DIAGRAM_START)
EVENT_TAU_OPACITY = fade_in(EVENT_TAU_START)
TAU_OPACITY = fade_in(TAU_START)
EVENT_SIGMA_OPACITY = fade_in(EVENT_SIGMA_START)
SIGMA_OPACITY = fade_in(SIGMA_START)
NORMS_OPACITY = fade_in(NORMS_START)
B_GRID_OPACITY = fade_in(FRAME_START)
# E_tau's reading in B's grid, with E_tau, until the shear back, pulsing as
# the narration reads it; in A's grid once sheared back, pulsing too.
B_READING_OPACITY = Keyframes(0.0).hold(EVENT_TAU_START).to(1.0, FADE_SECONDS, ease=smoothstep).hold(BACK_START - EVENT_TAU_START - FADE_SECONDS).to(0.0, FADE_SECONDS, ease=smoothstep)
A_READING_OPACITY = fade_in(A_READING_START)
B_READING_PULSE = pulse(B_PULSE_START)
A_READING_PULSE = pulse(A_PULSE_START)
# Tau's length, still one hour, pulses as tau looks longer.
TAU_NORM_PULSE = pulse(LONGER_START)
EVENT_SIGMA_PULSE = pulse(EVENT_SIGMA_START + FADE_SECONDS)
TAU_PULSE = pulse(TANGENT_START)
# A matters less while B stands upright: A's worldline, laid nearly flat by
# the shear across sigma's length, dims for that while.
A_OPACITY = (
    Keyframes(1.0)
    .hold(SHEAR_START)
    .to(DIMMED_OPACITY, FADE_SECONDS, ease=smoothstep)
    .hold(BACK_START - SHEAR_START - FADE_SECONDS)
    .to(1.0, BACK_SHEAR_SECONDS, ease=smoothstep)
)
# The shear's angle: from 0 to alpha, and back.
SHEAR = (
    Keyframes(0.0)
    .hold(SHEAR_START)
    .to(ALPHA, SHEAR_SECONDS, ease=smoothstep)
    .hold(BACK_START - SHEAR_START - SHEAR_SECONDS)
    .to(0.0, BACK_SHEAR_SECONDS, ease=smoothstep)
)


def vector(tip: tuple[float, float], color, opacity: float, thickness: float = VECTOR_THICKNESS) -> LineSegment:
    """Return the vector from the origin to ``tip``."""
    return LineSegment(0.0, 0.0, *tip, color=color, thickness=thickness, arrow_size=ARROW_SIZE, level=Level.VECTORS, opacity=opacity)


def name(
    x: float, t: float, text: str, opacity: float, color=event.EVENT_COLOR, align_right: bool = False, emphasis: float = 0.0,
) -> Label:
    """Return the label ``text``, with math, at (x, t), at NAME_SIZE, swelling with ``emphasis`` (0..1)."""
    size = NAME_SIZE * (1.0 + NORM_PULSE_GROWTH * emphasis)
    return Label(x, t, text, text_size=size, color=color, opacity=opacity, align_right=align_right)


def reading(
    observer: str, coordinates: tuple[float, float], offset: tuple[float, float], opacity: float, emphasis: float, t_shift: float = 0.0,
) -> tuple[list, list]:
    """Return E_tau as ``observer``, "a" or "b", reads it off its grid, at ``coordinates``: its guides, and its name and coordinates, pulsing with ``emphasis`` (0..1), t's coordinate ``t_shift`` further left."""
    guides = event.guides(*coordinates, emphasis, emphasis)
    x, t = coordinates
    x_coordinate, t_coordinate = event.coordinates(observer, x, t, emphasis, emphasis)
    t_coordinate.x -= t_shift
    letter = observer.upper()
    labels = [x_coordinate, t_coordinate, name(x + offset[0], t + offset[1], rf"$E_\tau(x_{letter}, t_{letter})$", 1.0)]
    for item in guides + labels:
        item.opacity = opacity
    return guides, labels


def build_scene() -> tuple:
    """Build the scene; return the fixed rest frame, with the grid; A's frame, holding what shears; B's frame, within A's, with B's grid and B's reading of E_tau; and the events' markers."""
    grid_coordinates = Observer(tag="grid_coordinates", show_grid_coordinates=True)
    tau_marker = event_marker("event_tau", *EVENT_TAU_A, color=event.EVENT_COLOR)
    sigma_marker = event_marker("event_sigma", *EVENT_SIGMA, color=event.EVENT_COLOR)
    # B's frame, in A's: sheared by alpha, so that its grid is square once
    # A's frame is sheared by -alpha, and leans with B's worldline otherwise.
    b_frame = Observer(tag="b_frame", show_grid=True, grid_color=B_GRID_COLOR, grid_thickness=B_GRID_THICKNESS, show_line_segments=True)
    b_frame.set_shear_transform(ALPHA)
    a_frame = Observer(
        tag="a_frame", show_time_axis=True, time_axis_color=event.A_COLOR, show_line_segments=True, sub_observers=[b_frame, tau_marker],
    )
    rest_frame = rest_frame_observer(show_grid_coordinates=False, show_axis_names=False, show_line_segments=True, sub_observers=[grid_coordinates, a_frame, sigma_marker])
    return rest_frame, a_frame, b_frame, tau_marker, sigma_marker


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    rest_frame, a_frame, b_frame, tau_marker, sigma_marker = scene
    rest_frame.opacity = DIAGRAM_OPACITY.at(seconds)

    # The events, swelling as they pulse: E_tau with either reading, E_sigma
    # on its own.
    a_emphasis, b_emphasis = A_READING_PULSE.at(seconds), B_READING_PULSE.at(seconds)
    tau_marker.opacity = EVENT_TAU_OPACITY.at(seconds)
    tau_marker.observer_position_mark_size = MARKER_SIZE * (1.0 + EVENT_PULSE_SWELLING * max(a_emphasis, b_emphasis))
    event_sigma_opacity = EVENT_SIGMA_OPACITY.at(seconds)
    sigma_marker.opacity = event_sigma_opacity
    sigma_marker.observer_position_mark_size = MARKER_SIZE * (1.0 + EVENT_PULSE_SWELLING * EVENT_SIGMA_PULSE.at(seconds))

    # What shears, in A's frame: A's worldline, its time axis; B's, over the
    # whole time range, as upright it spans the view's height; E_tau, and
    # A's reading of it; the worldlines' names; and B's velocity.
    shear = SHEAR.at(seconds)
    a_frame.set_shear_transform(-shear)
    a_opacity = A_OPACITY.at(seconds)
    a_frame.time_axis_color = [*event.A_COLOR, 255 * a_opacity]
    a_guides, a_labels = reading("a", EVENT_TAU_A, EVENT_TAU_NAME_OFFSET_A, A_READING_OPACITY.at(seconds), a_emphasis)
    a_frame.line_segments = [LineSegment(SPEED * T_RANGE[0], T_RANGE[0], SPEED * T_RANGE[1], T_RANGE[1], color=event.B_COLOR)] + a_guides
    a_frame.labels = [
        Label(0.15, event.NAME_T + 0.3, "A", color=event.A_COLOR, opacity=a_opacity),
        Label(*event.beside(SPEED, B_NAME_T, "B"), "B", color=event.B_COLOR),
    ] + a_labels

    # B's frame: B's reading of E_tau, once B is upright; and B's grid, once
    # drawn, square while B is upright, leaning with B after.
    b_guides, b_labels = reading("b", EVENT_TAU_B, EVENT_TAU_NAME_OFFSET_B, B_READING_OPACITY.at(seconds), b_emphasis, B_TIME_COORDINATE_SHIFT)
    b_frame.line_segments = b_guides
    b_frame.labels = b_labels
    grid_opacity = B_GRID_OPACITY.at(seconds)
    b_frame.show_grid = grid_opacity > 0.0
    b_frame.grid_color = [*event.B_COLOR, B_GRID_COLOR[3] * grid_opacity]

    # Tau, from O to E_tau wherever the shear takes it, drawn here rather
    # than in A's frame, so that its arrowhead is not sheared, with its name
    # beside its middle and, later, its length above its tip; sigma, on the
    # x axis, which the shear leaves where it is, with its name above it and
    # its length below it; O; and E_sigma's name.
    tau_opacity, sigma_opacity, norms_opacity = TAU_OPACITY.at(seconds), SIGMA_OPACITY.at(seconds), NORMS_OPACITY.at(seconds)
    tip_x = EVENT_TAU_A[0] - math.tan(shear) * EVENT_TAU_A[1]
    tau_thickness = VECTOR_THICKNESS * (1.0 + VECTOR_PULSE_THICKENING * TAU_PULSE.at(seconds))
    rest_frame.line_segments = [
        vector((tip_x, EVENT_TAU_A[1]), TIME_COLOR, tau_opacity, tau_thickness),
        vector(EVENT_SIGMA, SPACE_COLOR, sigma_opacity),
    ]
    # B's velocity in the grid, which the shear takes from 3 km/h to 0, B
    # upright, and back: its label beside B's worldline wherever the shear
    # takes it, kept right of it, even upright, rather than jumping across.
    b_speed = max(SPEED - math.tan(shear), 0.0)
    b_speed_text = f"{b_speed:.1f}".removesuffix(".0")
    b_velocity = event.velocity(f"$v_B = {b_speed_text}$ km/h", max(b_speed, 1e-9), event.B_COLOR, 0.0)
    rest_frame.labels = event.axis_names() + [
        b_velocity,
        name(*ORIGIN_NAME_POSITION, "$O$", tau_opacity, align_right=True),
        name(tip_x / 2 + TAU_NAME_OFFSET[0], EVENT_TAU_A[1] / 2 + TAU_NAME_OFFSET[1], r"$\vec{\tau}$", tau_opacity, TIME_COLOR, align_right=True),
        name(
            tip_x + TAU_NORM_OFFSET[0], EVENT_TAU_A[1] + TAU_NORM_OFFSET[1], r"$\|\vec{\tau}\| = t_B = 1$ h", tau_opacity * norms_opacity, TIME_COLOR,
            align_right=True, emphasis=TAU_NORM_PULSE.at(seconds),
        ),
        name(EVENT_SIGMA[0] + EVENT_SIGMA_NAME_OFFSET[0], EVENT_SIGMA[1] + EVENT_SIGMA_NAME_OFFSET[1], r"$E_\sigma$", event_sigma_opacity),
        name(*SIGMA_NAME_POSITION, r"$\vec{\sigma}$", sigma_opacity, SPACE_COLOR),
        name(*SIGMA_NORM_POSITION, r"$\|\vec{\sigma}\| = x_B = 1$ km", sigma_opacity * norms_opacity, SPACE_COLOR),
    ]
    return rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        title="Galilean Spacetime Velocity",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
