"""Light's speed is the same for every observer: the Galilean shear cannot keep it, tilting simultaneity can.

Maxwell's equations give light one fixed speed, c, without naming any
frame; and the Michelson-Morley experiment found the same c in every
direction. Measured in light-years and years -- the standard
convention, where c = 1 -- light runs at 45 degrees, on the light cone,
which must therefore look the same to every observer.

Three inertial observers cross the origin: A at rest, in gold; B at +0.6c,
in purple; C at -0.6c, in green. First the view is sheared as in Galilean
spacetime, the light cone held fixed: counter-sheared to B's view, B stands
upright, and C, at -1.2c, outruns light, crossing the cone at the moment
the shear reaches 0.4c; counter-sheared to C's view, B outruns light in
turn. A Galilean shear keeps neither, so c cannot be the same for all.

Then the question: how can one speed be a limit for every observer? Two
arcs on an observer show it: the angle from its worldline to the light ray
on its side, and from that ray to its line of simultaneity. Worked out on
B, C fading until the swing that follows. At rest, A's
arcs are equal, 45 degrees each, marked with a tick: the light cone splits
A's axes in the middle. B's and C's, their lines of simultaneity still
level, are not: a moving observer needs light in the middle too. So the
lines of simultaneity tilt, toward the light cone, as much as the
worldlines do, and B's and C's arcs become equal, each then marked with a
tick. Tilting simultaneity is a Galilean shear along the time axis, the
lines of simultaneity pulsing; together with the Galilean shear of the
worldlines -- the symmetric double shear of ``double_shear_transform_1``,
which maps each light ray onto itself -- both lines lean toward the light
ray from each side, and neither crosses it, both pulsing. Swung again to
B's view and to C's, the arcs stay equal, and both observers stay inside
the cone: C reaches only -0.88c in B's view, B +0.88c in C's.

The view is a blend of the two transformations: for a view moving at ``u``
and a tilt ``k`` (0 for the Galilean shear, 1 for the double shear), an
observer at velocity ``v`` has its worldline along (v - u, 1 - k u v) and
its line of simultaneity along (1 - k u v, k (v - u)), in (x, t). At
``k = 1`` both lean by the same speed, (v - u) / (1 - u v).

The animation follows the narration, one step at a time, with a pause after
each: the diagram, its axes' names pulsing as time is measured in years; the light
cone; A, B and C, one by one; the view swung to
B's, then to C's, and back, C and then B pulsing as each outruns light;
then A's line of simultaneity and arcs, pulsing; B's and C's, pulsing;
the tilt, B's and C's arcs pulsing once equal; the lines of simultaneity
pulsing, then the worldlines with them; and the same swing again, everyone
staying inside the cone.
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
    fade_in,
    frame_count,
    label_character_width,
    label_width,
    pulse,
    rest_frame_observer,
    smoothstep,
)
from spacetime_lab.geometry import BLACK, LABEL_TEXT_SIZE, GOLD, GREEN, PURPLE, WORLDLINE_THICKNESS, Label, LineSegment
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30
# The view, space in light-years and time in years, so light runs
# at 45 degrees.
X_RANGE = (-5.0, 5.0)
T_RANGE = (-5.0, 5.0)
SPACE_NAME_X = X_RANGE[1] - 0.95

# The observers: their names, velocities in units of c, and colors.
SPEED = 0.6
OBSERVERS = (("A", 0.0, GOLD), ("B", SPEED, PURPLE), ("C", -SPEED, GREEN))
# The lines of simultaneity's thickness, in pixels: lighter than the
# worldlines they belong to.
SIMULTANEITY_THICKNESS = 2
# How much a worldline thickens as it pulses, as a fraction of its thickness;
# and how much the axes' names grow as they pulse, as a fraction of their size.
PULSE_THICKENING = 1.0
NAME_PULSE_GROWTH = 0.2
# The observers whose angles are drawn -- from the worldline to the light ray
# on the side it moves toward, t = x on the right and t = -x on the left, and
# from that ray to its line of simultaneity -- each with its side while at
# rest, and its arcs' radius, in light-years: A's inside B's and C's, whose
# sides A's moves between.
ANGLE_OBSERVERS = {"A": (1.0, 1.0), "B": (1.0, 1.6), "C": (-1.0, 1.6)}

# The timeline, in seconds, following the narration; each step is followed by
# a pause for it. The diagram fades in; the light-year is explained, then
# time in years, the axes' names pulsing; then the light cone; then A, B and C,
# one by one. The view swings to B's, holds, swings to C's, holds, and comes
# back. Then the question, worked out on B, C fading: A's line of
# simultaneity appears, with its equal angles; then B's, unequal; the lines
# of simultaneity tilt, B's angles pulsing once equal; the tilt is a shear along time, the
# lines of simultaneity pulsing; with both shears, the worldlines pulse
# with them; and after the narration's word on what the tilt means, the
# view swings again, C back.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice. The swings keep their own pace: the key points made
# during them start on their cues as the view swings on.
OBSERVER_SECONDS = 1.0
# Each swing: SHEAR_SECONDS to the observer's view, HOLD_SECONDS there; and
# twice as long to cross from B's view to C's.
SHEAR_SECONDS = 4.0
HOLD_SECONDS = 3.0
SWING_SECONDS = 4 * SHEAR_SECONDS + 2 * HOLD_SECONDS
TILT_SECONDS = 4.0
DIAGRAM_START = 0.5
LIGHT_YEAR_START = beat("light_year", DIAGRAM_START + FADE_SECONDS + 9.0, earliest=DIAGRAM_START + FADE_SECONDS)
CT_START = beat("ct", LIGHT_YEAR_START + FADE_SECONDS + 4.0, earliest=LIGHT_YEAR_START + FADE_SECONDS)
CONE_START = beat("cone", CT_START + FADE_SECONDS + 4.0, earliest=CT_START + FADE_SECONDS)
OBSERVERS_START = beat("observers", CONE_START + FADE_SECONDS + 4.0, earliest=CONE_START + FADE_SECONDS)
GALILEAN_START = beat("galilean", OBSERVERS_START + len(OBSERVERS) * OBSERVER_SECONDS + 4.0, earliest=OBSERVERS_START + len(OBSERVERS) * OBSERVER_SECONDS)
# The first swing follows the narration: the view holds at B's until the
# narration turns to C's, and at C's until it draws the verdict, the view
# then swinging back to rest. Without narration, HOLD_SECONDS each.
C_VIEW_START = beat("c_view", GALILEAN_START + SHEAR_SECONDS + HOLD_SECONDS, earliest=GALILEAN_START + SHEAR_SECONDS)
RETURN_START = beat("verdict", C_VIEW_START + 2 * SHEAR_SECONDS + HOLD_SECONDS, earliest=C_VIEW_START + 2 * SHEAR_SECONDS)
GALILEAN_END = RETURN_START + SHEAR_SECONDS
VERDICT_START = beat("verdict", GALILEAN_START + SWING_SECONDS + 1.0, earliest=GALILEAN_END)
PHYSICISTS_START = beat("physicists", VERDICT_START + FADE_SECONDS + 4.0, earliest=VERDICT_START + FADE_SECONDS)
QUESTION_START = beat("question", PHYSICISTS_START + FADE_SECONDS + 5.0, earliest=PHYSICISTS_START + FADE_SECONDS)
REST_START = beat("rest", QUESTION_START + 3.0, earliest=QUESTION_START + FADE_SECONDS)
LIMIT_START = beat("limit", REST_START + FADE_SECONDS + 7.0, earliest=REST_START + FADE_SECONDS)
TILT_START = beat("tilt", LIMIT_START + FADE_SECONDS + 8.0, earliest=LIMIT_START + FADE_SECONDS)
BISECT_START = beat("bisect", TILT_START + TILT_SECONDS + 0.5, earliest=TILT_START + TILT_SECONDS)
SHEAR_START = beat("shear", BISECT_START + FADE_SECONDS + 4.0, earliest=BISECT_START + FADE_SECONDS)
BOTH_START = beat("both", SHEAR_START + FADE_SECONDS + 5.0, earliest=SHEAR_START + FADE_SECONDS)
# The swing waits for the narration's word on what the tilt means, a
# slide's key point.
TILTED_START = beat("tilted", BOTH_START + FADE_SECONDS + 14.0, earliest=BOTH_START + FADE_SECONDS)
ENDING_START = beat("ending", TILTED_START + SWING_SECONDS + 1.0, earliest=TILTED_START + SWING_SECONDS)
END = ending(ENDING_START + FADE_SECONDS + 5.0, earliest=ENDING_START + FADE_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)

DIAGRAM_OPACITY = fade_in(DIAGRAM_START)
CONE_OPACITY = fade_in(CONE_START)
# The axes' names pulse as time is measured in years.
AXIS_NAMES_PULSE = pulse(CT_START)
# The lines of simultaneity, with the observers' angles: A's at rest, then
# B's and C's as the moving observers come up.
SIMULTANEITY_OPACITIES = {"A": fade_in(REST_START), "B": fade_in(LIMIT_START), "C": fade_in(LIMIT_START)}
# While the question is worked out on B, C fades, to come back for the
# swing.
FOCUS_DIM = 0.15
FOCUS_OPACITIES = {
    "A": Keyframes(1.0),
    "B": Keyframes(1.0),
    "C": Keyframes(1.0)
    .hold(QUESTION_START)
    .to(FOCUS_DIM, FADE_SECONDS, ease=smoothstep)
    .hold(TILTED_START - QUESTION_START - 2 * FADE_SECONDS)
    .to(1.0, FADE_SECONDS, ease=smoothstep),
}
# The equal-angle marks appear as the angles are equal: A's at once, B's and
# C's once tilted.
TICKS_OPACITIES = {"A": fade_in(REST_START), "B": fade_in(BISECT_START), "C": fade_in(BISECT_START)}


def view_track() -> Keyframes:
    """Return the view's velocity over time, in units of c: at rest, then swung to B's view, to C's, and back, twice."""
    track = Keyframes(0.0).hold(GALILEAN_START)
    # The first swing, holding each view as long as the narration needs.
    track.to(SPEED, SHEAR_SECONDS, ease=smoothstep).hold(C_VIEW_START - GALILEAN_START - SHEAR_SECONDS)
    track.to(-SPEED, 2 * SHEAR_SECONDS, ease=smoothstep).hold(RETURN_START - C_VIEW_START - 2 * SHEAR_SECONDS)
    track.to(0.0, SHEAR_SECONDS, ease=smoothstep)
    # The second, on its own clock.
    track.hold(TILTED_START - track.duration)
    track.to(SPEED, SHEAR_SECONDS, ease=smoothstep).hold(HOLD_SECONDS)
    track.to(-SPEED, 2 * SHEAR_SECONDS, ease=smoothstep).hold(HOLD_SECONDS)
    track.to(0.0, SHEAR_SECONDS, ease=smoothstep)
    return track


