"""Illustrate parallel transport in 1+1D Schwarzschild spacetime.

Distances and times are in units of the Schwarzschild radius,
``r_s = 2GM/c^2 = 1``, so the metric along a line of constant
Schwarzschild time reads

    ds^2 = g_00(x) dt^2 + g_11(x) dx^2,
    g_00(x) = 1 - 1/x,      g_11(x) = -1 / g_00(x),

with the event horizon at ``x = 1``. The coordinate grid is the one built by
an observer infinitely far away; it cannot be used directly to measure
distance near the horizon. But at any single coordinate x we can plug it into
the metric tensor and get a local Minkowski-like tangent space, valid only at
that point -- far from the horizon it looks like the ordinary Minkowski
X-shape, and as x approaches 1 that X is stretched in time and squeezed in
space.

Consider a stationary observer A, whose basis vectors are aligned with the
coordinate axes: the time-direction vector points straight up and the
space-direction vector points straight across. Since the local tangent space
does not change along A's worldline, one might wrongly conclude A is
inertial. To see why it isn't, call the tip of A's time-direction vector B
and the tip of its space-direction vector C. Draw the local metric's unit
proper-distance hyperbola at B and its unit proper-time hyperbola at C, and
mark their intersection D. B's basis vector in the space direction is then
tilted so that it points at D instead of its naive, untilted position.

This is parallel transport in 1+1 dimensions: the time-direction basis
vector is carried along A -> C -> D -> B, crossing two adjacent tangent
spaces, using each one's own local metric tensor to find the D that keeps
the basis vectors and the speed of light consistent between them. The tilt
this forces on B is a Lorentz boost -- a hyperbolic rotation -- and it is
exactly what makes a free-falling object look like it accelerates inward
from A's stationary point of view. Turned around: it is the *stationary*
observer, at rest on the surface, who is accelerating in spacetime, while
the free-falling object is the inertial one.

Repeating this construction at infinitesimal scale gives the exact worldline
of a free-falling object -- a geodesic. This animation instead repeats it
``ITERATION_COUNT`` times at finite, visible steps, feeding each step's
boosted B back in as the next step's A, so the same construction can be
watched settling into a pattern rather than being explained once. The chain
of A positions traces an approximate geodesic: an observer that starts at
rest visibly curves toward the horizon, exactly like infall under gravity,
built from nothing but repeated local readings of the metric tensor. The
construction is parameterized by the initial observer's position and boost
(``INITIAL_X``, ``INITIAL_T``, ``INITIAL_BOOST``) and by ``ITERATION_COUNT``.

Colors follow identity, not role: everything belonging to A (its marker, its
own two hyperbolas, its basis vectors) is green; everything belonging to B
is blue; everything belonging to C is red -- regardless of whether that
piece is timelike or spacelike. Note that an observer's own hyperbola never
passes through that same observer's marker: the curve is the locus of
points at unit proper distance/time *away* from it, not through its center.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from pathlib import Path

from spacetime_lab import (
    DIMMED_OPACITY,
    FADE_SECONDS,
    PULSE_SECONDS,
    AnimationRenderer,
    DiagramOrientation,
    Keyframes,
    Level,
    Observer,
    fade_in,
    fade_out,
    local_metric_scale,
    proper_distance_tip,
    dim,
    proper_time_tip,
    pulse,
    rest_frame_observer,
    smoothstep,
    solve_hyperbola_intersection,
)
from spacetime_lab.geometry import (
    ARROW_SIZE,
    BLACK,
    BLUE,
    GREEN,
    LIGHT_GREY,
    RED,
    VECTOR_THICKNESS,
    Label,
    label_character_width,
    label_width,
    spacelike_hyperbola,
    timelike_hyperbola,
)
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30

HORIZON_X = 1.0

# Parameters for the initial observer and the number of marching steps:
# four, the last ending short of the horizon, clear of its name.
INITIAL_X = 2.0
INITIAL_T = 0.0
INITIAL_BOOST = 0.0
ITERATION_COUNT = 4

# Every observer draws unit hyperbolas in flat, local proper-frame units. They
# are deliberately *not* scaled by any metric factor: each Observer's
# boost_matrix already carries the metric scale (see Observer.set_schwarzschild_transform),
# so the same transform that places the observer's proper-time vector also
# carries its hyperbola into coordinate space -- guaranteeing the vector tip
# (at parameter s=0) lands exactly on the curve.
HYPERBOLA_EXTENT = 1.5
# Both ends of every hyperbola fade out over the last 20% of its length, so
# the branches read as continuing past what is drawn rather than cut off.
HYPERBOLA_FADE = 0.2
UNIT_HYPERBOLA_STYLE = {
    "p_min": -HYPERBOLA_EXTENT,
    "p_max": HYPERBOLA_EXTENT,
    "steps": 150,
    "fade_start": HYPERBOLA_FADE,
    "fade_end": HYPERBOLA_FADE,
}

# Fixed diagram framing: the visible coordinate ranges.
X_RANGE = (-1.0, 9.0)
T_RANGE = (-1.0, 9.0)
# The horizon (small x) sits on the right, with x growing away from it.
ORIENTATION = DiagramOrientation.SPACETIME_X_INC_LEFT
# The view zoomed in on the first step's construction, A, B, C and D, so the
# gap between the upright basis vectors of B and C reads clearly; square,
# like the full view, so the metric keeps its shape.
# Tall enough for the tip of B's time basis vector and its timelike
# hyperbola, wide enough for C's spacelike one.
ZOOM_X_RANGE = (0.9, 4.5)
ZOOM_T_RANGE = (-0.6, 3.0)
ZOOM_SECONDS = 1.5
# The letters' offsets from their events, in the full view's units; they
# shrink with the view as it zooms in, so the letters stay beside them, as
# the vectors' arrowheads do, keeping one size on screen.
LETTER_OFFSET = 0.35
# How much the basis vectors of B thicken at the height of their pulse.
VECTOR_PULSE_THICKENING = 1.0

HORIZON_COLOR = BLACK
# The axes' names, with their units, and the horizon's, as on slide 4.02.
TIME_AXIS_NAME = "$t$ [$r_s$]"
SPACE_AXIS_NAME = "$r$ [$r_s$]"
HORIZON_NAME = "event horizon"
TARGET_COLOR = [160, 60, 160]

# One level above the basis vectors, so the A, B, C and D markers sit on top
# of the vectors that start or end at them.
MARK_LEVEL = Level.VECTORS + 1
# One draw level above the library's, for the marks drawn over everything.
LEVEL_COUNT = MARK_LEVEL + 1
# Identity-based, not role-based: everything belonging to a given observer
# -- its marker, its own hyperbola, its basis vectors -- shares that
# observer's color, regardless of whether that piece is timelike or
# spacelike. This keeps "which curve/vector belongs to whom" unambiguous.
A_COLOR = GREEN
B_COLOR = BLUE
C_COLOR = RED

# Each step shows its construction one element at a time: A (fading in over
# the previous step's final B, a cross-fade from blue to green, while the
# rest of that step fades out); then B, as A's hyperbolas fade out; C; the
# metric of B, both its hyperbolas, then its basis vectors, upright, as on
# the grid; the same for C, their tips missing each other; then B's
# spacelike hyperbola alone, the others dimmed, and C's timelike one,
# brought back; D where these two hyperbolas cross; and finally the basis
# vectors of B and C boosted, each tip sliding along its hyperbola, until
# B's space basis vector and C's time basis vector meet at D. Each time in
# a StepTiming is in seconds since its step began; ``reveal`` is the time
# between the metric of B, its vectors, the metric of C and its vectors.
@dataclass(frozen=True)
class StepTiming:
    """When each element of a step appears, in seconds since the step began, and when the next step begins."""

    b: float
    c: float
    vectors: float
    reveal: float
    b_hyperbola: float
    c_hyperbola: float
    d: float
    boost: float
    length: float


BOOST_SECONDS = 1.0
# The steps after the first, which the narration walked through, run at a
# brisker pace, so the three of them fit the narration's sentences on the
# worldline: each element right after the one before, and B resting on D's
# direction for a moment before the next step begins.
_B = 0.5
_C = _B + FADE_SECONDS
_VECTORS = _C + FADE_SECONDS + 0.25
_REVEAL = 0.25
_B_HYPERBOLA = _VECTORS + 3 * _REVEAL + FADE_SECONDS
_C_HYPERBOLA = _B_HYPERBOLA + FADE_SECONDS
_D = _C_HYPERBOLA + FADE_SECONDS
_BOOST = _D + FADE_SECONDS
STEP_SECONDS = _BOOST + BOOST_SECONDS + 0.25
STEP_TIMING = StepTiming(_B, _C, _VECTORS, _REVEAL, _B_HYPERBOLA, _C_HYPERBOLA, _D, _BOOST, STEP_SECONDS)

# The ending, after the last step, in seconds since it began: the last
# step's construction (hyperbolas, C, D and their labels) fades out; then a
# final green A fades in over the blue B, as at the start of every step;
# then every A's spatial arrow fades out, leaving the chain of proper-time
# vectors along the worldline, held for a moment.
FINAL_A_START = FADE_SECONDS
SPATIAL_ARROWS_FADE_START = FINAL_A_START + FADE_SECONDS
ENDING_SECONDS = SPATIAL_ARROWS_FADE_START + FADE_SECONDS + 1.0

# The timeline, in seconds, following the narration of slide 4.04: the grid
# and the horizon show from the start; the first A is introduced on its
# cue; then the first step, each element on its cue, and a pause while the
# narration sums it up; then the later steps, from the cue that repeats the
# construction, at their own pace, while the narration turns to the
# worldline; and the ending, on the cue that the observer falls.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice.
# The first A is introduced before the first step: its mark, then its
# metric, its green hyperbolas, then its green basis vectors, each on its
# cue.
OBSERVER_START = beat("observer", 1.0, earliest=0.5)
A_METRIC_START = beat("a_metric", OBSERVER_START + FADE_SECONDS, earliest=OBSERVER_START + FADE_SECONDS)
A_VECTORS_START = beat("a_vectors", A_METRIC_START + FADE_SECONDS, earliest=A_METRIC_START + FADE_SECONDS)
FIRST_STEP_START = A_VECTORS_START + FADE_SECONDS
EVENT_B_START = beat("event_b", FIRST_STEP_START + 2.0, earliest=FIRST_STEP_START)
EVENT_C_START = beat("event_c", EVENT_B_START + 3.0, earliest=EVENT_B_START + FADE_SECONDS)
UPRIGHT_START = beat("upright", EVENT_C_START + _VECTORS - _C, earliest=EVENT_C_START + FADE_SECONDS)
# The first step's metrics and basis vectors of B and C are revealed once
# the view has zoomed in, FADE_SECONDS apart.
REVEAL_START = UPRIGHT_START + ZOOM_SECONDS
REVEAL_END = REVEAL_START + 4 * FADE_SECONDS
SPACE_AT_B_START = beat("space_at_b", REVEAL_END + 1.0, earliest=REVEAL_END)
TIME_AT_C_START = beat("time_at_c", SPACE_AT_B_START + 3.0, earliest=SPACE_AT_B_START + FADE_SECONDS)
EVENT_D_START = beat("event_d", TIME_AT_C_START + _D - _C_HYPERBOLA, earliest=TIME_AT_C_START + FADE_SECONDS)
# The first boost follows D right away, so the figure is closed as the
# narration describes it; the narration then explains the tilt it has
# shown, and its cue pulses the basis vectors of B.
FIRST_BOOST_START = EVENT_D_START + FADE_SECONDS + 0.5
TILT_START = beat("tilt", FIRST_BOOST_START + BOOST_SECONDS + 1.0, earliest=FIRST_BOOST_START + BOOST_SECONDS)
ALIGN_START = beat("align", TILT_START + PULSE_SECONDS + 0.5, earliest=TILT_START + FADE_SECONDS)
REPEAT_START = beat("repeat", ALIGN_START + 4.0, earliest=ALIGN_START + FADE_SECONDS)
# The narration turns to the worldline while the later steps still build
# it; the ending, leaving the chain of time basis vectors, waits for the
# cue that the observer falls, and for the last step.
WORLDLINE_START = beat("worldline", REPEAT_START + 2.0 * STEP_SECONDS, earliest=REPEAT_START + FADE_SECONDS)
ENDING_START = beat(
    "falls", REPEAT_START + (ITERATION_COUNT - 1) * STEP_SECONDS, earliest=max(WORLDLINE_START, REPEAT_START + (ITERATION_COUNT - 1) * STEP_SECONDS)
)
END = ending(ENDING_START + ENDING_SECONDS, earliest=ENDING_START + ENDING_SECONDS)
FRAME_COUNT = round(END * FRAME_RATE)

# When each step begins, and its timing: the first on the narration's
# beats, the later ones at their own pace, the last lasting until the
# ending.
STEP_STARTS = [FIRST_STEP_START] + [REPEAT_START + index * STEP_SECONDS for index in range(ITERATION_COUNT - 1)]
STEP_TIMINGS = [
    StepTiming(
        EVENT_B_START - FIRST_STEP_START,
        EVENT_C_START - FIRST_STEP_START,
        REVEAL_START - FIRST_STEP_START,
        FADE_SECONDS,
        SPACE_AT_B_START - FIRST_STEP_START,
        TIME_AT_C_START - FIRST_STEP_START,
        EVENT_D_START - FIRST_STEP_START,
        FIRST_BOOST_START - FIRST_STEP_START,
        REPEAT_START - FIRST_STEP_START,
    )
] + [STEP_TIMING] * (ITERATION_COUNT - 1)
STEP_TIMINGS[-1] = replace(STEP_TIMINGS[-1], length=ENDING_START - STEP_STARTS[-1])

# The zoom, as a fraction of the way to the zoomed view: in as the
# narration turns to the upright basis vectors, out as the construction
# repeats.
ZOOM = (
    Keyframes(0.0)
    .hold(UPRIGHT_START)
    .to(1.0, ZOOM_SECONDS, ease=smoothstep)
    .hold(REPEAT_START - UPRIGHT_START - ZOOM_SECONDS)
    .to(0.0, ZOOM_SECONDS, ease=smoothstep)
)

# Read in seconds since the animation began.
FIRST_A_OPACITY = fade_in(OBSERVER_START)
TILT_PULSE = pulse(TILT_START)
FIRST_A_HYPERBOLAS_OPACITY = fade_in(A_METRIC_START)
FIRST_A_VECTORS_OPACITY = fade_in(A_VECTORS_START)
# Read in seconds since their step began.
A_OPACITY = fade_in(0.0)
# Read in seconds since the *next* step began.
STEP_FADE_OUT = fade_out(0.0)
# Read in seconds since the ending began.
FINAL_A_OPACITY = fade_in(FINAL_A_START)
SPATIAL_ARROWS_OPACITY = fade_out(SPATIAL_ARROWS_FADE_START)


@dataclass
class Step:
    """The geometry of one marching step, from observer A to the boosted B.

    B is the tip of A's time-direction vector (it hosts the spacelike
    hyperbola and is the one that gets boosted); C is the tip of A's
    space-direction vector (it hosts the timelike hyperbola and stays put).
    """

    a_x: float
    a_t: float
    a_boost: float
    b_x: float
    b_t: float
    c_x: float
    c_t: float
    d_x: float
    d_t: float
    d_boost: float
    c_boost: float


def compute_steps(x0: float, t0: float, boost0: float, count: int) -> list[Step]:
    """March out ``count`` steps, feeding each step's boosted B into the next A."""
    steps = []
    x, t, boost = x0, t0, boost0
    for _ in range(count):
        b_x, b_t = proper_time_tip(x, t, boost, HORIZON_X)
        c_x, c_t = proper_distance_tip(x, t, boost, HORIZON_X)
        b_scale = local_metric_scale(b_x, HORIZON_X)
        c_scale = local_metric_scale(c_x, HORIZON_X)
        # D is the intersection of C's timelike hyperbola and B's spacelike hyperbola.
        d_x, d_t = solve_hyperbola_intersection(c_x, c_t, c_scale, b_x, b_t, b_scale)

        dx = d_x - b_x
        dt = d_t - b_t
        d_boost = math.asinh(dt * b_scale)
        assert abs(math.cosh(d_boost) - dx / b_scale) < 1e-6
        # The boost that turns C's time basis vector onto D.
        c_boost = math.asinh((d_x - c_x) / c_scale)
        assert abs(math.cosh(c_boost) - (d_t - c_t) * c_scale) < 1e-6

        steps.append(Step(x, t, boost, b_x, b_t, c_x, c_t, d_x, d_t, d_boost, c_boost))
        x, t, boost = b_x, b_t, d_boost
    return steps


