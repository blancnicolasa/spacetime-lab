"""Refine the chain of boosted vectors into the uniformly accelerated worldline.

Units use ``c = 1``. This continues ``minkowski_uniform_acceleration``, which
built a chain of unit proper-time vectors, each boosted by a rapidity step
``Δη = 0.5`` more than the one before: a constant acceleration

    a = Δη / Δτ = 0.5.

That chain is only a stepwise approximation: each vector keeps, over its
whole proper time ``Δτ``, the rapidity its observer had at its start. The
approximation improves as the steps shrink, provided the acceleration stays
the same, so the rapidity step shrinks with the proper-time step,

    Δη = a Δτ.

The k-th vector of a chain then has rapidity ``η_k = k a Δτ`` and spans
``Δτ (sinh(η_k), cosh(η_k))``. Over the same total proper time ``τ = 5`` the
chain has ``5 / Δτ`` vectors. As ``Δτ`` tends to zero, the chain tends to the
worldline of constant proper acceleration ``a`` starting at rest from the
origin,

    x(τ) = (cosh(a τ) - 1) / a,
    t(τ) = sinh(a τ) / a,

which is the hyperbola

    (x + 1 / a)^2 - t^2 = 1 / a^2

of radius ``1 / a = 2`` centered at ``(-2, 0)``.

The animation starts from the final chain of ``minkowski_uniform_acceleration``
(``Δτ = 1``, five vectors), with the constant acceleration and the current
rapidity step ``Δη`` written in the corner below the light cone, in
black, with a short comment: the acceleration in its units, 1/yr, as the
rapidity gained per year; and the step as ``a Δτ``. Then, three
times, the steps are halved: the previous chain dims, staying in view for
comparison, ``Δη`` changes, and the new chain -- 10, 20, then 40 steps -- is
drawn from the origin at a steady pace of proper time. The chains are drawn
as plain worldlines, a small dot accompanying the growing tip; the dot fades
out as its chain dims. Each chain reaches further along, closer to the exact
worldline. Finally the last chain dims too and the exact worldline, a
timelike hyperbola and so blue, is drawn along it, with its own blue dot,
which stays at its end.

Beside each growing tip, in blue like every time, stand the chain's
proper-time step ``Δτ`` and the proper time ``τ`` accumulated so far, which
goes up by ``Δτ`` each time a step is completed; for the exact worldline,
``Δτ → 0`` and ``τ`` counts up smoothly. Once a worldline is complete, the
animation pauses for the narration. When a chain dims, its dot fades out
but its values dim with it and stay beside its end, so by the end they form
a column: ``Δτ`` halving, ``τ`` always 5. The animation ends with a longer
pause.

Together the values explain why each worldline reaches further although
``τ`` stays 5: the same proper time, cut into ever finer steps, each step
bending the worldline sooner, so it runs closer to the light cone, where a
unit of proper time is drawn ever longer on screen.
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
    growing_polyline,
    label_character_width,
    label_width,
    rest_frame_observer,
)
from spacetime_lab.geometry import BLACK, BLUE, GREEN, LABEL_HEIGHT, WORLDLINE_THICKNESS, Label
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30
ACCELERATION = 0.5
PROPER_TIME = 5.0
# The proper-time step of each chain: minkowski_uniform_acceleration's, then
# halved three times.
PROPER_TIME_STEPS = [1.0, 0.5, 0.25, 0.125]
# The view: up to t = 13, so the exact worldline, which reaches (10.3, 12.1)
# after PROPER_TIME, stays in it; from x = -2 like minkowski_uniform_acceleration;
# and 14 units across both ways, keeping the grid square.
X_RANGE = (-2.0, 12.0)
T_RANGE = (-1.0, 13.0)

# The colors of minkowski_uniform_acceleration: boosted vectors green; and,
# following the series, the proper time blue, like the exact worldline, a
# timelike hyperbola. The acceleration and the rapidity step are written in
# black, with their comment: a viewer won't remember the previous slide's
# purple.
CHAIN_COLOR = GREEN
VALUES_COLOR = BLACK
TIME_COLOR = BLUE
WORLDLINE_COLOR = BLUE
# The acceleration and the rapidity step sit in the empty corner below the
# light cone.
VALUES_X = 7.0
VALUES_T = 3.0
# The spacing of their lines, a little looser than the labels' height.
VALUES_LINE_SPACING = 1.4 * LABEL_HEIGHT
# How far each formula is indented under its name, in coordinate units.
VALUES_INDENT = 0.3
# The width of one label character in coordinate units, for this view.
LABEL_CHARACTER_WIDTH = label_character_width(X_RANGE)
# How far the proper time sits left of the tip it measures, and the step
# left of the proper time, in coordinate units.
LABEL_OFFSET = 0.3
LABEL_GAP = 0.3
# The height of a line of label text in coordinate units, and the least
# vertical distance between the labels of two worldlines' ends.
LABEL_LINE_HEIGHT = 0.35
LABEL_ROW_SPACING = 0.45
# The proper time is always written with as many decimals as the finest
# step needs, so its label keeps one width as it counts up.
PROPER_TIME_DECIMALS = 3

# The timeline, in seconds. The first chain fades in, with the values, then
# NARRATION_SECONDS leave time to comment on it. Then each finer chain in
# turn: the previous chain dims as the rapidity step changes, and the new
# chain is drawn over BUILD_SECONDS, followed by its own narration. Finally
# the last chain dims and the exact worldline is drawn over BUILD_SECONDS,
# and the narration gets END_NARRATION_SECONDS more at the end.
FIRST_CHAIN_START = 0.5
BUILD_SECONDS = 4.0
NARRATION_SECONDS = 7.0
END_NARRATION_SECONDS = 5.0
# When each chain's pass starts (the previous one dims and the rapidity step
# changes) and when the chain is complete: the first one, drawn whole, once
# faded in, the others once drawn.
#
# Narrated (see ``spacetime_lab.narration``), each pass starts on its cue,
# but never before the one before it is complete; and the animation ends a
# moment after the voice.
PASS_NAMES = [None, "half_steps", "quarter_steps", "eighth_steps"]
PASS_STARTS = [FIRST_CHAIN_START]
COMPLETE_TIMES = [FIRST_CHAIN_START + FADE_SECONDS]
for name in PASS_NAMES[1:]:
    PASS_STARTS.append(beat(name, COMPLETE_TIMES[-1] + NARRATION_SECONDS, earliest=COMPLETE_TIMES[-1]))
    COMPLETE_TIMES.append(PASS_STARTS[-1] + FADE_SECONDS + BUILD_SECONDS)
EXACT_START = beat("exact", COMPLETE_TIMES[-1] + NARRATION_SECONDS, earliest=COMPLETE_TIMES[-1])
EXACT_COMPLETE_TIME = EXACT_START + FADE_SECONDS + BUILD_SECONDS
END = ending(EXACT_COMPLETE_TIME + NARRATION_SECONDS + END_NARRATION_SECONDS, earliest=EXACT_COMPLETE_TIME)
FRAME_COUNT = frame_count(END, FRAME_RATE)


# How much of each chain is drawn, from 0 to 1 of its proper time: the first
# one fades in whole, the others are drawn at a steady pace.
CHAIN_PROGRESSES = [Keyframes(1.0)] + [
    Keyframes(0.0).hold(start + FADE_SECONDS).to(1.0, BUILD_SECONDS) for start in PASS_STARTS[1:]
]
# Each chain dims when the next pass starts, the last one when the exact
# worldline comes.
DIM_STARTS = PASS_STARTS[1:] + [EXACT_START]
CHAIN_OPACITIES = [
    fade_in(PASS_STARTS[0]) if index == 0 else Keyframes(1.0)
    for index in range(len(PROPER_TIME_STEPS))
]
DIMMINGS = [dim(start) for start in DIM_STARTS]
# Each pass's rapidity step shows from its start until the next pass's:
# the old one fades out first, then the new one fades in, so they never
# overlap.
STEP_FADES_IN = [fade_in(PASS_STARTS[0])] + [fade_in(start + FADE_SECONDS) for start in PASS_STARTS[1:]]
STEP_FADES_OUT = [fade_out(start) for start in PASS_STARTS[1:]] + [Keyframes(1.0)]
ACCELERATION_OPACITY = fade_in(PASS_STARTS[0])
# Each chain's tip dot and values show from its pass's start, at the origin;
# the first chain's, drawn whole, sit at its end. When the chain dims, the
# dot fades out while the values dim with the chain and stay.
TIP_OPACITIES = [fade_in(start) for start in PASS_STARTS]
TIP_FADES_OUT = [fade_out(start) for start in DIM_STARTS]
WORLDLINE_TIP_OPACITY = fade_in(EXACT_START)
WORLDLINE_PROGRESS = Keyframes(0.0).hold(EXACT_START + FADE_SECONDS).to(1.0, BUILD_SECONDS)


def chain_points(proper_time_step: float) -> list[tuple[float, float]]:
    """Return the events of a chain, from the origin: the k-th step has rapidity ``k Δη``, with ``Δη = a Δτ``, and spans ``Δτ (sinh, cosh)`` of it."""
    rapidity_step = ACCELERATION * proper_time_step
    points = [(0.0, 0.0)]
    for index in range(round(PROPER_TIME / proper_time_step)):
        rapidity = index * rapidity_step
        x, t = points[-1]
        points.append((x + proper_time_step * math.sinh(rapidity), t + proper_time_step * math.cosh(rapidity)))
    return points


def worldline_point(tau: float) -> tuple[float, float]:
    """Return the event of the uniformly accelerated worldline at proper time ``tau``."""
    return (math.cosh(ACCELERATION * tau) - 1.0) / ACCELERATION, math.sinh(ACCELERATION * tau) / ACCELERATION


def exact_worldline(progress: float) -> ParametricCurve | None:
    """Return the uniformly accelerated worldline up to ``progress`` (0..1) of its proper time, or None before it starts."""
    if progress <= 0.0:
        return None
    return ParametricCurve(
        callback=worldline_point,
        p_min=0.0,
        p_max=progress * PROPER_TIME,
        steps=200,
        color=WORLDLINE_COLOR,
        thickness=WORLDLINE_THICKNESS,
    )


def value_labels(seconds: float) -> list[Label]:
    """Return the constant acceleration and each pass's rapidity step, each under its name, the current pass's step shown.

    Each quantity is named on a line of its own, its formula indented
    below. With c = 1 and time in years, the acceleration is in 1/yr,
    written in brackets like the axes' units: the rapidity, which has no
    unit, gained per year. The step, a Δτ, is what one step adds.
    """
    acceleration_opacity = ACCELERATION_OPACITY.at(seconds)
    formula_x = VALUES_X + VALUES_INDENT
    labels = [
        Label(VALUES_X, VALUES_T, "Acceleration:", color=VALUES_COLOR, opacity=acceleration_opacity),
        Label(formula_x, VALUES_T - VALUES_LINE_SPACING, f"a = {ACCELERATION:g} [1/yr]", color=VALUES_COLOR, opacity=acceleration_opacity),
        Label(VALUES_X, VALUES_T - 3 * VALUES_LINE_SPACING, "Rapidity gained per step:", color=VALUES_COLOR, opacity=acceleration_opacity),
    ]
    for index, proper_time_step in enumerate(PROPER_TIME_STEPS):
        opacity = STEP_FADES_IN[index].at(seconds) * STEP_FADES_OUT[index].at(seconds)
        labels.append(Label(
            formula_x, VALUES_T - 4 * VALUES_LINE_SPACING, f"Δη = a Δτ = {ACCELERATION * proper_time_step:g}",
            color=VALUES_COLOR, opacity=opacity,
        ))
    return labels


def proper_time_text(proper_time: float) -> str:
    """Return a proper time's label, always PROPER_TIME_DECIMALS decimals long."""
    return f"τ = {proper_time:.{PROPER_TIME_DECIMALS}f}"


