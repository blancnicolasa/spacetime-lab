"""Introduce free fall in 1+1D Schwarzschild spacetime: the illustration of slide 4.01.

A copy of ``schwarzschild_parallel_transport_1``, made so slide 4.01 can
adapt it on its own -- run it faster, add an observer at rest, and so on
-- while the original stays as the chapter's later slides need it. Until
it is adapted, it is the same construction, described below, with two additions: a
planet's surface at PLANET_X, an observer at rest, its vertical worldline
in gold, named "planet surface", which the free-falling worldline reaches
at the end of its fourth and last step, the horizon left out, as a planet
has none outside it; and the free-falling observer named as
such where it starts.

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
from dataclasses import dataclass
from pathlib import Path

from spacetime_lab import (
    FADE_SECONDS,
    AnimationRenderer,
    DiagramOrientation,
    Keyframes,
    Level,
    Observer,
    fade_in,
    fade_out,
    local_metric_scale,
    proper_distance_tip,
    proper_time_tip,
    rest_frame_observer,
    smoothstep,
    solve_hyperbola_intersection,
)
from spacetime_lab.geometry import BLACK, BLUE, GOLD, GREEN, LIGHT_GREY, RED, Label, label_character_width, label_width, spacelike_hyperbola, timelike_hyperbola

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30

HORIZON_X = 1.0
# A planet's surface, an observer at rest between the horizon and where the
# free-falling observer starts, where the last step lands it: the
# construction's fourth point is at x = 1.558.
PLANET_X = 1.56
PLANET_COLOR = GOLD
PLANET_NAME = "planet surface"
FALLING_NAME = "free-falling observer"

# Parameters for the initial observer and the number of marching steps.
INITIAL_X = 2.0
INITIAL_T = 0.0
INITIAL_BOOST = 0.0
# Four steps: the last one lands the free-falling observer on the planet's
# surface.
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

# Fixed diagram framing: the visible coordinate ranges, tighter than the
# construction's own, 7 units instead of 10, so the gap between the free-
# falling observer's start and the planet's surface reads clearly; the fall
# and its construction fit, the planet near the view's right edge.
X_RANGE = (0.0, 7.0)
T_RANGE = (-0.5, 6.5)
# The horizon (small x) sits on the right, with x growing away from it.
ORIENTATION = DiagramOrientation.SPACETIME_X_INC_LEFT

HORIZON_COLOR = BLACK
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

# Each step follows the narration, one element at a time; every time below
# is in seconds since the step began. The step opens with A (fading in over
# the previous step's final B, a cross-fade from blue to green, while the
# rest of that step fades out). Then: B appears as A's hyperbolas fade out;
# after a 1 s pause, B's blue hyperbola, then B's basis vectors; after
# another 1 s pause, C, then its red hyperbola, then D where the two
# hyperbolas cross; and finally B's basis vectors are boosted to point at D.
B_START = 1.0
B_HYPERBOLA_START = B_START + FADE_SECONDS + 1.0
B_VECTORS_START = B_HYPERBOLA_START + FADE_SECONDS
C_START = B_VECTORS_START + FADE_SECONDS + 1.0
C_HYPERBOLA_START = C_START + FADE_SECONDS
D_START = C_HYPERBOLA_START + FADE_SECONDS
BOOST_START = D_START + FADE_SECONDS + 0.5
BOOST_SECONDS = 1.0
# B rests on D's direction for a moment before the next step begins.
STEP_SECONDS = BOOST_START + BOOST_SECONDS + 0.5
# The last step only lands B on the planet's surface: it lasts until B has
# faded in, and a moment more.
LANDING_SECONDS = B_START + FADE_SECONDS + 1.0

# The introduction, before the first step, in seconds since the animation
# began: the first A's mark fades in, then its green hyperbolas, then its
# green basis vectors. The first step starts once they are all shown, and
# rests on A until B appears (at B_START).
FIRST_A_HYPERBOLAS_START = FADE_SECONDS
FIRST_A_VECTORS_START = FIRST_A_HYPERBOLAS_START + FADE_SECONDS
INTRO_SECONDS = FIRST_A_VECTORS_START + FADE_SECONDS

# The ending, after the last step, in seconds since it began: the last
# step's construction (hyperbolas, C, D and their labels) fades out; then a
# final green A fades in over the blue B, as at the start of every step;
# then every A's spatial arrow fades out, leaving the chain of proper-time
# vectors along the worldline, held for a moment.
FINAL_A_START = FADE_SECONDS
SPATIAL_ARROWS_FADE_START = FINAL_A_START + FADE_SECONDS
ENDING_SECONDS = SPATIAL_ARROWS_FADE_START + FADE_SECONDS + 1.0

ENDING_START = INTRO_SECONDS + (ITERATION_COUNT - 1) * STEP_SECONDS + LANDING_SECONDS
FRAME_COUNT = round((ENDING_START + ENDING_SECONDS) * FRAME_RATE)


# Read in seconds since the animation began. The first A, the free-falling
# observer at its start, is there from the beginning, beside its name, while
# the slide waits for its cue; its hyperbolas and vectors then fade in.
FIRST_A_OPACITY = Keyframes(1.0)
FIRST_A_HYPERBOLAS_OPACITY = fade_in(FIRST_A_HYPERBOLAS_START)
FIRST_A_VECTORS_OPACITY = fade_in(FIRST_A_VECTORS_START)
# The rest are read in seconds since their step began.
A_OPACITY = fade_in(0.0)
A_HYPERBOLAS_OPACITY = fade_out(B_START)
B_OPACITY = fade_in(B_START)
B_HYPERBOLA_OPACITY = fade_in(B_HYPERBOLA_START)
B_VECTORS_OPACITY = fade_in(B_VECTORS_START)
C_OPACITY = fade_in(C_START)
C_HYPERBOLA_OPACITY = fade_in(C_HYPERBOLA_START)
D_OPACITY = fade_in(D_START)
# As a fraction of the step's final boost.
B_BOOST_PROGRESS = Keyframes(0.0).hold(BOOST_START).to(1.0, BOOST_SECONDS, ease=smoothstep)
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

        steps.append(Step(x, t, boost, b_x, b_t, c_x, c_t, d_x, d_t, d_boost))
        x, t, boost = b_x, b_t, d_boost
    return steps


@dataclass
class StepObservers:
    """The three per-step observers plus the D marker for one step."""

    a: Observer
    b: Observer
    c: Observer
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
        parametric_curves=[spacelike_hyperbola(1.0, B_COLOR, **UNIT_HYPERBOLA_STYLE)],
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
        parametric_curves=[timelike_hyperbola(1.0, C_COLOR, **UNIT_HYPERBOLA_STYLE)],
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
    return StepObservers(observer_a, observer_b, observer_c, d_marker)


class Scene:
    """Container for the marching steps and the observers used to draw them."""

    def __init__(self) -> None:
        self.steps = compute_steps(INITIAL_X, INITIAL_T, INITIAL_BOOST, ITERATION_COUNT)
        self.step_observers = [build_step_observers(step) for step in self.steps]
        # The A the last step's boosted B turns into during the ending,
        # without hyperbolas.
        last = self.steps[-1]
        self.final_a = build_a_observer(last.b_x, last.b_t, last.d_boost)
        self.final_a.show_parametric_curves = False
        # The fall ends on the planet's surface: the last A shows no time
        # vector pointing on past it.
        self.final_a.show_proper_time_vector = False

        # The planet's surface, at rest, its worldline drawn under the
        # construction.
        self.planet = Observer(
            tag="planet_surface",
            x=PLANET_X,
            show_time_axis=True,
            time_axis_color=PLANET_COLOR,
        )
        self.horizon = Observer(
            tag="horizon",
            x=HORIZON_X,
            show_time_axis=True,
            time_axis_color=HORIZON_COLOR,
        )
        self.rest_frame = rest_frame_observer(
            show_axis_names=False,
            show_grid_coordinates=True,
            grid_coordinates_color=LIGHT_GREY,
            x_coordinates_below_axis=True,
            show_labels=True,
            sub_observers=[self.horizon],
        )

    def set_up_step(self, index: int, seconds: float) -> tuple[list[Observer], list[Label]]:
        """Set step ``index``'s observers for ``seconds`` since that step began; return them and their labels.

        Opacity alone decides what shows: every observer of the step is
        returned, and one faded to 0 is simply not drawn. A finished step
        therefore settles into its trail form -- only A, with both basis
        vectors and no hyperbolas, stays visible.
        """
        step = self.steps[index]
        observers = self.step_observers[index]
        length = LANDING_SECONDS if index == ITERATION_COUNT - 1 else STEP_SECONDS
        step_opacity = STEP_FADE_OUT.at(seconds - length)
        # The next A fades in over this B right as the next step begins --
        # except after the last step, where the ending's final A waits for
        # the construction to fade out first.
        next_a_start = FINAL_A_START if index == ITERATION_COUNT - 1 else 0.0
        cross_fading = seconds < length + next_a_start + FADE_SECONDS

        # The first A is introduced piece by piece before the first step;
        # every later A fades in as a whole over the previous step's B.
        if index == 0:
            since_start = seconds + INTRO_SECONDS
            a_opacity = FIRST_A_OPACITY.at(since_start)
            a_hyperbolas_opacity = FIRST_A_HYPERBOLAS_OPACITY.at(since_start)
            a_vectors_opacity = FIRST_A_VECTORS_OPACITY.at(since_start)
        else:
            a_opacity = A_OPACITY.at(seconds)
            a_hyperbolas_opacity = a_vectors_opacity = 1.0
        observers.a.opacity = a_opacity
        for curve in observers.a.parametric_curves:
            curve.opacity = a_hyperbolas_opacity * A_HYPERBOLAS_OPACITY.at(seconds)
        observers.a.proper_time_vector_opacity = a_vectors_opacity
        observers.a.proper_distance_vector_opacity = a_vectors_opacity

        # An observer's opacity fades its marker (and everything else it
        # draws); its hyperbola's own opacity then fades that in later.
        b_opacity = B_OPACITY.at(seconds)
        # The last step lands on the planet's surface: only its B, the
        # landing point, is shown; the construction that would aim the next
        # step -- B's hyperbola and vectors, C, D and the boost -- is left out.
        landing = index == ITERATION_COUNT - 1
        c_opacity = 0.0 if landing else C_OPACITY.at(seconds)
        d_opacity = 0.0 if landing else D_OPACITY.at(seconds)
        observers.c.opacity = c_opacity * step_opacity
        observers.c.parametric_curves[0].opacity = C_HYPERBOLA_OPACITY.at(seconds)
        observers.d.opacity = d_opacity * step_opacity
        # B's marker and basis vectors stay fully drawn under the next A
        # while it fades in over them, and are dropped once it's opaque; only
        # B's own hyperbola fades out.
        observers.b.opacity = b_opacity if cross_fading else 0.0
        observers.b.parametric_curves[0].opacity = 0.0 if landing else B_HYPERBOLA_OPACITY.at(seconds) * step_opacity
        observers.b.show_proper_time_vector = True
        observers.b.show_proper_distance_vector = True
        b_vectors_opacity = 0.0 if landing else B_VECTORS_OPACITY.at(seconds)
        observers.b.proper_time_vector_opacity = b_vectors_opacity
        observers.b.proper_distance_vector_opacity = b_vectors_opacity
        boost = 0.0 if landing else B_BOOST_PROGRESS.at(seconds) * step.d_boost
        observers.b.set_schwarzschild_transform(boost, step.b_x, HORIZON_X)

        labels = [
            Label(step.a_x - 0.35, step.a_t - 0.35, "A", color=A_COLOR, opacity=a_opacity * step_opacity),
            Label(step.c_x + 0.1, step.c_t - 0.35, "C", color=C_COLOR, opacity=c_opacity * step_opacity),
            Label(step.b_x - 0.35, step.b_t + 0.1, "B", color=B_COLOR, opacity=b_opacity * step_opacity),
            Label(step.d_x - 0.1, step.d_t - 0.15, "D", color=TARGET_COLOR, opacity=d_opacity * step_opacity),
        ]
        # B and C come after A so their markers render on top of A's and
        # stay clearly visible; the next step's A, listed after this B,
        # fades in on top of it.
        return [observers.a, observers.c, observers.b, observers.d], labels

    def update(self, frame: int) -> None:
        seconds = frame / FRAME_RATE
        # The first step's observers are also the ones drawn during the intro.
        step_idx = min(max(int((seconds - INTRO_SECONDS) // STEP_SECONDS), 0), ITERATION_COUNT - 1)

        # Past steps' own A observers double as the trail: each already
        # carries its correct boost and shows both basis vectors, so its
        # proper-time vector tip lands exactly on the next trail point -- the
        # dots read as connected without drawing a separate connecting line.
        # The horizon is not drawn: a planet has none outside it, and the
        # course hardly needs it; HORIZON_X still sets the metric.
        sub_observers = [self.planet]
        labels = names()
        for index in range(step_idx + 1):
            step_observers, step_labels = self.set_up_step(index, seconds - INTRO_SECONDS - index * STEP_SECONDS)
            sub_observers += step_observers
            labels += step_labels

        # Negative until the ending begins, where both tracks still hold
        # their starting values.
        ending_seconds = seconds - ENDING_START
        final_a_opacity = FINAL_A_OPACITY.at(ending_seconds)
        self.final_a.opacity = final_a_opacity
        # Listed last, so it fades in on top of the last step's B.
        sub_observers.append(self.final_a)
        labels.append(Label(self.final_a.x - 0.35, self.final_a.t - 0.35, "A", color=A_COLOR, opacity=final_a_opacity))
        spatial_arrows_opacity = SPATIAL_ARROWS_OPACITY.at(ending_seconds)
        for index in range(step_idx + 1):
            # On top of any fade set_up_step gave the arrow this frame.
            self.step_observers[index].a.proper_distance_vector_opacity *= spatial_arrows_opacity
        self.final_a.proper_distance_vector_opacity = spatial_arrows_opacity

        self.rest_frame.sub_observers = sub_observers
        self.rest_frame.labels = labels


def names() -> list[Label]:
    """Return the names of the planet's surface, halfway up, right of its worldline on screen, in the empty space toward the view's edge, and of the free-falling observer, where it starts, left of it, x growing leftward."""
    character_width = label_character_width(X_RANGE)
    planet_left = PLANET_X - 0.12
    falling_left = INITIAL_X + label_width(FALLING_NAME, character_width) + 0.15
    return [
        Label(planet_left, (T_RANGE[0] + T_RANGE[1]) / 2, PLANET_NAME, color=PLANET_COLOR),
        Label(falling_left, INITIAL_T + 0.45, FALLING_NAME, color=A_COLOR),
    ]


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
        title="Schwarzschild Free Fall",
        level_count=LEVEL_COUNT,
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
