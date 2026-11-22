"""The double shear's metric: the events it puts at each time and space distance from O, and B's ticks falling short of them.

Slide 2.05 read the Galilean metric off its transformation; the same works
for the double shear, time first, with c = 1, in light-years on both axes:

    [t_B; x_B] = [[1, -v_B], [-v_B, 1]] [t_A; x_A].

In time, B's vector tau, [d_tau; 0], gives t_A = d_tau / (1 - v_B^2) and
x_A = v_B d_tau / (1 - v_B^2): as v_B runs over every speed below light's,
these events trace a blue curve, t^2 - x^2 = d_tau t, one per distance. In
space, [0; d_sigma] gives t_A = v_B d_sigma / (1 - v_B^2) and x_A = d_sigma /
(1 - v_B^2): a red curve, x^2 - t^2 = d_sigma x.

Then B, first at rest: its ticks, one unit apart along its axes, sit on
the curves, at their nearest points to O. Gradually sheared to 0.6c, as
slide 3.02 draws it -- the grey grid, double-sheared -- its ticks move along
straight lines while the curves bend away: they fall short of the curves.
B's first tick in time ends at (0.6, 1), where the curve d_tau = 1 passes
at (0.94, 1.56), off by a factor 1 - v_B^2 = 0.64, which the next slide
derives. The shear that draws B and the formula that measures it disagree: going to B
and back does not return where it started; the double shear is not
reversible.

The animation follows the narration, one step at a time, with a pause after
each: the grey grid and the light cone; the blue curves, one by one, each
named, as the slide works out the time distance; the red curves likewise,
in space; then B at rest, with its axes and ticks on the curves; B
gradually sheared to 0.6c, its ticks leaving the curves; and B's ticks
pulsing, short of them.
"""

from __future__ import annotations

import math
from pathlib import Path

import light_speed_intro_1 as light

from spacetime_lab import FADE_SECONDS, AnimationRenderer, Keyframes, Observer, ParametricCurve, fade_in, frame_count, pulse, rest_frame_observer, smoothstep
from spacetime_lab.geometry import BLUE, MARKER_SIZE, METRIC_SPACE_COLOR, METRIC_TIME_COLOR, PURPLE, RED, Label
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30
# The view, for this animation and for any slide showing it: slide 3.01's,
# in light-years on both axes.
VIEW_EXTENT = light.X_RANGE[1]
X_RANGE = light.X_RANGE
T_RANGE = light.T_RANGE

TIME_COLOR = BLUE
SPACE_COLOR = RED
B_COLOR = PURPLE
B_SPEED = light.SPEED
# Where B's name is written: beside its worldline at this time, in B's own
# coordinates.
B_NAME_T = 2.5
# How much B's ticks grow as they pulse, as a fraction of their size.
TICK_PULSE_GROWTH = 1.0
# The curves' labels' size, in pixels.
NAME_SIZE = 24

# The distances drawn, curve by curve.
DISTANCES = (1, 2, 3, 4)
DISTANCE_SECONDS = 1.5

# The timeline, in seconds, following the narration; each step is followed by
# a pause for it. The diagram fades in, with the slide's double shear. In
# time: the heading, the equation, its solution, then the blue curves, one by
# one. In space: likewise, with the red curves. Then, on the slide, their
# short version; then B at rest, with its axes and ticks on the curves; B
# is gradually sheared to its velocity, and its ticks pulse, short of the
# curves; and the slide states the second problem.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice.
SHEAR_SECONDS = 5.0
DIAGRAM_START = 0.5
TIME_HEADING_START = beat("time_heading", DIAGRAM_START + FADE_SECONDS + 4.0, earliest=DIAGRAM_START + FADE_SECONDS)
TIME_EQUATION_START = beat("time_equation", TIME_HEADING_START + FADE_SECONDS + 3.0, earliest=TIME_HEADING_START + FADE_SECONDS)
TIME_SOLUTION_START = beat("time_solution", TIME_EQUATION_START + FADE_SECONDS + 5.0, earliest=TIME_EQUATION_START + FADE_SECONDS)
TIME_CURVES_START = beat("time_curves", TIME_SOLUTION_START + FADE_SECONDS + 4.0, earliest=TIME_SOLUTION_START + FADE_SECONDS)
TIME_CURVES_END = TIME_CURVES_START + len(DISTANCES) * DISTANCE_SECONDS
SPACE_HEADING_START = beat("space_heading", TIME_CURVES_END + 3.0, earliest=TIME_CURVES_END)
SPACE_EQUATION_START = beat("space_equation", SPACE_HEADING_START + FADE_SECONDS + 3.0, earliest=SPACE_HEADING_START + FADE_SECONDS)
SPACE_SOLUTION_START = beat("space_solution", SPACE_EQUATION_START + FADE_SECONDS + 5.0, earliest=SPACE_EQUATION_START + FADE_SECONDS)
SPACE_CURVES_START = beat("space_curves", SPACE_SOLUTION_START + FADE_SECONDS + 4.0, earliest=SPACE_SOLUTION_START + FADE_SECONDS)
SPACE_CURVES_END = SPACE_CURVES_START + len(DISTANCES) * DISTANCE_SECONDS
SUMMARY_START = beat("summary", SPACE_CURVES_END + 3.0, earliest=SPACE_CURVES_END)
B_START = beat("b", SUMMARY_START + FADE_SECONDS + 5.0, earliest=SUMMARY_START + FADE_SECONDS)
SHEAR_START = beat("shear", B_START + FADE_SECONDS + 4.0, earliest=B_START + FADE_SECONDS)
SHORT_START = beat("short", SHEAR_START + SHEAR_SECONDS + 0.5, earliest=SHEAR_START + SHEAR_SECONDS)
NOT_REVERSIBLE_START = beat("not_reversible", SHORT_START + FADE_SECONDS + 4.0, earliest=SHORT_START + FADE_SECONDS)
END = ending(NOT_REVERSIBLE_START + FADE_SECONDS + 6.0, earliest=NOT_REVERSIBLE_START + FADE_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)