VIEW_SPEED = view_track()
# The tilt: 0 for the Galilean shear, 1 once the lines of simultaneity lean
# as much as the worldlines.
TILT = Keyframes(0.0).hold(TILT_START).to(1.0, TILT_SECONDS, ease=smoothstep)


def worldline_direction(v: float, u: float, k: float) -> tuple[float, float]:
    """Return the direction, in (x, t), of the worldline at velocity ``v`` in the view moving at ``u`` with tilt ``k``."""
    return v - u, 1.0 - k * u * v


def simultaneity_direction(v: float, u: float, k: float) -> tuple[float, float]:
    """Return the direction, in (x, t), of the line of simultaneity of the observer at velocity ``v`` in the view moving at ``u`` with tilt ``k``."""
    return 1.0 - k * u * v, k * (v - u)


def outruns_light(v: float, u: float, k: float) -> bool:
    """Return whether the observer at velocity ``v`` moves faster than light in the view moving at ``u`` with tilt ``k``."""
    dx, dt = worldline_direction(v, u, k)
    return abs(dx) > abs(dt)


def first_outrun(v: float, start: float, end: float) -> float:
    """Return when the observer at velocity ``v`` first outruns light between ``start`` and ``end``, in the Galilean swing."""
    steps = int((end - start) * 100)
    for step in range(steps + 1):
        seconds = start + (end - start) * step / steps
        if outruns_light(v, VIEW_SPEED.at(seconds), 0.0):
            return seconds
    raise ValueError(f"The observer at {v}c never outruns light.")