def label_shifts() -> list[float]:
    """Return how far each worldline's labels shift down and to the left of its end: the chains', then the exact worldline's.

    The labels sit beside the worldlines' ends, whose heights draw closer as
    the chains converge. Going down from the highest, the exact worldline's,
    each label is pushed down until it lies LABEL_ROW_SPACING below the one
    above, and as far to the left, along the worldlines, which run at about
    45 degrees there, so it stays clear of its own worldline. The shift is
    the same all along the worldline's growth, so the label moves smoothly.
    """
    ends = [chain_points(step)[-1][1] for step in PROPER_TIME_STEPS] + [worldline_point(PROPER_TIME)[1]]
    shifts = [0.0] * len(ends)
    row = ends[-1]
    for index in range(len(ends) - 2, -1, -1):
        row = min(ends[index], row - LABEL_ROW_SPACING)
        shifts[index] = ends[index] - row
    return shifts


LABEL_SHIFTS = label_shifts()


def proper_time_labels(tip: tuple[float, float], step_text: str, proper_time_text: str, shift: float, opacity: float) -> list[Label]:
    """Return a worldline's proper-time step and accumulated proper time, on one line left of its tip.

    The proper time is right-aligned, so its changing value does not move
    the step. Both sit ``shift`` below the tip and as far to its left. Near
    the origin, where the line would leave the view on the left, it slides
    up and to the right instead, along the worldline's direction there, so
    it stays in view without covering the tip.
    """
    x, t = tip[0] - shift, tip[1] - shift
    proper_time_x = x - LABEL_OFFSET - label_width(proper_time_text, LABEL_CHARACTER_WIDTH)
    step_x = proper_time_x - LABEL_GAP - label_width(step_text, LABEL_CHARACTER_WIDTH)
    overflow = max(X_RANGE[0] + 0.05 - step_x, 0.0)
    label_t = t + LABEL_LINE_HEIGHT / 2 + overflow
    return [
        Label(step_x + overflow, label_t, step_text, color=TIME_COLOR, opacity=opacity),
        Label(proper_time_x + overflow, label_t, proper_time_text, color=TIME_COLOR, opacity=opacity),
    ]


