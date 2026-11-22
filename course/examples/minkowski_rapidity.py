"""Introduce the Minkowski rapidity as the natural measure of a worldline's tilt.

This is the Minkowski counterpart of ``galilean_rapidity.py``. Observer A's
worldline is again tilted by an angle ``alpha`` away from the time axis, with
slope

    v = tan(alpha)

In Minkowski spacetime ``v`` can never reach the speed of light, so ``alpha``
is now capped at 45 degrees, the light cone. The rapidity ``eta`` is the
Minkowski-native measure of the same tilt, and it still runs from 0 to
infinity.

In the Galilean animation, ``eta`` was the length of the horizontal segment
at t = 1 between the time axis and A's worldline. The horizontal line t = 1 is
the set of events one unit of time from the origin; in Minkowski spacetime
that set is the unit hyperbola t^2 - x^2 = 1, drawn in light grey. ``eta`` is
the length of the arc of that hyperbola between the time axis and A's
worldline, shown in purple, with a tick every half unit along it. The arc
ends where it meets A's worldline, at the event (sinh(eta), cosh(eta)).

The blue segment along the time axis and the red segment across to that
event have lengths cosh(eta) and sinh(eta): the first is a time, the second
a distance. Together with A's worldline they form a right triangle, and A's
speed -- the worldline's slope -- is its opposite side over its adjacent
side:

    v = sinh(eta) / cosh(eta) = tanh(eta)

In the Galilean triangle the same two sides were eta and 1, so v = eta; here
the unit side stretches to cosh(eta) and the other becomes sinh(eta).

Every value is written next to what it measures. The light cone and the
unit hyperbola fade in, then A, whose worldline tilts to eta = 1. There the
triangle is built one piece at a time, following the narration: the blue
time leg, the red distance leg, the speed v, and finally the purple arc,
the rapidity. For slow motion the arc and the red leg are nearly equal,
which is why eta counts as a measure of speed. A's worldline then tilts on
to eta = 2: as ``alpha`` approaches the light cone, the speed saturates below
1 while ``eta`` keeps growing, and the ticks, equal steps of the hyperbola's
own length, grow ever longer on screen.
"""

from __future__ import annotations

import math
from pathlib import Path

from spacetime_lab import (
    frame_count,
    FADE_SECONDS,
    AnimationRenderer,
    Keyframes,
    Observer,
    angle_mark,
    event_marker,
    fade_in,
    label_width,
    pulse,
    rest_frame_observer,
    smoothstep,
)
from spacetime_lab.geometry import BLUE, GREEN, LABEL_HEIGHT, LABEL_TEXT_SIZE, MID_GREY, ORANGE, PURPLE, RED, Label, LineSegment, timelike_hyperbola
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30

OBSERVER_COLOR = GREEN
ANGLE_COLOR = ORANGE
RAPIDITY_COLOR = PURPLE
# Following the series' colors: cosh(eta) is a time, sinh(eta) a distance.
COSH_COLOR = BLUE
SINH_COLOR = RED
# The rapidity arc is the highlighted quantity, a little bolder than the legs.
ARC_THICKNESS = 4
# The angle mark is an arc of the unit circle, from the time axis at
# (0, 1), where the unit curve starts too: its length is the angle in
# radians, as the purple length along the unit curve is the velocity or
# the rapidity -- a parallel left for the careful viewer to notice.
ANGLE_MARK_RADIUS = 1.0
TICK_STEP = 0.5
UNIT_HYPERBOLA_EXTENT = 2.4  # reaches t = cosh(2.4) = 5.5, the top of the view
# A shade darker than the grid, which the Galilean unit line lies on; the
# same in both rapidity examples.
UNIT_CURVE_COLOR = MID_GREY

# The view, for this animation and for any slide showing it: the upper
# right, where the triangle and the arc grow, with a strip left of the time
# axis for the values and room below the origin for the space axis. The
# same x range as galilean_rapidity, so the two can be stacked, their time
# axes aligned. The frame keeps the view's proportion.
X_RANGE = (-3.0, 5.5)
T_RANGE = (-0.75, 4.5)
FRAME_WIDTH = 800
FRAME_HEIGHT = round(FRAME_WIDTH * (T_RANGE[1] - T_RANGE[0]) / (X_RANGE[1] - X_RANGE[0]))