# C outruns light on the way to B's view, B on the way to C's: each pulses.
C_OUTRUNS = first_outrun(-SPEED, GALILEAN_START, GALILEAN_START + SHEAR_SECONDS)
B_OUTRUNS = first_outrun(SPEED, C_VIEW_START, C_VIEW_START + 2 * SHEAR_SECONDS)
PULSES = {"B": pulse(B_OUTRUNS), "C": pulse(C_OUTRUNS)}
# The angles pulse as they are shown: A's at rest; B's and C's unequal,
# then once equal.
ANGLE_PULSES = {"A": [pulse(REST_START)], "B": [pulse(LIMIT_START), pulse(BISECT_START)], "C": [pulse(LIMIT_START), pulse(BISECT_START)]}
# The lines of simultaneity pulse as the tilt is named a shear along time,
# and again with the worldlines as the two shears combine.
SIMULTANEITY_PULSES = [pulse(SHEAR_START), pulse(BOTH_START)]
BOTH_PULSE = pulse(BOTH_START)


def through_origin(direction: tuple[float, float], color, thickness: float, opacity: float) -> LineSegment:
    """Return the line through the origin along ``direction``, across the view."""
    dx, dt = direction
    reach = min(X_RANGE[1] / abs(dx) if dx else math.inf, T_RANGE[1] / abs(dt) if dt else math.inf)
    return LineSegment(-reach * dx, -reach * dt, reach * dx, reach * dt, color=color, thickness=thickness, opacity=opacity)