@dataclass
class StepObservers:
    """The three per-step observers, C's time basis vector, and the D marker for one step."""

    a: Observer
    b: Observer
    c: Observer
    c_vector: Observer
    d: Observer


def build_a_observer(x: float, t: float, boost: float) -> Observer:
    """Build a green A observer at (x, t) with the given boost, its hyperbolas and both basis vectors."""
    observer_a = Observer(
        tag="observer_a",
        x=x,
        t=t,
        show_observer_position_mark=True,
        observer_position_mark_color=A_COLOR,
        observer_position_mark_level=MARK_LEVEL,
        show_parametric_curves=True,
        parametric_curves=[
            timelike_hyperbola(1.0, A_COLOR, **UNIT_HYPERBOLA_STYLE),
            spacelike_hyperbola(1.0, A_COLOR, **UNIT_HYPERBOLA_STYLE),
        ],
        show_proper_time_vector=True,
        proper_time_vector_color=A_COLOR,
        show_proper_distance_vector=True,
        proper_distance_vector_color=A_COLOR,
    )
    # See build_step_observers for why the transform carries the metric scale.
    observer_a.set_schwarzschild_transform(boost, x, HORIZON_X)
    return observer_a


def build_step_observers(step: Step) -> StepObservers:
    """Build the A/B/C/D observers for one step, B starting unboosted.

    B (A's time-direction tip) hosts the spacelike hyperbola and is the one
    whose basis vectors are shown and boosted. C (A's space-direction tip)
    hosts the timelike hyperbola and stays fixed. Colors follow identity:
    everything belonging to A is green, to B is blue, to C is red.
    """
    observer_a = build_a_observer(step.a_x, step.a_t, step.a_boost)
    observer_b = Observer(
        tag="observer_b",
        x=step.b_x,
        t=step.b_t,
        show_observer_position_mark=True,
        observer_position_mark_color=B_COLOR,
        observer_position_mark_level=MARK_LEVEL,
        show_parametric_curves=True,
        # Its metric: the timelike hyperbola, then the spacelike one.
        parametric_curves=[
            timelike_hyperbola(1.0, B_COLOR, **UNIT_HYPERBOLA_STYLE),
            spacelike_hyperbola(1.0, B_COLOR, **UNIT_HYPERBOLA_STYLE),
        ],
        show_proper_time_vector=False,
        proper_time_vector_color=B_COLOR,
        show_proper_distance_vector=False,
        proper_distance_vector_color=B_COLOR,
    )
    observer_c = Observer(
        tag="observer_c",
        x=step.c_x,
        t=step.c_t,
        show_observer_position_mark=True,
        observer_position_mark_color=C_COLOR,
        observer_position_mark_level=MARK_LEVEL,
        show_parametric_curves=True,
        # Its metric: the timelike hyperbola, then the spacelike one.
        parametric_curves=[
            timelike_hyperbola(1.0, C_COLOR, **UNIT_HYPERBOLA_STYLE),
            spacelike_hyperbola(1.0, C_COLOR, **UNIT_HYPERBOLA_STYLE),
        ],
    )
    # C's basis vectors, apart from C so that boosting them leaves C's
    # hyperbolas in place.
    c_vector = Observer(
        tag="c_vector",
        x=step.c_x,
        t=step.c_t,
        show_proper_time_vector=True,
        proper_time_vector_color=C_COLOR,
        show_proper_distance_vector=True,
        proper_distance_vector_color=C_COLOR,
    )
    d_marker = Observer(
        tag="d_marker",
        x=step.d_x,
        t=step.d_t,
        show_observer_position_mark=True,
        observer_position_mark_color=TARGET_COLOR,
        observer_position_mark_level=MARK_LEVEL,
    )

    # Every observer's boost_matrix must carry its own local metric scale so
    # that each curve, drawn in flat proper-frame units, and each
    # proper-time/proper-distance vector share the exact same transform into
    # coordinate space -- guaranteeing a vector tip always lands on its curve.
    observer_b.set_schwarzschild_transform(0.0, step.b_x, HORIZON_X)
    observer_c.set_schwarzschild_transform(0.0, step.c_x, HORIZON_X)
    c_vector.set_schwarzschild_transform(0.0, step.c_x, HORIZON_X)
    return StepObservers(observer_a, observer_b, observer_c, c_vector, d_marker)


