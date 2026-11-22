"""Illustrate uniform acceleration as a succession of instantaneous rest frames.

Units use ``c = 1``. Each blue observer carries a unit proper-time vector.
The next observer is placed one proper-time unit farther along the current
observer's time direction and receives an additional rapidity of 0.5. The
discrete acceleration is therefore

    alpha = delta_eta / delta_tau = 0.5 / 1 = 0.5.

For constant proper acceleration, rapidity and proper time satisfy

    d_eta = alpha * d_tau.

The observer's unit time vector is ``(sinh(eta), cosh(eta))`` in ``(x, t)``
coordinates. Integrating it gives the uniformly accelerated worldline

    x(eta) = (cosh(eta) - 1) / alpha,
    t(eta) = sinh(eta) / alpha.

For the unit-scaled curve drawn here, ``alpha = 1`` gives
``x = cosh(eta) - 1`` and ``t = sinh(eta)``. As the proper-time spacing tends
to zero, the rapidity increment must also tend to zero while their ratio stays
fixed. The observer events then become dense on the hyperbola

    (x + 1 / alpha)^2 - t^2 = 1 / alpha^2,

and the blue vectors become its tangent vectors. Keeping a fixed rapidity
increment while shrinking the proper-time increment would instead increase
the acceleration.

The animation shows the grid and the light cone alone for a moment. Then the
whole chain fades in, straight up: an inertial worldline, one vector per
observer. The first observer's vector is green, with a green dot at its tip:
the event where the next observer sits and where its hyperbola will be
centered. The rest of the chain, not yet boosted, is a faint grey tail.
After a long pause, the next observer's vector turns from grey to blue,
together with its unit timelike hyperbola, drawn in the rest frame and
centered at the dot. After a moment it is boosted by the rapidity step, its
tip sliding along that hyperbola, which stays in place while the vector
turns. As the observers are nested, the boost carries the whole grey tail
with it: the straight worldline bends at the dot. Each hyperbola ends at the
view's border.

This repeats for every further observer: the boosted blue vector turns green
as its hyperbola fades out and the dot moves over to its tip, then the next
vector turns blue, with its hyperbola, and is boosted in turn, bending the
tail again, so the boosts visibly accumulate. The grey tail is, at each
moment, the straight worldline the observer would follow if the acceleration
stopped there. After the last boost, the last vector turns green and its
hyperbola and dot fade out, leaving the whole chain of boosted vectors.

The values are written beside what they measure, in the colors of
``minkowski_rapidity``: rapidity in purple, speed in the observer's color --
here green, the boosted vectors'. As in ``minkowski_rapidity``, rapidity is
arc length along a unit hyperbola: when a vector turns blue, a purple arc
runs along its hyperbola from the lowest point -- straight above the
observer's event, where a vector at rest would point -- to the vector's tip,
showing the rapidity accumulated so far. During the boost the arc grows by
the rapidity step, under the sliding tip, and it fades out with its
hyperbola. Beside the tip, the vector's rapidity ``η`` and speed
``v = tanh(η)`` count up during the boost and then stay: ``η`` grows evenly,
by 0.50 a step, while ``v`` rises ever more slowly toward 1, and the arc,
the same 0.50 longer each time, is drawn ever longer on screen. The first
vector, never boosted, shows ``η = 0.00`` and ``v = 0.00``. The constant
acceleration itself is not written: the rapidities, growing evenly, show it.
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
    event_marker,
    fade_in,
    frame_count,
    label_position,
    label_width,
    rest_frame_observer,
    smoothstep,
)
from spacetime_lab.geometry import BLUE, GREEN, LABEL_HEIGHT, PURPLE, Label
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30
OBSERVER_COUNT = 5
RAPIDITY_STEP = 0.5
# The view: up to t = 11, so the last observer's vector, whose tip reaches
# t = 9.8, stays in it; from x = -2, so the first vector's values fit left of
# the time axis; and 12 units across both ways, keeping the grid square.
X_RANGE = (-2.0, 10.0)
T_RANGE = (-1.0, 11.0)

# The not-yet-boosted tail of the chain: a grey between the grid's and the
# axes', so it reads as faint without vanishing into the grid, and neither
# blue (the current vector) nor green (the boosted ones).
TAIL_COLOR = [150, 150, 150]

# The colors of minkowski_rapidity: rapidity purple, speed in the observer's
# color, here the boosted vectors' green.
RAPIDITY_COLOR = PURPLE
SPEED_COLOR = GREEN
# The width of one label character in coordinate units: wider than
# label_character_width gives for this view, whose average suits labels of
# digits, as these labels' letters run wider and need the margin.
LABEL_CHARACTER_WIDTH = 0.17
# How far a label sits from what it measures, in coordinate units.
LABEL_OFFSET = 0.3


# The timeline, in seconds, one round per boosted observer: the previous
# vector shows (or turns) green with a green dot at its tip, then, after
# GREEN_WAIT_SECONDS, the next vector turns from grey to blue as its
# hyperbola fades in and, after BLUE_WAIT_SECONDS, the vector is boosted over
# BOOST_SECONDS (eased). Each wait starts with its fade. Once the idea is
# set, the rounds speed up: each one runs ROUND_SPEEDS times as fast, its
# waits and boost shortened alike, while fades keep the series' length.
# After the last round, the last vector turns green and its hyperbola and dot
# fade out.
EMPTY_GRID_SECONDS = 1.0
GREEN_WAIT_SECONDS = 10.0
BLUE_WAIT_SECONDS = 2.0
BOOST_SECONDS = 3.0
END_WAIT_SECONDS = 1.0
# One speed per boosted observer's round: the last two run twice as fast.
ROUND_SPEEDS = [1.0, 1.0, 2.0, 2.0]
# Indexed by observer, like the lists below; the first observer, the rest
# frame's own, has no round.
GREEN_WAITS = [None] + [GREEN_WAIT_SECONDS / speed for speed in ROUND_SPEEDS]
BLUE_WAITS = [None] + [BLUE_WAIT_SECONDS / speed for speed in ROUND_SPEEDS]
BOOST_DURATIONS = [None] + [BOOST_SECONDS / speed for speed in ROUND_SPEEDS]
# When each observer's vector shows, or turns, green: the first one right
# after the empty grid, each later one at the end of its round -- the last
# one's being the final step.
#
# Narrated (see ``spacetime_lab.narration``), the chain and each round start
# on their cue, but never before the step before them ends, each round
# keeping its own waits and boost; and the animation ends a moment after the
# voice.
ROUND_NAMES = [None, "first_boost", "second_boost", "third_boost", "fourth_boost"]
GREEN_STARTS = [beat("chain", EMPTY_GRID_SECONDS, earliest=FADE_SECONDS)]
# When each boosted observer's vector turns blue as its hyperbola fades in,
# and when its boost starts; the first observer has neither.
BLUE_STARTS = [None]
BOOST_STARTS = [None]
for index in range(1, OBSERVER_COUNT):
    BLUE_STARTS.append(beat(ROUND_NAMES[index], GREEN_STARTS[-1] + GREEN_WAITS[index], earliest=GREEN_STARTS[-1] + FADE_SECONDS))
    BOOST_STARTS.append(BLUE_STARTS[-1] + BLUE_WAITS[index])
    GREEN_STARTS.append(BOOST_STARTS[-1] + BOOST_DURATIONS[index])
END = ending(GREEN_STARTS[-1] + FADE_SECONDS + END_WAIT_SECONDS, earliest=GREEN_STARTS[-1] + FADE_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)


# The whole chain fades in at once, with the first vector.
CHAIN_OPACITY = fade_in(GREEN_STARTS[0])
# How far each vector has turned from grey to blue, then from blue to green:
# the first one is green from the start.
BLUE_MIXES = [Keyframes(1.0)] + [fade_in(start) for start in BLUE_STARTS[1:]]
GREEN_MIXES = [Keyframes(1.0)] + [fade_in(start) for start in GREEN_STARTS[1:]]
# Each vector's values fade in as it turns blue, the first one's with the
# chain.
VALUE_OPACITIES = [CHAIN_OPACITY] + BLUE_MIXES[1:]
BOOSTS = [Keyframes(0.0)] + [
    Keyframes(0.0).hold(BOOST_STARTS[index]).to(RAPIDITY_STEP, BOOST_DURATIONS[index], ease=smoothstep)
    for index in range(1, OBSERVER_COUNT)
]


def hyperbola_opacity(index: int, seconds: float) -> float:
    """Return the opacity of a boosted observer's hyperbola: in as its vector turns blue, out as it turns green."""
    return BLUE_MIXES[index].at(seconds) * (1.0 - GREEN_MIXES[index].at(seconds))


