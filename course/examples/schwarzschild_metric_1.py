"""Show that the 1+1D Schwarzschild metric depends on position, not on time.

A single observer -- a cursor -- carries its own unit proper-time and
unit proper-distance hyperbolas, drawn using the local metric scale
``sqrt(g_00(x))`` at wherever the cursor currently sits (see
``spacetime_lab.schwarzschild``). The cursor is never boosted; only its
position changes, so any change in the hyperbolas' shape can only come from
a change in the metric itself.

The cursor's mark fades in, then its hyperbolas, and the cursor then goes
around a rectangle whose sides alternate between moving in time only and
moving in space only, so each side isolates one dependence:

1. From ``(x=9, t=3)`` up to ``(x=9, t=6)``, in time only. The hyperbolas
   do not change shape at all, because ``g_00`` does not depend on ``t``.
2. From ``(x=9, t=6)`` toward the horizon at ``x = 1``, pausing halfway at
   ``x = 3`` and stopping at ``x = 1.1``. Far from the horizon the
   hyperbolas barely change; close to it they change dramatically: the
   timelike one balloons (one unit of proper time corresponds to a much
   larger coordinate-time step near the horizon) while the spacelike one
   shrinks (one unit of proper distance corresponds to a much smaller
   coordinate-x step). The near-horizon part is slower, to follow it.
3. From ``(x=1.1, t=6)`` down to ``(x=1.1, t=3)``, in time only: even this
   close to the horizon, the stretched hyperbolas keep their shape.
4. Back out to ``(x=9, t=3)``, pausing again at ``x = 3``, undoing the
   change of step 2 and confirming that it depends on x alone.

The animation follows the narration of slide 4.02, one step at a time: the
grid, its axes named, time t and the distance r from the center, both in
units of the Schwarzschild radius; the horizon, fading in and pulsing,
named; then the metric, its mark and hyperbolas; then its moves, each leg
on its cue -- up in time, toward the horizon, and back. Last, the vertical
line through the metric's mark, at ``x = 9``, fades in, pulses and stays
emphasized, and the metric moves up along it, its shape unchanged all the
way: the same metric all along a line that is yet not straight.
"""

from __future__ import annotations

from pathlib import Path

from spacetime_lab import (
    FADE_SECONDS,
    PULSE_SECONDS,
    AnimationRenderer,
    DiagramOrientation,
    Keyframes,
    Observer,
    ease_in_out,
    fade_in,
    label_character_width,
    label_width,
    pulse,
    rest_frame_observer,
    smoothstep,
)
from spacetime_lab.geometry import BLACK, BLUE, GREEN, LIGHT_GREY, RED, WORLDLINE_THICKNESS, Label, spacelike_hyperbola, timelike_hyperbola
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30

HORIZON_X = 1.0
HYPERBOLA_EXTENT = 2
# Both ends of every hyperbola branch fade out over the last 20% of its
# length, so the branches read as continuing past what is drawn.
HYPERBOLA_FADE = 0.2
HYPERBOLA_STYLE = {"p_min": -HYPERBOLA_EXTENT, "p_max": HYPERBOLA_EXTENT, "fade_start": HYPERBOLA_FADE, "fade_end": HYPERBOLA_FADE}

A_COLOR = GREEN
TIME_COLOR = BLUE
SPACE_COLOR = RED
HORIZON_COLOR = BLACK

# A fixed, square view, so every change on screen comes from the metric
# rather than from the view zooming. Near the horizon the timelike
# hyperbola's faded ends run past the top and bottom of it.
# A margin below the space axis and right of the time axis, wide enough
# for the time axis's name there, clear of the horizon on its other side.
VIEW_RANGE = (-1.4, 15.0)
# The view, for this animation and for any slide showing it.
X_RANGE = VIEW_RANGE
T_RANGE = VIEW_RANGE
# The horizon (small x) sits on the right, with x growing away from it.
ORIENTATION = DiagramOrientation.SPACETIME_X_INC_LEFT

# A rectangular path: every leg is axis-aligned, alternating pure-time and
# pure-x motion, so every leg in isolation demonstrates one dependence.
POINT_A = (9.0, 3.0)  # start/end
POINT_B = (9.0, 6.0)
POINT_C = (1.1, 6.0)
POINT_D = (1.1, 3.0)
# The moves toward and away from the horizon pause here, splitting the far
# part, where the hyperbolas barely change, from the near part, where they
# change the most.
HALFWAY_X = 3.0
HALFWAY_IN = (HALFWAY_X, POINT_B[1])
HALFWAY_OUT = (HALFWAY_X, POINT_D[1])

MOVE_SECONDS = 3.0
HOLD_SECONDS = 1.0