# The timeline, in seconds, following the narration: the light cone and unit
# hyperbola fade in, then A. A tilts to the first rapidity, with the angle
# mark. There the triangle is built one piece at a time, with a pause after
# each: the blue time leg, the red distance leg, the speed v, then the purple
# rapidity arc with its ticks. A then tilts on to the second rapidity, where
# it holds. Lengthen the pauses to fit the spoken narration.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice.
ETA_STOPS = (1.0, 2.0)
FIRST_TILT_SECONDS = 4.0
REVEAL_PAUSE_SECONDS = 1.0
SECOND_TILT_SECONDS = 3.0
END_HOLD_SECONDS = 2.0
# In a slide's introduction, the unit hyperbola pulses as the narration
# names hyperbolas; without narration, at the start.
HYPERBOLAS_START = beat("hyperbolas", FADE_SECONDS, earliest=0.0)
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
    return math.atan(math.tanh(eta))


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
HYPERBOLA_PULSE = pulse(HYPERBOLAS_START)
HYPERBOLA_PULSE_GROWTH = 1.5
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
# Where the speed's value sits, beside A's worldline, near the view's top.
V_LABEL_T = 4.2
V_LABEL_MIN_X = 0.25


class Scene:
    """The rest frame with its light cone and unit hyperbola, observer A, and the rapidity triangle."""

    def __init__(self) -> None:
        self.light_cone = Observer(tag="light_cone", show_light_cone=True)
        self.observer_a = Observer(
            tag="observer_a",
            show_observer_position_mark=True,
            observer_position_mark_color=OBSERVER_COLOR,
            show_time_axis=True,
            time_axis_color=OBSERVER_COLOR,
        )
        # Drawn at the top level so the dot sits on top of A's worldline, the
        # arc and the sinh leg that all end at it.
        self.tip = event_marker("rapidity_tip", 0.0, 1.0, color=RAPIDITY_COLOR)
        # A tick every TICK_STEP of rapidity: fixed events on the hyperbola,
        # shown once the arc reaches past them.
        tick_count = math.ceil(ETA_STOPS[-1] / TICK_STEP) - 1
        self.tick_etas = [TICK_STEP * k for k in range(1, tick_count + 1)]
        self.ticks = [
            event_marker(f"rapidity_tick_{k}", math.sinh(eta), math.cosh(eta), color=RAPIDITY_COLOR)
            for k, eta in enumerate(self.tick_etas)
        ]
        self.unit_hyperbola = timelike_hyperbola(
            1.0,
            UNIT_CURVE_COLOR,
            p_min=-UNIT_HYPERBOLA_EXTENT,
            p_max=UNIT_HYPERBOLA_EXTENT,
        )
        self.unit_hyperbola_thickness = self.unit_hyperbola.thickness
        # No grid coordinates: every value is written beside what it measures.
        self.rest_frame = rest_frame_observer(
            time_axis_name="t [yr]",
            spatial_axis_name="x [ly]",
            # Below the axis, clear of alpha's value, left of the origin.
            x_coordinates_below_axis=True,
            show_line_segments=True,
            sub_observers=[self.light_cone, self.observer_a, *self.ticks, self.tip],
        )

    def update(self, seconds: float) -> None:
        """Tilt A's worldline and refresh the triangle, arc, ticks and labels for ``seconds``."""
        alpha = ALPHA.at(seconds)
        eta = math.atanh(math.tan(alpha))
        sinh_eta, cosh_eta = math.sinh(eta), math.cosh(eta)
        v = math.tanh(eta)
        context_opacity = CONTEXT_OPACITY.at(seconds)
        a_opacity = A_OPACITY.at(seconds)
        angle_opacity = ANGLE_OPACITY.at(seconds)
        time_leg_opacity = TIME_LEG_OPACITY.at(seconds)
        distance_leg_opacity = DISTANCE_LEG_OPACITY.at(seconds)
        speed_opacity = SPEED_OPACITY.at(seconds)
        rapidity_opacity = RAPIDITY_OPACITY.at(seconds)

        self.light_cone.opacity = context_opacity
        self.unit_hyperbola.opacity = context_opacity
        self.unit_hyperbola.thickness = self.unit_hyperbola_thickness * (
            1.0 + HYPERBOLA_PULSE_GROWTH * HYPERBOLA_PULSE.at(seconds) + UNIT_CURVE_PULSE_GROWTH * UNIT_CURVE_PULSE.at(seconds)
        )
        self.observer_a.opacity = a_opacity
        self.observer_a.set_hyperbolic_transform(eta)
        self.tip.set_pos(sinh_eta, cosh_eta)
        self.tip.opacity = rapidity_opacity
        for tick, tick_eta in zip(self.ticks, self.tick_etas):
            tick.opacity = rapidity_opacity if eta > tick_eta + 1e-6 else 0.0

        # The legs of the triangle: cosh(eta) up the time axis, sinh(eta)
        # across to the tip. A zero-length leg is left out.
        legs = [LineSegment(0.0, 0.0, 0.0, cosh_eta, color=COSH_COLOR, opacity=time_leg_opacity)]
        if sinh_eta > 0.0:
            legs.append(LineSegment(0.0, cosh_eta, sinh_eta, cosh_eta, color=SINH_COLOR, opacity=distance_leg_opacity))
        self.rest_frame.line_segments = legs
        self.rest_frame.parametric_curves = [self.unit_hyperbola]
        # Both arcs are empty at alpha = 0.
        if alpha > 0.0:
            arc = timelike_hyperbola(1.0, RAPIDITY_COLOR, thickness=ARC_THICKNESS, p_min=0.0, p_max=eta)
            arc.opacity = rapidity_opacity
            # A small arc from the time axis to A's worldline marking alpha.
            mark, _ = angle_mark((0.0, 1.0), (math.sin(alpha), math.cos(alpha)), ANGLE_MARK_RADIUS, color=ANGLE_COLOR, opacity=angle_opacity)
            self.rest_frame.parametric_curves += [arc, mark]

        cosh_text = f"cosh η = {cosh_eta:.2f}"
        sinh_text = f"sinh η = {sinh_eta:.2f}"
        eta_text = f"η = {eta:.2f}"
        v_text = f"v = {v:.2f}"
        speed_size = round(LABEL_TEXT_SIZE * (1.0 + SPEED_PULSE_GROWTH * SPEED_PULSE.at(seconds)))
        v_label_x = V_LABEL_T * v - 0.2 - label_width(v_text, LABEL_CHARACTER_WIDTH)
        if v_label_x < V_LABEL_MIN_X:
            v_label_x = V_LABEL_T * v + 0.2
        alpha_text = f"α = {alpha:.2f} rad"
        # Every value beside what it measures, where no line of the triangle
        # passes at any tilt. Left of the time axis, which A's worldline
        # (tilting right above the origin) never crosses: sinh level with its
        # leg, cosh halfway up its leg, and alpha next to the origin, where
        # its mark is. Right of the arc's tip, outside the triangle: eta. And
        # beside A's worldline below the origin: v. "A" sits just below the
        # spatial axis, right of the origin, which the worldline's lower half
        # (going left) never crosses.
        left_of_axis = -0.2
        self.rest_frame.labels = [
            Label(0.5, -0.1, "A", color=OBSERVER_COLOR, opacity=a_opacity),
            Label(left_of_axis - label_width(sinh_text, LABEL_CHARACTER_WIDTH), cosh_eta + LABEL_HEIGHT / 2, sinh_text, color=SINH_COLOR, opacity=distance_leg_opacity),
            Label(left_of_axis - label_width(cosh_text, LABEL_CHARACTER_WIDTH), cosh_eta / 2 + LABEL_HEIGHT / 2, cosh_text, color=COSH_COLOR, opacity=time_leg_opacity),
            Label(left_of_axis - label_width(alpha_text, LABEL_CHARACTER_WIDTH), LABEL_HEIGHT + 0.05, alpha_text, color=ANGLE_COLOR, opacity=angle_opacity),
            Label(sinh_eta + 0.3, cosh_eta - 0.1, eta_text, color=RAPIDITY_COLOR, opacity=rapidity_opacity),
            # Left of A's worldline near the view's top, above the red leg, where
            # the hyperbola never passes; while A has tilted too little to leave
            # room there, right of the time axis, right of it instead.
            Label(v_label_x, V_LABEL_T, v_text, color=OBSERVER_COLOR, opacity=speed_opacity, text_size=speed_size),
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
        title="Minkowski Rapidity",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