def build_scene() -> tuple[Observer, list[Observer], Observer]:
    """Build the rest frame with its light cone and the tip dots; return it, the chains' dots and the worldline's.

    The chains, the worldline and the values are set each frame.
    """
    # Drawn at the top level, over the worldlines they sit on.
    chain_tips = [
        event_marker(f"chain_tip_{index}", 0.0, 0.0, color=CHAIN_COLOR)
        for index in range(len(PROPER_TIME_STEPS))
    ]
    worldline_tip = event_marker("worldline_tip", 0.0, 0.0, color=WORLDLINE_COLOR)
    rest_frame = rest_frame_observer(
        time_axis_name="t [yr]",
        spatial_axis_name="x [ly]",
        show_light_cone=True,
        # As in minkowski_uniform_acceleration: the values beside the chains
        # carry the story, so neither the grid nor the axes' values are shown.
        show_grid=False,
        show_grid_coordinates=False,
        show_line_segments=True,
        sub_observers=[*chain_tips, worldline_tip],
    )
    return rest_frame, chain_tips, worldline_tip


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    rest_frame, chain_tips, worldline_tip = scene
    segments = []
    labels = value_labels(seconds)
    for index, proper_time_step in enumerate(PROPER_TIME_STEPS):
        dimming = DIMMINGS[index].at(seconds)
        chain_segments, tip, completed = growing_polyline(
            chain_points(proper_time_step), CHAIN_PROGRESSES[index].at(seconds), CHAIN_COLOR, CHAIN_OPACITIES[index].at(seconds) * dimming,
        )
        segments += chain_segments
        chain_tips[index].set_pos(*tip)
        chain_tips[index].opacity = TIP_OPACITIES[index].at(seconds) * TIP_FADES_OUT[index].at(seconds)
        # The proper time goes up by a whole step each time one is completed.
        labels += proper_time_labels(
            tip, f"Δτ = {proper_time_step:g}", proper_time_text(completed * proper_time_step), LABEL_SHIFTS[index],
            TIP_OPACITIES[index].at(seconds) * dimming,
        )
    rest_frame.line_segments = segments

    worldline_progress = WORLDLINE_PROGRESS.at(seconds)
    worldline_tau = worldline_progress * PROPER_TIME
    worldline_tip.set_pos(*worldline_point(worldline_tau))
    worldline_tip.opacity = WORLDLINE_TIP_OPACITY.at(seconds)
    worldline = exact_worldline(worldline_progress)
    rest_frame.parametric_curves = [] if worldline is None else [worldline]
    # With no steps, the proper time counts up smoothly.
    labels += proper_time_labels(
        worldline_point(worldline_tau), "Δτ → 0", proper_time_text(worldline_tau), LABEL_SHIFTS[-1],
        WORLDLINE_TIP_OPACITY.at(seconds),
    )
    rest_frame.labels = labels
    return rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        title="Minkowski Uniform Acceleration 2",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