# The axes' names, with their units: the Schwarzschild radius, where the
# horizon is, sets both.
TIME_AXIS_NAME = "$t$ [$r_s$]"
SPACE_AXIS_NAME = "$r$ [$r_s$]"
HORIZON_NAME = "event horizon"
# How much the horizon thickens at the height of its pulse.
HORIZON_PULSE_THICKENING = 1.0
# The vertical line, emphasized at the end, and how much it thickens at
# the height of its pulse.
VERTICAL_COLOR = GREEN
VERTICAL_PULSE_THICKENING = 1.0
# Where the metric ends, moved up along the vertical line, and how long the
# move takes.
POINT_TOP = (POINT_A[0], 10.0)
UP_SECONDS = 2 * MOVE_SECONDS

# The timeline, in seconds, following the narration; each step is followed
# by a pause for it. The grid shows from the start. Then the horizon fades
# in and pulses, named; then the metric, its mark, then its hyperbolas; then
# its legs: up in time; toward the horizon, pausing halfway; and back, down
# in time and out again, pausing halfway. Then, while the narration turns
# to straight lines, the vertical line through the metric fades in and
# pulses, and the metric moves up along it.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice.
HALFWAY_HOLD_SECONDS = 2.0
NEAR_HORIZON_MOVE_SECONDS = MOVE_SECONDS + 2.0
NEAR_HORIZON_MOVE_EASE = ease_in_out(power=3.0)
TOWARD_SECONDS = MOVE_SECONDS + HALFWAY_HOLD_SECONDS + NEAR_HORIZON_MOVE_SECONDS
BACK_SECONDS = MOVE_SECONDS + HOLD_SECONDS + NEAR_HORIZON_MOVE_SECONDS + HALFWAY_HOLD_SECONDS + MOVE_SECONDS
HORIZON_START = beat("horizon", 6.0, earliest=0.5)
METRIC_START = beat("metric", HORIZON_START + PULSE_SECONDS + 3.0, earliest=HORIZON_START + FADE_SECONDS)
HYPERBOLAS_START = METRIC_START + FADE_SECONDS
IN_TIME_START = beat("in_time", HYPERBOLAS_START + FADE_SECONDS + 2.0, earliest=HYPERBOLAS_START + FADE_SECONDS)
TOWARD_START = beat("toward", IN_TIME_START + MOVE_SECONDS + HOLD_SECONDS, earliest=IN_TIME_START + MOVE_SECONDS)
BACK_START = beat("back", TOWARD_START + TOWARD_SECONDS + HOLD_SECONDS, earliest=TOWARD_START + TOWARD_SECONDS)
STRAIGHT_START = beat("straight", BACK_START + BACK_SECONDS + 2.0, earliest=BACK_START)
VERTICAL_START = beat("vertical", STRAIGHT_START + 4.0, earliest=max(STRAIGHT_START + FADE_SECONDS, BACK_START + BACK_SECONDS))
UP_START = VERTICAL_START + PULSE_SECONDS
END = ending(UP_START + UP_SECONDS + HOLD_SECONDS, earliest=UP_START + UP_SECONDS)

HORIZON_OPACITY = fade_in(HORIZON_START)
HORIZON_PULSE = pulse(HORIZON_START + FADE_SECONDS)
CURSOR_OPACITY = fade_in(METRIC_START)
HYPERBOLAS_OPACITY = fade_in(HYPERBOLAS_START)
VERTICAL_OPACITY = fade_in(VERTICAL_START)
VERTICAL_PULSE = pulse(VERTICAL_START + FADE_SECONDS)
# The horizon's name fades out as the metric leaves halfway for the horizon,
# its squeezed hyperbolas running where the name is, and back in once the
# metric is halfway out again.
NAME_OUT_START = TOWARD_START + MOVE_SECONDS + HALFWAY_HOLD_SECONDS
NAME_IN_START = BACK_START + MOVE_SECONDS + HOLD_SECONDS + NEAR_HORIZON_MOVE_SECONDS
HORIZON_NAME_OPACITY = (
    Keyframes(1.0)
    .hold(NAME_OUT_START)
    .to(0.0, FADE_SECONDS, ease=smoothstep)
    .hold(NAME_IN_START - NAME_OUT_START - FADE_SECONDS)
    .to(1.0, FADE_SECONDS, ease=smoothstep)
)