def center_opacity(index: int, seconds: float) -> float:
    """Return the opacity of the dot at a boosted observer's event: in with the green vector ending there, out with its hyperbola."""
    shown = CHAIN_OPACITY.at(seconds) * GREEN_MIXES[index - 1].at(seconds)
    return shown * (1.0 - GREEN_MIXES[index].at(seconds))


def mix_color(start: list[int], end: list[int], mix: float) -> list[int]:
    """Return the color ``mix`` (0..1) of the way from ``start`` to ``end``."""
    return [round(a + (b - a) * mix) for a, b in zip(start, end)]


def vector_color(index: int, seconds: float) -> list[int]:
    """Return an observer's vector color: grey in the tail, blue when its turn comes, green once boosted."""
    return mix_color(mix_color(TAIL_COLOR, BLUE, BLUE_MIXES[index].at(seconds)), GREEN, GREEN_MIXES[index].at(seconds))


def observer_event(index: int) -> tuple[float, float]:
    """Return an observer's event in rest-frame coordinates, once every earlier observer is fully boosted.

    Each observer sits one proper-time unit along the previous one's time
    direction, ``(sinh(eta), cosh(eta))`` at that observer's rapidity ``eta``.
    """
    x = sum(math.sinh(RAPIDITY_STEP * step) for step in range(index))
    t = sum(math.cosh(RAPIDITY_STEP * step) for step in range(index))
    return x, t