class Scene:
    """Container for the marching steps and the observers used to draw them."""

    def __init__(self) -> None:
        self.steps = compute_steps(INITIAL_X, INITIAL_T, INITIAL_BOOST, ITERATION_COUNT)
        # The letters' offset from their events, set for each frame's view.
        self.offset = LETTER_OFFSET
        self.step_observers = [build_step_observers(step) for step in self.steps]
        # The A the last step's boosted B turns into during the ending,
        # without hyperbolas.
        last = self.steps[-1]
        self.final_a = build_a_observer(last.b_x, last.b_t, last.d_boost)
        self.final_a.show_parametric_curves = False

        self.horizon = Observer(
            tag="horizon",
            x=HORIZON_X,
            show_time_axis=True,
            time_axis_color=HORIZON_COLOR,
        )
        # The names, x growing leftward: the time axis's at its top, right of
        # it on screen, in the margin; the r axis's at its far end, the
        # view's left edge, above the axis, its coordinates being below it;
        # the horizon's left of its line, near the view's top, clear of the
        # worldline.
        name_x = HORIZON_X + 0.2 + label_width(HORIZON_NAME, label_character_width(X_RANGE))
        self.names = [
            Label(-0.12, T_RANGE[1] - 0.2, TIME_AXIS_NAME),
            Label(X_RANGE[1] - 0.2, 0.45, SPACE_AXIS_NAME),
            Label(name_x, T_RANGE[1] - 0.6, HORIZON_NAME, color=HORIZON_COLOR),
        ]
        self.rest_frame = rest_frame_observer(
            show_axis_names=False,
            show_grid_coordinates=True,
            grid_coordinates_color=LIGHT_GREY,
            x_coordinates_below_axis=True,
            show_labels=True,
            sub_observers=[self.horizon],
        )

    def set_up_step(self, index: int, seconds: float, since_start: float) -> tuple[list[Observer], list[Label]]:
        """Set step ``index``'s observers for ``seconds`` since that step began; return them and their labels.

        ``since_start`` is the time since the animation began, for the
        first A's introduction. Opacity alone decides what shows: every
        observer of the step is returned, and one faded to 0 is simply not
        drawn. A finished step therefore settles into its trail form -- only
        A, with both basis vectors and no hyperbolas, stays visible.
        """
        step = self.steps[index]
        timing = STEP_TIMINGS[index]
        observers = self.step_observers[index]
        step_opacity = STEP_FADE_OUT.at(seconds - timing.length)
        # The next A fades in over this B right as the next step begins --
        # except after the last step, where the ending's final A waits for
        # the construction to fade out first.
        next_a_start = FINAL_A_START if index == ITERATION_COUNT - 1 else 0.0
        cross_fading = seconds < timing.length + next_a_start + FADE_SECONDS

        # The first A is introduced piece by piece before the first step;
        # every later A fades in as a whole over the previous step's B.
        if index == 0:
            a_opacity = FIRST_A_OPACITY.at(since_start)
            a_hyperbolas_opacity = FIRST_A_HYPERBOLAS_OPACITY.at(since_start)
            a_vectors_opacity = FIRST_A_VECTORS_OPACITY.at(since_start)
        else:
            a_opacity = A_OPACITY.at(seconds)
            a_hyperbolas_opacity = a_vectors_opacity = 1.0
        observers.a.opacity = a_opacity
        for curve in observers.a.parametric_curves:
            curve.opacity = a_hyperbolas_opacity * fade_out(timing.b).at(seconds)
        observers.a.proper_time_vector_opacity = a_vectors_opacity
        observers.a.proper_distance_vector_opacity = a_vectors_opacity

        # An observer's opacity fades its marker (and everything else it
        # draws); its hyperbola's own opacity then fades that in later.
        b_opacity = fade_in(timing.b).at(seconds)
        c_opacity = fade_in(timing.c).at(seconds)
        d_opacity = fade_in(timing.d).at(seconds)
        observers.c.opacity = c_opacity * step_opacity
        observers.d.opacity = d_opacity * step_opacity
        # The metrics of B and C, then their basis vectors, one after the
        # other; then only B's spacelike hyperbola and C's timelike one stay
        # bright, each on its beat, the other two dimmed.
        b_metric = fade_in(timing.vectors).at(seconds)
        b_vectors = fade_in(timing.vectors + timing.reveal).at(seconds)
        c_metric = fade_in(timing.vectors + 2 * timing.reveal).at(seconds)
        c_vectors = fade_in(timing.vectors + 3 * timing.reveal).at(seconds)
        others = dim(timing.b_hyperbola).at(seconds)
        c_time = (
            Keyframes(1.0)
            .hold(timing.b_hyperbola)
            .to(DIMMED_OPACITY, FADE_SECONDS, ease=smoothstep)
            .hold(timing.c_hyperbola - timing.b_hyperbola - FADE_SECONDS)
            .to(1.0, FADE_SECONDS, ease=smoothstep)
            .at(seconds)
        )
        b_time_curve, b_space_curve = observers.b.parametric_curves
        c_time_curve, c_space_curve = observers.c.parametric_curves
        b_time_curve.opacity = b_metric * others * step_opacity
        b_space_curve.opacity = b_metric * step_opacity
        c_time_curve.opacity = c_metric * c_time
        c_space_curve.opacity = c_metric * others
        # B's marker and basis vectors stay fully drawn under the next A
        # while it fades in over them, and are dropped once it's opaque; only
        # B's own hyperbola fades out.
        observers.b.opacity = b_opacity if cross_fading else 0.0
        observers.b.show_proper_time_vector = True
        observers.b.show_proper_distance_vector = True
        # The first step's basis vectors of B pulse as the narration
        # explains their tilt.
        b_vector_thickness = VECTOR_THICKNESS * (1.0 + VECTOR_PULSE_THICKENING * TILT_PULSE.at(since_start)) if index == 0 else VECTOR_THICKNESS
        observers.b.proper_time_vector_thickness = b_vector_thickness
        observers.b.proper_distance_vector_thickness = b_vector_thickness
        observers.b.proper_time_vector_opacity = b_vectors
        observers.b.proper_distance_vector_opacity = b_vectors
        observers.c_vector.opacity = c_vectors * step_opacity
        # As a fraction of the step's final boosts.
        boost_progress = Keyframes(0.0).hold(timing.boost).to(1.0, BOOST_SECONDS, ease=smoothstep).at(seconds)
        b_boost = boost_progress * step.d_boost
        c_boost = boost_progress * step.c_boost
        observers.b.set_schwarzschild_transform(b_boost, step.b_x, HORIZON_X)
        observers.c_vector.set_schwarzschild_transform(c_boost, step.c_x, HORIZON_X)

        labels = [
            Label(step.a_x - self.offset, step.a_t - self.offset, "A", color=A_COLOR, opacity=a_opacity * step_opacity),
            Label(step.c_x + 0.3 * self.offset, step.c_t - self.offset, "C", color=C_COLOR, opacity=c_opacity * step_opacity),
            Label(step.b_x - self.offset, step.b_t + 0.3 * self.offset, "B", color=B_COLOR, opacity=b_opacity * step_opacity),
            Label(step.d_x + 0.6 * self.offset, step.d_t - 0.2 * self.offset, "D", color=TARGET_COLOR, opacity=d_opacity * step_opacity),
        ]
        # B and C come after A so their markers render on top of A's and
        # stay clearly visible; the next step's A, listed after this B,
        # fades in on top of it.
        return [observers.a, observers.c, observers.c_vector, observers.b, observers.d], labels

    def update(self, frame: int) -> None:
        seconds = frame / FRAME_RATE
        # The letters' offset, shrinking with the view; the names, outside
        # the zoomed view, fading out while it is zoomed in.
        zoom = ZOOM.at(seconds)
        view_scale = (view(seconds)[0][1] - view(seconds)[0][0]) / (X_RANGE[1] - X_RANGE[0])
        self.offset = LETTER_OFFSET * view_scale
        for name in self.names:
            name.opacity = 1.0 - zoom
        for observers in self.step_observers:
            for observer in (observers.a, observers.b, observers.c_vector):
                observer.vector_arrow_size = ARROW_SIZE * view_scale
        # The first step's observers are also the ones drawn during the intro.
        step_idx = max([index for index, start in enumerate(STEP_STARTS) if start <= seconds], default=0)

        # Past steps' own A observers double as the trail: each already
        # carries its correct boost and shows both basis vectors, so its
        # proper-time vector tip lands exactly on the next trail point -- the
        # dots read as connected without drawing a separate connecting line.
        sub_observers = [self.horizon]
        labels = list(self.names)
        for index in range(step_idx + 1):
            step_observers, step_labels = self.set_up_step(index, seconds - STEP_STARTS[index], seconds)
            sub_observers += step_observers
            labels += step_labels

        # Negative until the ending begins, where both tracks still hold
        # their starting values.
        ending_seconds = seconds - ENDING_START
        final_a_opacity = FINAL_A_OPACITY.at(ending_seconds)
        self.final_a.opacity = final_a_opacity
        # Listed last, so it fades in on top of the last step's B.
        sub_observers.append(self.final_a)
        labels.append(Label(self.final_a.x - self.offset, self.final_a.t - self.offset, "A", color=A_COLOR, opacity=final_a_opacity))
        spatial_arrows_opacity = SPATIAL_ARROWS_OPACITY.at(ending_seconds)
        for index in range(step_idx + 1):
            # On top of any fade set_up_step gave the arrow this frame.
            self.step_observers[index].a.proper_distance_vector_opacity *= spatial_arrows_opacity
        self.final_a.proper_distance_vector_opacity = spatial_arrows_opacity

        self.rest_frame.sub_observers = sub_observers
        self.rest_frame.labels = labels