# The cursor's (x, t) over time in seconds, each leg on its beat, holding
# longer halfway to and from the horizon. Every move eases in and out, so the
# cursor starts and stops smoothly; the near-horizon moves, between HALFWAY_X
# and the horizon, are slower and ease more strongly, lingering where the
# hyperbolas change the most. Raise the power for an even stronger ease.
CURSOR_PATH = (
    Keyframes(POINT_A)
    .hold(IN_TIME_START)
    .to(POINT_B, MOVE_SECONDS, ease=smoothstep)
    .hold(TOWARD_START - IN_TIME_START - MOVE_SECONDS)
    .to(HALFWAY_IN, MOVE_SECONDS, ease=smoothstep)
    .hold(HALFWAY_HOLD_SECONDS)
    .to(POINT_C, NEAR_HORIZON_MOVE_SECONDS, ease=NEAR_HORIZON_MOVE_EASE)
    .hold(BACK_START - TOWARD_START - TOWARD_SECONDS)
    .to(POINT_D, MOVE_SECONDS, ease=smoothstep)
    .hold(HOLD_SECONDS)
    .to(HALFWAY_OUT, NEAR_HORIZON_MOVE_SECONDS, ease=NEAR_HORIZON_MOVE_EASE)
    .hold(HALFWAY_HOLD_SECONDS)
    .to(POINT_A, MOVE_SECONDS, ease=smoothstep)
    .hold(UP_START - BACK_START - BACK_SECONDS)
    .to(POINT_TOP, UP_SECONDS, ease=smoothstep)
)
FRAME_COUNT = round(END * FRAME_RATE)


def position_at(frame: int) -> tuple[float, float]:
    """Return the cursor's (x, t) at a given frame."""
    return CURSOR_PATH.at(frame / FRAME_RATE)


class Scene:
    """Container for the cursor observer and the static background."""

    def __init__(self) -> None:

        # The horizon's name, left of its line on screen, x growing leftward,
        # a little below the time axis's name, which sits just right of it.
        name_x = label_width(HORIZON_NAME, label_character_width(X_RANGE)) + 0.25
        self.horizon_name = Label(name_x, T_RANGE[1] - 1.4, HORIZON_NAME, color=HORIZON_COLOR)
        self.horizon = Observer(
            tag="horizon",
            x=HORIZON_X,
            show_line_segments=True,
            show_time_axis=True,
            time_axis_color=HORIZON_COLOR,
            labels=[self.horizon_name],
        )
        # The vertical line through the metric's mark, drawn under it.
        self.vertical = Observer(
            tag="vertical",
            x=POINT_A[0],
            show_line_segments=True,
            show_time_axis=True,
            time_axis_color=VERTICAL_COLOR,
        )
        self.cursor = Observer(
            tag="cursor",
            show_observer_position_mark=True,
            observer_position_mark_color=A_COLOR,
            show_parametric_curves=True,
            # Unit hyperbolas in flat, local proper-frame units, both branches
            # (a = +1 and a = -1). Left unscaled: set_schwarzschild_transform
            # puts the local metric scale into the cursor's boost_matrix.
            parametric_curves=[
                timelike_hyperbola(1.0, TIME_COLOR, **HYPERBOLA_STYLE),
                timelike_hyperbola(-1.0, TIME_COLOR, **HYPERBOLA_STYLE),
                spacelike_hyperbola(1.0, SPACE_COLOR, **HYPERBOLA_STYLE),
                spacelike_hyperbola(-1.0, SPACE_COLOR, **HYPERBOLA_STYLE),
            ],
        )
        # The axes' names, placed here, x growing leftward: the time axis's
        # at its top, right of it on screen, in the margin, clear of the
        # horizon; the r axis's at its far end, the view's left edge, below
        # the axis.
        axis_names = [
            Label(-0.12, T_RANGE[1] - 0.3, TIME_AXIS_NAME),
            Label(X_RANGE[1] - 0.3, -0.25, SPACE_AXIS_NAME),
        ]
        self.rest_frame = rest_frame_observer(
            show_axis_names=False,
            labels=axis_names,
            show_labels=True,
            show_grid_coordinates=True,
            grid_coordinates_color=LIGHT_GREY,
            sub_observers=[self.horizon, self.vertical, self.cursor],
        )

    def update(self, frame: int) -> None:
        x, t = position_at(frame)
        assert x > HORIZON_X, "cursor reached the horizon; keep POINT_C/POINT_D outside x = 1"
        self.cursor.set_pos(x, t)
        self.cursor.set_schwarzschild_transform(boost=0.0, x0=x)
        seconds = frame / FRAME_RATE
        self.horizon.opacity = HORIZON_OPACITY.at(seconds)
        self.horizon_name.opacity = HORIZON_NAME_OPACITY.at(seconds)
        self.horizon.time_axis_thickness = WORLDLINE_THICKNESS * (1.0 + HORIZON_PULSE_THICKENING * HORIZON_PULSE.at(seconds))
        self.vertical.opacity = VERTICAL_OPACITY.at(seconds)
        self.vertical.time_axis_thickness = WORLDLINE_THICKNESS * (1.0 + VERTICAL_PULSE_THICKENING * VERTICAL_PULSE.at(seconds))
        self.cursor.opacity = CURSOR_OPACITY.at(seconds)
        for curve in self.cursor.parametric_curves:
            curve.opacity = HYPERBOLAS_OPACITY.at(seconds)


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
        title="Schwarzschild Metric Over Spacetime",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