def unit_hyperbola(x: float, t: float) -> ParametricCurve:
    """Return the unit timelike hyperbola centered at ``(x, t)``, ending at the view's border."""
    # Each end stops where it first leaves the view: through its top, or its
    # side.
    top = math.acosh(T_RANGE[1] - t)
    p_max = min(top, math.asinh(X_RANGE[1] - x))
    p_min = -min(top, math.asinh(x - X_RANGE[0]))
    return ParametricCurve(
        callback=lambda rapidity: (x + math.sinh(rapidity), t + math.cosh(rapidity)),
        p_min=p_min,
        p_max=p_max,
        steps=180,
        color=BLUE,
    )


def current_rapidity(index: int, seconds: float) -> float:
    """Return an observer's rapidity relative to the rest frame: the steps of every earlier observer, plus its own boost so far."""
    return RAPIDITY_STEP * (index - 1) + BOOSTS[index].at(seconds) if index > 0 else 0.0


def rapidity_arc(index: int, seconds: float) -> ParametricCurve | None:
    """Return the purple arc of a boosted observer's rapidity along its hyperbola, from the lowest point to the tip, or None while it is 0."""
    rapidity = current_rapidity(index, seconds)
    if rapidity <= 0.0:
        return None
    x, t = observer_event(index)
    return ParametricCurve(
        callback=lambda p: (x + math.sinh(p), t + math.cosh(p)),
        p_min=0.0,
        p_max=rapidity,
        steps=60,
        color=RAPIDITY_COLOR,
        opacity=hyperbola_opacity(index, seconds),
    )


def value_block_position(index: int, rapidity: float, text: str, height: float) -> tuple[float, float]:
    """Return where a vector's block of values sits at ``rapidity``: up and to the left of its tip.

    Up and to the left, perpendicular to the hyperbola at the tip, is the
    side the chain bends away from, and the next vector's values sit a whole
    vector further along. The first vector's, never boosted, sit left of its
    tip, off the time axis it lies on.
    """
    x, t = observer_event(index)
    away_x, away_t = (-1.0, 0.0) if index == 0 else (-math.sinh(rapidity), math.cosh(rapidity))
    return label_position(
        x + math.sinh(rapidity), t + math.cosh(rapidity), away_x, away_t,
        text, LABEL_OFFSET, LABEL_CHARACTER_WIDTH, height, X_RANGE, T_RANGE,
    )


