"""Introduce the Galilean rapidity as a new way to measure a worldline's tilt.

In Galilean spacetime, observer A's worldline can be tilted by an angle
``alpha`` away from the time axis. Its slope is the speed

    v = tan(alpha)

As ``alpha`` approaches 90 degrees, ``v`` grows without bound. This motivates
a new kind of angle, the Galilean rapidity ``eta``, which is simply the speed
itself:

    eta = v

Unlike ``alpha``, which is capped at 90 degrees, ``eta`` runs from 0 to
infinity. It can be read directly off the diagram. The grey horizontal line
t = 1 is the set of events one unit of time from the origin, and ``eta`` is
the length along it between the time axis and A's worldline, shown in purple
with a tick every half unit.

Climb one unit of time up the time axis (in blue): in that time, A moves
sideways by the red segment. Together with A's worldline they form a right
triangle, and A's speed -- the worldline's slope -- is distance over time,
the red side over the blue one. Since the blue side is exactly one unit,
the speed is simply the red length, and the rapidity, drawn in purple over
it, is that same length:

    v = red / blue = red / 1 = eta

The Minkowski counterpart, ``minkowski_rapidity.py``, builds the same
triangle on the unit hyperbola instead, where the two sides become cosh(eta)
and sinh(eta).

Every value is written next to what it measures. The unit line fades in,
then A, whose worldline tilts to eta = 1. There the triangle is built one
piece at a time, following the narration: the blue time leg, the red
distance leg, the speed v, and finally the purple rapidity over the red
leg. A's worldline then tilts on to eta = 2: because each step of ``eta``
takes a smaller step of ``alpha``, ``eta`` grows ever faster as ``alpha``
nears 90 degrees.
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
    angle_mark,
    event_marker,
    fade_in,
    frame_count,
    label_width,
    pulse,
    rest_frame_observer,
    smoothstep,
)
from spacetime_lab.geometry import BLUE, GREEN, LABEL_HEIGHT, LABEL_TEXT_SIZE, MID_GREY, ORANGE, PURPLE, RED, Label, LineSegment
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30

OBSERVER_COLOR = GREEN
ANGLE_COLOR = ORANGE
RAPIDITY_COLOR = PURPLE
# Following the series' colors: one side of the triangle is a time, the
# other a distance.
UNIT_TIME_COLOR = BLUE
DISTANCE_COLOR = RED
# The rapidity is the highlighted quantity, a little bolder than the legs.
RAPIDITY_THICKNESS = 4
# The angle mark is an arc of the unit circle, from the time axis at
# (0, 1), where the unit curve starts too: its length is the angle in
# radians, as the purple length along the unit curve is the velocity or
# the rapidity -- a parallel left for the careful viewer to notice.
ANGLE_MARK_RADIUS = 1.0
TICK_STEP = 0.5
# A shade darker than the grid, which the Galilean unit line lies on; the
# same in both rapidity examples.
UNIT_CURVE_COLOR = MID_GREY

# The view, for this animation and for any slide showing it: wide and flat,
# as the Galilean shear is horizontal only. It holds the triangle up to
# t = 1 and the worldline's tilt to v = 2, with a strip left of the time
# axis for the values. The same x range as minkowski_rapidity, so the two
# can be stacked, their time axes aligned. The frame keeps the view's
# proportion.
X_RANGE = (-3.0, 5.5)
T_RANGE = (-0.75, 2.0)
FRAME_WIDTH = 800
FRAME_HEIGHT = round(FRAME_WIDTH * (T_RANGE[1] - T_RANGE[0]) / (X_RANGE[1] - X_RANGE[0]))

# The timeline, in seconds, following the narration: the unit line fades
# in, then A. A tilts to the first rapidity, with the angle mark. There the
# triangle is built one piece at a time, with a pause after each: the blue
# time leg, the red distance leg, the speed v, then the purple rapidity over
# the red leg, with its ticks. A then tilts on to the second rapidity, where
# it holds. The same timeline as minkowski_rapidity; lengthen the pauses to
# fit the spoken narration.
#
# Narrated (see ``spacetime_lab.narration``), it reads the same beats as
# minkowski_rapidity, by the same names, so a slide showing both keeps them
# in step with one voice.
ETA_STOPS = (1.0, 2.0)
FIRST_TILT_SECONDS = 4.0
REVEAL_PAUSE_SECONDS = 1.0
SECOND_TILT_SECONDS = 3.0
END_HOLD_SECONDS = 2.0
A_START = beat("a", FADE_SECONDS, earliest=FADE_SECONDS)
FIRST_TILT_START = beat("first_tilt", A_START + FADE_SECONDS + 1.0, earliest=A_START + FADE_SECONDS)
# The unit curve pulses as the narration says the worldline crosses it;
# the same beat as in the other rapidity example, so both pulse together.
UNIT_CURVE_START = beat("unit_curve", FIRST_TILT_START + FIRST_TILT_SECONDS, earliest=FIRST_TILT_START)
TIME_LEG_START = beat("time_leg", FIRST_TILT_START + FIRST_TILT_SECONDS + 0.5, earliest=FIRST_TILT_START + FIRST_TILT_SECONDS)
DISTANCE_LEG_START = beat("distance_leg", TIME_LEG_START + FADE_SECONDS + REVEAL_PAUSE_SECONDS, earliest=TIME_LEG_START + FADE_SECONDS)
SPEED_START = beat("speed", DISTANCE_LEG_START + FADE_SECONDS + REVEAL_PAUSE_SECONDS, earliest=DISTANCE_LEG_START + FADE_SECONDS)
RAPIDITY_START = beat("rapidity", SPEED_START + FADE_SECONDS + REVEAL_PAUSE_SECONDS, earliest=SPEED_START + FADE_SECONDS)
SECOND_TILT_START = beat("second_tilt", RAPIDITY_START + FADE_SECONDS + 1.5, earliest=RAPIDITY_START + FADE_SECONDS)


def alpha_for(eta: float) -> float:
    """Return the tilt angle, in radians, of a worldline with rapidity ``eta``."""
    return math.atan(eta)


CONTEXT_OPACITY = fade_in(0.0)
A_OPACITY = fade_in(A_START)
ANGLE_OPACITY = fade_in(FIRST_TILT_START)
TIME_LEG_OPACITY = fade_in(TIME_LEG_START)
DISTANCE_LEG_OPACITY = fade_in(DISTANCE_LEG_START)
# The speed's value shows as the worldline first tilts, when the
# narration names the speed, and pulses as it is worked out, red over blue.
SPEED_OPACITY = fade_in(FIRST_TILT_START)
SPEED_PULSE = pulse(SPEED_START)
UNIT_CURVE_PULSE = pulse(UNIT_CURVE_START)
UNIT_CURVE_PULSE_GROWTH = 1.5
SPEED_PULSE_GROWTH = 0.3
RAPIDITY_OPACITY = fade_in(RAPIDITY_START)
# The tilt angle in radians over time in seconds.
ALPHA = (
    Keyframes(0.0)
    .hold(FIRST_TILT_START)
    .to(alpha_for(ETA_STOPS[0]), FIRST_TILT_SECONDS, ease=smoothstep)
    .hold(SECOND_TILT_START - FIRST_TILT_START - FIRST_TILT_SECONDS)
    .to(alpha_for(ETA_STOPS[1]), SECOND_TILT_SECONDS, ease=smoothstep)
    .hold(END_HOLD_SECONDS)
)
END = ending(ALPHA.duration, earliest=SECOND_TILT_START + SECOND_TILT_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)

# The width of one label character in coordinate units: wider than
# label_character_width gives for this view, whose average suits labels of
# digits, as these labels' letters run wider and need the margin.
LABEL_CHARACTER_WIDTH = 0.15


class Scene:
    """The rest frame with its unit line, observer A, and the rapidity triangle."""

    def __init__(self) -> None:
        self.observer_a = Observer(
            tag="observer_a",
            show_observer_position_mark=True,
            observer_position_mark_color=OBSERVER_COLOR,
            show_time_axis=True,
            time_axis_color=OBSERVER_COLOR,
        )
        # Drawn at the top level so the dot sits on top of A's worldline and
        # the rapidity segment that both end at it.
        self.tip = event_marker("rapidity_tip", 0.0, 1.0, color=RAPIDITY_COLOR)
        # A tick every TICK_STEP of rapidity: fixed events on the unit line,
        # shown once the rapidity reaches past them.
        tick_count = math.ceil(ETA_STOPS[-1] / TICK_STEP) - 1
        self.tick_etas = [TICK_STEP * k for k in range(1, tick_count + 1)]
        self.ticks = [
            event_marker(f"rapidity_tick_{k}", eta, 1.0, color=RAPIDITY_COLOR)
            for k, eta in enumerate(self.tick_etas)
        ]
        # The events one unit of time from the origin.
        self.unit_line = ParametricCurve(
            callback=lambda x: (x, 1.0),
            p_min=X_RANGE[0],
            p_max=X_RANGE[1],
            color=UNIT_CURVE_COLOR,
        )
        self.unit_line_thickness = self.unit_line.thickness
        # No grid coordinates: every value is written beside what it measures.
        self.rest_frame = rest_frame_observer(
            time_axis_name="t [h]",
            spatial_axis_name="x [km]",
            # Below the axis, clear of alpha's value, left of the origin.
            x_coordinates_below_axis=True,
            show_line_segments=True,
            sub_observers=[self.observer_a, *self.ticks, self.tip],
        )

    def update(self, seconds: float) -> None:
        """Tilt A's worldline and refresh the triangle, ticks and labels for ``seconds``."""
        alpha = ALPHA.at(seconds)
        eta = math.tan(alpha)
        v = eta
        context_opacity = CONTEXT_OPACITY.at(seconds)
        a_opacity = A_OPACITY.at(seconds)
        angle_opacity = ANGLE_OPACITY.at(seconds)
        time_leg_opacity = TIME_LEG_OPACITY.at(seconds)
        distance_leg_opacity = DISTANCE_LEG_OPACITY.at(seconds)
        speed_opacity = SPEED_OPACITY.at(seconds)
        rapidity_opacity = RAPIDITY_OPACITY.at(seconds)

        self.unit_line.opacity = context_opacity
        self.unit_line.thickness = self.unit_line_thickness * (1.0 + UNIT_CURVE_PULSE_GROWTH * UNIT_CURVE_PULSE.at(seconds))
        self.observer_a.opacity = a_opacity
        self.observer_a.set_shear_transform(alpha)
        self.tip.set_pos(eta, 1.0)
        self.tip.opacity = rapidity_opacity
        for tick, tick_eta in zip(self.ticks, self.tick_etas):
            tick.opacity = rapidity_opacity if eta > tick_eta + 1e-6 else 0.0

        # The legs of the triangle: the unit of time up the time axis, and
        # the distance across to the tip, with the rapidity drawn exactly
        # over it once it appears. A zero-length leg is left out.
        legs = [LineSegment(0.0, 0.0, 0.0, 1.0, color=UNIT_TIME_COLOR, opacity=time_leg_opacity)]
        if eta > 0.0:
            legs += [
                LineSegment(0.0, 1.0, eta, 1.0, color=DISTANCE_COLOR, opacity=distance_leg_opacity),
                LineSegment(0.0, 1.0, eta, 1.0, color=RAPIDITY_COLOR, thickness=RAPIDITY_THICKNESS, opacity=rapidity_opacity),
            ]
        self.rest_frame.line_segments = legs
        self.rest_frame.parametric_curves = [self.unit_line]
        # The angle mark is empty at alpha = 0.
        if alpha > 0.0:
            # A small arc from the time axis to A's worldline marking alpha.
            mark, _ = angle_mark((0.0, 1.0), (math.sin(alpha), math.cos(alpha)), ANGLE_MARK_RADIUS, color=ANGLE_COLOR, opacity=angle_opacity)
            self.rest_frame.parametric_curves.append(mark)

        unit_text = "1 h"
        distance_text = f"{eta:.2f} km"
        v_text = f"v = {v:.2f} km/h"
        speed_size = round(LABEL_TEXT_SIZE * (1.0 + SPEED_PULSE_GROWTH * SPEED_PULSE.at(seconds)))
        alpha_text = f"α = {alpha:.2f} rad"
        # Every value beside what it measures, where no line of the triangle
        # passes at any tilt, as in minkowski_rapidity. Left of the time
        # axis: the distance just above its leg, clear of the unit line, the unit
        # of time halfway up
        # its leg, and alpha next to the origin, where its mark is. Right of
        # the tip, outside the triangle: eta. And beside A's worldline below
        # the origin: v. "A" sits just below the spatial axis, right of the
        # origin, which the worldline's lower half (going left) never
        # crosses.
        left_of_axis = -0.2
        self.rest_frame.labels = [
            Label(0.5, -0.1, "A", color=OBSERVER_COLOR, opacity=a_opacity),
            Label(left_of_axis - label_width(distance_text, LABEL_CHARACTER_WIDTH), 1.0 + LABEL_HEIGHT + 0.05, distance_text, color=DISTANCE_COLOR, opacity=distance_leg_opacity),
            Label(left_of_axis - label_width(unit_text, LABEL_CHARACTER_WIDTH), 0.5 + LABEL_HEIGHT / 2, unit_text, color=UNIT_TIME_COLOR, opacity=time_leg_opacity),
            Label(left_of_axis - label_width(alpha_text, LABEL_CHARACTER_WIDTH), LABEL_HEIGHT - 0.05, alpha_text, color=ANGLE_COLOR, opacity=angle_opacity),
            Label(eta + 0.3, 1.0 - 0.1, v_text, color=OBSERVER_COLOR, opacity=speed_opacity, text_size=speed_size),
        ]


def build_scene() -> Scene:
    """Build the scene, to drive with ``update_scene``."""
    return Scene()


def update_scene(scene: Scene, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    scene.update(seconds)
    return scene.rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        width=FRAME_WIDTH,
        height=FRAME_HEIGHT,
        title="Galilean Rapidity",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