def view(seconds: float) -> tuple[tuple[float, float], tuple[float, float]]:
    """Return the view's x and t ranges at ``seconds``: the full view, zooming in on the first step's construction and back out.

    The center moves straight from one view's to the other's, and the
    width changes by a constant factor per second, so the zoom feels even.
    """
    zoom = ZOOM.at(seconds)
    ranges = []
    for full, zoomed in ((X_RANGE, ZOOM_X_RANGE), (T_RANGE, ZOOM_T_RANGE)):
        center = (1.0 - zoom) * (full[0] + full[1]) / 2 + zoom * (zoomed[0] + zoomed[1]) / 2
        half_width = ((full[1] - full[0]) / 2) ** (1.0 - zoom) * ((zoomed[1] - zoomed[0]) / 2) ** zoom
        ranges.append((center - half_width, center + half_width))
    return ranges[0], ranges[1]


def build_scene() -> Scene:
    """Build the scene, to drive with ``update_scene``."""
    return Scene()


def update_scene(scene: Scene, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    # The scene counts in frames.
    scene.update(round(seconds * FRAME_RATE))
    return scene.rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        orientation=ORIENTATION,
        title="Schwarzschild Parallel Transport",
        level_count=LEVEL_COUNT,
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.diagram.set_range(*view(frame / FRAME_RATE))
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