def value_labels(index: int, seconds: float) -> list[Label]:
    """Return a vector's rapidity and speed, one line under the other, beside its tip; during a boost they follow the tip and count up."""
    rapidity = current_rapidity(index, seconds)
    texts = [f"η = {rapidity:.2f}", f"v = {math.tanh(rapidity):.2f}"]
    colors = [RAPIDITY_COLOR, SPEED_COLOR]
    widest = max(texts, key=len)
    height = len(texts) * LABEL_HEIGHT
    label_x, label_t = value_block_position(index, rapidity, widest, height)
    # A tip close to the time axis would leave its block across it: such a
    # block keeps to the left of the axis the whole time, sliding only up.
    final_x, _ = value_block_position(index, RAPIDITY_STEP * index, widest, height)
    if final_x < LABEL_OFFSET:
        label_x = min(label_x, -LABEL_OFFSET / 2 - label_width(widest, LABEL_CHARACTER_WIDTH))
    opacity = VALUE_OPACITIES[index].at(seconds)
    return [
        Label(label_x, label_t - line * LABEL_HEIGHT, text, color=color, opacity=opacity)
        for line, (text, color) in enumerate(zip(texts, colors))
    ]


def build_scene() -> tuple[Observer, list[Observer], list[ParametricCurve], list[Observer]]:
    """Build a nested chain whose children sit one proper-time unit away; return the rest frame, the observers, and the boosted observers' hyperbolas and centers."""
    observers = [
        Observer(
            tag="observer_0",
            show_time_axis=False,
            show_spatial_axis=False,
            show_proper_time_vector=True,
            proper_time_vector_color=BLUE,
        )
    ]

    for index in range(1, OBSERVER_COUNT):
        observer = Observer(
            tag=f"observer_{index}",
            x=0.0,
            t=1.0,
            show_time_axis=False,
            show_spatial_axis=False,
            show_proper_time_vector=True,
            proper_time_vector_color=BLUE,
        )
        observers[-1].sub_observers.append(observer)
        observers.append(observer)

    # Each boosted observer's hyperbola, in the rest frame, where it stays put
    # while its observer is boosted.
    hyperbolas = [unit_hyperbola(*observer_event(index)) for index in range(1, OBSERVER_COUNT)]
    # Each hyperbola's center, a green dot drawn over the vectors, at the tip
    # of the green vector and the base of the blue one.
    centers = [
        event_marker(f"center_{index}", *observer_event(index), color=GREEN)
        for index in range(1, OBSERVER_COUNT)
    ]
    scene = rest_frame_observer(
        time_axis_name="t [yr]",
        spatial_axis_name="x [ly]",
        show_light_cone=True,
        # The values beside the vectors carry the story: neither the grid
        # nor the axes' values are shown.
        show_grid=False,
        show_grid_coordinates=False,
        show_parametric_curves=True,
        parametric_curves=hyperbolas,
        sub_observers=[observers[0], *centers],
    )
    return scene, observers, hyperbolas, centers


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    rest_frame, observers, hyperbolas, centers = scene
    # The observers are nested, so each fades only its own vector:
    # an observer's opacity would also fade every later one.
    for index, observer in enumerate(observers):
        observer.proper_time_vector_opacity = CHAIN_OPACITY.at(seconds)
        observer.proper_time_vector_color = vector_color(index, seconds)
        observer.set_hyperbolic_transform(BOOSTS[index].at(seconds))
    for index, (hyperbola, center) in enumerate(zip(hyperbolas, centers), start=1):
        hyperbola.opacity = hyperbola_opacity(index, seconds)
        center.opacity = center_opacity(index, seconds)
    arcs = [rapidity_arc(index, seconds) for index in range(1, OBSERVER_COUNT)]
    rest_frame.parametric_curves = [*hyperbolas, *(arc for arc in arcs if arc is not None)]

    rest_frame.labels = [label for index in range(OBSERVER_COUNT) for label in value_labels(index, seconds)]
    return rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        title="Minkowski Uniform Acceleration",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