DIAGRAM_OPACITY = fade_in(DIAGRAM_START)
B_OPACITY = fade_in(B_START)
TICK_PULSE = pulse(SHORT_START)
# B's velocity, in units of c: at rest, then gradually sheared to B_SPEED.
B_VELOCITY = Keyframes(0.0).hold(SHEAR_START).to(B_SPEED, SHEAR_SECONDS, ease=smoothstep)


def border_parameter(distance: float) -> float:
    """Return the parameter p at which the curve at ``distance`` reaches the view's border.

    Its larger coordinate is d/(1 - p^2), which equals VIEW_EXTENT at
    p = sqrt(1 - d/VIEW_EXTENT).
    """
    return math.sqrt(1.0 - abs(distance) / VIEW_EXTENT)


def time_curve(distance: float) -> ParametricCurve:
    """Return the blue curve of the events at time distance ``distance`` from O: (v d, d) / (1 - v^2), ending at the view's border."""
    p_max = border_parameter(distance)
    return ParametricCurve(
        callback=lambda p: (p * distance / (1.0 - p**2), distance / (1.0 - p**2)),
        p_min=-p_max,
        p_max=p_max,
        steps=200,
        color=METRIC_TIME_COLOR,
    )


def space_curve(distance: float) -> ParametricCurve:
    """Return the red curve of the events at space distance ``distance`` from O: (d, v d) / (1 - v^2), ending at the view's border."""
    p_max = border_parameter(distance)
    return ParametricCurve(
        callback=lambda p: (distance / (1.0 - p**2), p * distance / (1.0 - p**2)),
        p_min=-p_max,
        p_max=p_max,
        steps=200,
        color=METRIC_SPACE_COLOR,
    )


def name(x: float, t: float, text: str, color) -> Label:
    """Return the label ``text``, with math, at (x, t), at NAME_SIZE, hidden until shown."""
    return Label(x, t, text, text_size=NAME_SIZE, color=color, opacity=0.0)


def distance_opacity(start: float, index: int) -> Keyframes:
    """Return the fade-in track of the ``index``-th curve of a family starting at ``start``, one every DISTANCE_SECONDS."""
    return fade_in(start + index * DISTANCE_SECONDS)


# Each family's curves, with their names, the time ones above O, named just
# left of the time axis under the curve's lowest point, clear of B, and the
# space ones, named on the left just above the space axis's x values; and
# when each fades in.
TIME_CURVES = [(time_curve(sign * d), distance_opacity(TIME_CURVES_START, index)) for index, d in enumerate(DISTANCES) for sign in (1, -1)]
SPACE_CURVES = [(space_curve(sign * d), distance_opacity(SPACE_CURVES_START, index)) for index, d in enumerate(DISTANCES) for sign in (1, -1)]
TIME_NAMES = [(name(-1.0, d - 0.1,rf"$\mathrm{{d}}\tau = {d}$", TIME_COLOR), distance_opacity(TIME_CURVES_START, index)) for index, d in enumerate(DISTANCES)]
SPACE_NAMES = [(name(-d + 0.1, 0.6, rf"$\mathrm{{d}}\sigma = {d}$", SPACE_COLOR), distance_opacity(SPACE_CURVES_START, index)) for index, d in enumerate(DISTANCES)]


def build_scene() -> tuple[Observer, Observer]:
    """Build the scene; return the rest frame and observer B."""
    observer_b = Observer(
        tag="observer_b",
        show_time_axis=True,
        show_time_axis_ticks=True,
        time_axis_color=B_COLOR,
        show_spatial_axis=True,
        show_spatial_axis_ticks=True,
        spatial_axis_color=B_COLOR,
        labels=[Label(0.2, B_NAME_T, "B", color=B_COLOR)],
    )
    rest_frame = rest_frame_observer(
        time_axis_name="t [yr]",
        spatial_axis_name="x [ly]",
        show_light_cone=True,
        show_parametric_curves=True,
        parametric_curves=[curve for curve, _ in TIME_CURVES + SPACE_CURVES],
        labels=[label for label, _ in TIME_NAMES + SPACE_NAMES],
        sub_observers=[observer_b],
    )
    return rest_frame, observer_b


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    rest_frame, observer_b = scene
    rest_frame.opacity = DIAGRAM_OPACITY.at(seconds)
    for element, opacity in TIME_CURVES + SPACE_CURVES + TIME_NAMES + SPACE_NAMES:
        element.opacity = opacity.at(seconds)
    observer_b.opacity = B_OPACITY.at(seconds)
    # As slide 3.02 draws B: the grey grid, double-sheared.
    observer_b.set_double_shear_transform(math.atan(B_VELOCITY.at(seconds)))
    tick_size = MARKER_SIZE * (1.0 + TICK_PULSE_GROWTH * TICK_PULSE.at(seconds))
    observer_b.time_axis_tick_mark_size = observer_b.spatial_axis_tick_mark_size = tick_size
    return rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        title="Double-Shear Metric",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