def observer_angles(
    v: float, side: float, radius: float, color, u: float, k: float, opacity: float, emphasis: float, ticks_opacity: float,
) -> tuple[list[ParametricCurve], list[LineSegment]]:
    """Return the arcs and equal-angle ticks of the observer at velocity ``v``'s two angles, in the view moving at ``u`` with tilt ``k``.

    The angles run from its worldline to the light ray on the side it moves
    toward, and from that ray to its line of simultaneity; ``side`` (1 right,
    -1 left) is the ray's side while the observer is at rest in the view.
    The arcs thicken by ``emphasis`` (0..1); the ticks show at
    ``ticks_opacity`` (0..1) of the arcs' opacity.
    """
    worldline = worldline_direction(v, u, k)
    if abs(worldline[0]) > 1e-9:
        side = math.copysign(1.0, worldline[0])
    light_ray = (side, 1.0)
    dx, dt = simultaneity_direction(v, u, k)
    # The line of simultaneity's half on the ray's side.
    simultaneity = (side * dx, side * dt)
    arcs, ticks = [], []
    for first, second in ((worldline, light_ray), (light_ray, simultaneity)):
        arc, marks = angle_mark(first, second, radius, ticks=1, color=color, opacity=opacity)
        arc.thickness *= 1.0 + PULSE_THICKENING * emphasis
        for mark in marks:
            mark.opacity *= ticks_opacity
        arcs.append(arc)
        ticks += marks
    return arcs, ticks


def name_position(direction: tuple[float, float]) -> tuple[float, float]:
    """Return where to write a worldline's name: near its upper end, just right of it."""
    dx, dt = direction if direction[1] >= 0 else (-direction[0], -direction[1])
    reach = 0.85 * min(X_RANGE[1] / abs(dx) if dx else math.inf, T_RANGE[1] / abs(dt) if dt else math.inf)
    return reach * dx + 0.2, reach * dt + 0.3


