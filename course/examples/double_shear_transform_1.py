"""Illustrate the symmetric double-shear transformation: it keeps the light cone, but not the scale.

The double shear is the natural first try at a transformation that keeps the
light cone: the Galilean shear, applied to time as well as to space. For a
velocity ``v``, in units of c (c = 1, in light-years on both axes), it is

    t' = t - v*x
    x' = x - v*t

The two light-ray directions are the lines ``t = x`` and ``t = -x``; a double
shear maps each of these lines onto itself, although it changes its scale,
by ``1 - v`` along one and ``1 + v`` along the other.

An inertial observer B moves at 0.6c, over the fixed grey grid and the
fixed light cone; once the double shear is written, B's purple grid
appears: the grey grid, double-sheared. Counter-sheared until its worldline stands vertical -- the
view from B -- B's grid is square again, but too small: its lines are
1 - v^2 = 0.64 light-years apart, where the grey grid's are 1. On the
vertical axis, B's ticks fall at 0.64, 1.28, 1.92, ... between the grey
grid's lines at 1, 2, 3. The double shear is not the right transformation
for spacetime: scaling is its first problem, and a second one is coming.

The animation follows the narration, one step at a time, with a pause after
each: B fades in; then, on the slide, the double shear's formula; then
B's grid; then the view counter-shears until B stands vertical; and B's
ticks pulse against the grey grid's lines.
"""

from __future__ import annotations

import math
from pathlib import Path

import light_speed_intro_1 as light

from spacetime_lab import (
    FADE_SECONDS,
    AnimationRenderer,
    Keyframes,
    Observer,
    fade_in,
    frame_count,
    pulse,
    rest_frame_observer,
    smoothstep,
)
from spacetime_lab.geometry import MARKER_SIZE, PURPLE, Label
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30
# The view, for this animation and for any slide showing it: slide 3.01's,
# in light-years on both axes.
X_RANGE = light.X_RANGE
T_RANGE = light.T_RANGE

# B's identity color and velocity, in units of c, as on slide 3.01.
B_COLOR = PURPLE
B_SPEED = light.SPEED
# Where B's name is written: beside its worldline at this time, in B's own
# coordinates.
B_NAME_T = 2.5
# B's grid, twice as thick as the grey one, as on slide 2.03.
B_GRID_THICKNESS = 2
# How much B's ticks grow as they pulse, as a fraction of their size.
TICK_PULSE_GROWTH = 1.0

# The timeline, in seconds, following the narration; each step is followed by
# a pause for it. B fades in; then, on the slide, the double shear's
# formula; then B's grid; then the view counter-shears until B stands
# vertical, and B's ticks pulse against the grey grid's lines.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice.
COUNTER_SECONDS = 4.0
B_START = 0.5
DOUBLE_SHEAR_START = beat("double_shear", B_START + FADE_SECONDS + 4.0, earliest=B_START + FADE_SECONDS)
GRID_START = beat("grid", DOUBLE_SHEAR_START + FADE_SECONDS + 5.0, earliest=DOUBLE_SHEAR_START + FADE_SECONDS)
COUNTER_START = beat("counter", GRID_START + FADE_SECONDS + 5.0, earliest=GRID_START + FADE_SECONDS)
NOT_EXPECTED_START = beat("not_expected", COUNTER_START + COUNTER_SECONDS + 1.0, earliest=COUNTER_START + COUNTER_SECONDS)
SCALING_START = beat("scaling", NOT_EXPECTED_START + FADE_SECONDS + 4.0, earliest=NOT_EXPECTED_START + FADE_SECONDS)
SECOND_PROBLEM_START = beat("second_problem", SCALING_START + FADE_SECONDS + 5.0, earliest=SCALING_START + FADE_SECONDS)
END = ending(SECOND_PROBLEM_START + FADE_SECONDS + 4.0, earliest=SECOND_PROBLEM_START + FADE_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)

B_OPACITY = fade_in(B_START)
GRID_OPACITY = fade_in(GRID_START)
# The view's double-shear angle: at rest, then counter-sheared to B's view.
VIEW_ANGLE = Keyframes(0.0).hold(COUNTER_START).to(-math.atan(B_SPEED), COUNTER_SECONDS, ease=smoothstep)
TICK_PULSE = pulse(SCALING_START)


def build_scene() -> tuple[Observer, Observer, Observer, Observer]:
    """Build the scene; return the rest frame, the view, observer B, and B's grid."""
    # B's grid, in B's frame, fading in on its own.
    b_grid = Observer(tag="b_grid", show_grid=True, grid_color=B_COLOR, grid_thickness=B_GRID_THICKNESS)
    observer_b = Observer(
        tag="observer_b",
        sub_observers=[b_grid],
        show_time_axis=True,
        show_time_axis_ticks=True,
        time_axis_color=B_COLOR,
        labels=[Label(0.2, B_NAME_T, "B", color=B_COLOR)],
    )
    observer_b.set_double_shear_transform(math.atan(B_SPEED))
    # The view, double-sheared as a whole: B's frame inside it.
    view = Observer(tag="view", sub_observers=[observer_b])
    # The light cone, in the rest frame: the double shear maps each light ray
    # onto itself, so the cone stays put, whole, however it rescales the rays.
    rest_frame = rest_frame_observer(time_axis_name="t [yr]", spatial_axis_name="x [ly]", show_light_cone=True, sub_observers=[view])
    return rest_frame, view, observer_b, b_grid


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    rest_frame, view, observer_b, b_grid = scene
    observer_b.opacity = B_OPACITY.at(seconds)
    b_grid.opacity = GRID_OPACITY.at(seconds)
    observer_b.time_axis_tick_mark_size = MARKER_SIZE * (1.0 + TICK_PULSE_GROWTH * TICK_PULSE.at(seconds))
    view.set_double_shear_transform(VIEW_ANGLE.at(seconds))
    return rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        title="Double-Shear Spacetime Transformation",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