def axis_names(emphasis: float) -> list[Label]:
    """Return the axes' names, placed as in the Galilean chapter, time in years and space in light-years, grown by ``emphasis`` (0..1): time's, left of the time axis at its top; x below the space axis at its right."""
    growth = 1.0 + NAME_PULSE_GROWTH * emphasis
    time_name, space_name = "t [yr]", "x [ly]"
    # The time name ends just left of the time axis, however large.
    time_width = label_width(time_name, label_character_width(X_RANGE)) * growth
    return [
        Label(-0.15 - time_width, T_RANGE[1] - 0.15, time_name, text_size=LABEL_TEXT_SIZE * growth, color=BLACK),
        Label(SPACE_NAME_X, -0.15, space_name, text_size=LABEL_TEXT_SIZE * growth, color=BLACK),
    ]


def observer_opacity(index: int) -> Keyframes:
    """Return the opacity track of the ``index``-th observer: one every OBSERVER_SECONDS."""
    return fade_in(OBSERVERS_START + index * OBSERVER_SECONDS)


OBSERVER_OPACITIES = [observer_opacity(index) for index in range(len(OBSERVERS))]


def build_scene() -> tuple:
    """Build the scene; return the rest frame and the light cone."""
    light_cone = Observer(tag="light_cone", show_light_cone=True)
    rest_frame = rest_frame_observer(show_axis_names=False, show_line_segments=True, sub_observers=[light_cone])
    return rest_frame, light_cone


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one, can drive the same scene.
    """
    rest_frame, light_cone = scene
    rest_frame.opacity = DIAGRAM_OPACITY.at(seconds)
    light_cone.opacity = CONE_OPACITY.at(seconds)
    u, k = VIEW_SPEED.at(seconds), TILT.at(seconds)

    segments, labels = [], axis_names(AXIS_NAMES_PULSE.at(seconds))
    for (name, v, color), opacity_track in zip(OBSERVERS, OBSERVER_OPACITIES):
        opacity = opacity_track.at(seconds) * FOCUS_OPACITIES[name].at(seconds)
        emphasis = max(PULSES[name].at(seconds) if name in PULSES else 0.0, BOTH_PULSE.at(seconds))
        simultaneity_emphasis = max(track.at(seconds) for track in SIMULTANEITY_PULSES)
        direction = worldline_direction(v, u, k)
        segments.append(through_origin(direction, color, WORLDLINE_THICKNESS * (1.0 + PULSE_THICKENING * emphasis), opacity))
        segments.append(through_origin(
            simultaneity_direction(v, u, k), color, SIMULTANEITY_THICKNESS * (1.0 + PULSE_THICKENING * simultaneity_emphasis),
            opacity * SIMULTANEITY_OPACITIES[name].at(seconds),
        ))
        labels.append(Label(*name_position(direction), name, color=color, opacity=opacity))

    # The observers' angles, with their lines of simultaneity.
    arcs = []
    for (name, v, color), opacity_track in zip(OBSERVERS, OBSERVER_OPACITIES):
        if name not in ANGLE_OBSERVERS:
            continue
        side, radius = ANGLE_OBSERVERS[name]
        opacity = opacity_track.at(seconds) * FOCUS_OPACITIES[name].at(seconds) * SIMULTANEITY_OPACITIES[name].at(seconds)
        if opacity > 0.0:
            emphasis = max(track.at(seconds) for track in ANGLE_PULSES[name])
            observer_arcs, ticks = observer_angles(v, side, radius, color, u, k, opacity, emphasis, TICKS_OPACITIES[name].at(seconds))
            arcs += observer_arcs
            segments += ticks
    rest_frame.parametric_curves = arcs
    rest_frame.line_segments = segments
    rest_frame.labels = labels
    return rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        title="Light Speed",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
