"""Introduce the familiar timespace diagram: the motion of two objects in a one-dimensional world.

The video opens with a diagram the audience already knows: time ``t`` along
the horizontal axis, in seconds, and position ``x`` along the vertical
axis, in meters -- though any units would do. Two curves, ``A(t)`` and
``B(t)``, are the motions of two objects, perhaps trains, cars or people,
moving along one line.

A sets off quickly, slows, turns back, and then speeds away,

    A(t) = 0.065 (33 t - 11.25 t^2 + t^3),

forward to about 1.9 m at t = 2, back to about 0.5 m at t = 5.5, and on to
about 7.5 m at t = 9. B moves steadily at 0.9 m/s but pauses, smoothly
slowing to rest and setting off again, between t = 4 and t = 6.

The animation follows the narration, one step at a time, with a pause after
each. The whole diagram fades in at once, so it never starts empty: both
axes, with their coordinates and units, ``t [s]`` and ``x [m]``, in black
-- the series' colors for time and space mean nothing to the audience yet,
and come with spacetime -- and both complete curves, A in orange and B in
green, with a dot and a name where each stops. When the narration
describes the time axis, its coordinates and unit pulse, swelling and
darkening twice; then the position axis's. When it comes to the curves,
they fade out and are drawn again from t = 0, at once, a race behind
moving dots, which stay at the finish, where the names reappear. Their
clocks' ticks are left for later: here a curve is only a motion.

A vertical bar -- one instant -- then sweeps across time: at every instant
it meets each curve at exactly one point, which is why each motion is a
function of time. A horizontal bar -- one place -- then rises to x = 1.2,
which B passes once but A visits three times, coming, going back and coming
again: nothing prevents an object from revisiting a place, and the curves'
shapes show how the objects move, pause or turn back. The vertical bar
fades out; the horizontal bar rises on, up through the diagram, and leaves
through the top, leaving the whole picture: not just a plot, but a
complete history of motion.

This is the series' first diagram with time horizontal, the layout the
audience knows; the spacetime diagrams that follow turn it upright.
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
    ParametricCurve,
    event_marker,
    fade_in,
    pulse,
    frame_count,
    label_character_width,
    label_width,
    rest_frame_observer,
    smoothstep,
)
from spacetime_lab.geometry import BLACK, COORDINATES_TEXT_SIZE, DARK_GREY, GREEN, LABEL_TEXT_SIZE, LIGHT_GREY, MID_GREY, ORANGE, WORLDLINE_THICKNESS, Label, LineSegment
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30
# The view, for this animation and for any slide showing it: time and
# position from -1 to 10, so the curves fit with their names beside their ends,
# and the grid stays square. Time runs horizontally, as in the plots the
# audience knows.
X_RANGE = (-1.0, 10.0)
T_RANGE = (-1.0, 10.0)
ORIENTATION = DiagramOrientation.TIMESPACE_T_INC_RIGHT

# The two objects' identity colors: energetic, for a race.
# The units are black: the series' colors for time and space come later,
# with spacetime.
A_COLOR = ORANGE
B_COLOR = GREEN
UNIT_COLOR = BLACK
# How an axis's pulse emphasizes it: its coordinates and unit swell by up to
# PULSE_GROWTH of their size, and the coordinates darken from the grid's
# light grey toward dark grey.
PULSE_GROWTH = 0.3
COORDINATES_COLOR = LIGHT_GREY
COORDINATES_PULSE_COLOR = DARK_GREY
BAR_COLOR = MID_GREY
# The curves are drawn up to this time.
END_TIME = 9.0
# Where the horizontal bar stops: a place B passes once and A three times.
PLACE = 1.2

# The timeline, in seconds, following the narration; each step is followed by
# a pause for it. The grid fades in with both axes, their coordinates and
# units; the time axis's coordinates and unit pulse, then the position
# axis's; A and B race over RACE_SECONDS; the vertical bar sweeps across
# time over SWEEP_SECONDS, then fades out; the horizontal bar rises to PLACE
# over RISE_SECONDS, then on up through the diagram and out through its top
# over EXIT_SECONDS, and the whole picture holds for the closing narration.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice.
RACE_SECONDS = 6.0
SWEEP_SECONDS = 7.0
RISE_SECONDS = 3.0
EXIT_SECONDS = 3.0
GRID_START = 0.5
# The complete diagram holds for the opening narration before the first pulse.
TIME_PULSE_START = beat("time_pulse", GRID_START + FADE_SECONDS + 15.0, earliest=GRID_START + FADE_SECONDS)
# Right as the time axis's pulse ends.
SPACE_PULSE_START = beat("space_pulse", TIME_PULSE_START + PULSE_SECONDS, earliest=TIME_PULSE_START + PULSE_SECONDS)
RACE_START = beat("race", SPACE_PULSE_START + PULSE_SECONDS + 7.0, earliest=SPACE_PULSE_START + PULSE_SECONDS)
INSTANT_START = beat("instant", RACE_START + FADE_SECONDS + RACE_SECONDS + 6.0, earliest=RACE_START + FADE_SECONDS + RACE_SECONDS)
PLACE_START = beat("place", INSTANT_START + FADE_SECONDS + SWEEP_SECONDS + 1.0, earliest=INSTANT_START + FADE_SECONDS + SWEEP_SECONDS)
HISTORY_START = beat("history", PLACE_START + FADE_SECONDS + RISE_SECONDS + 9.0, earliest=PLACE_START + FADE_SECONDS + RISE_SECONDS)
END = ending(HISTORY_START + EXIT_SECONDS + 12.0, earliest=HISTORY_START + EXIT_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)


GRID_OPACITY = fade_in(GRID_START)
TIME_PULSE = pulse(TIME_PULSE_START)
SPACE_PULSE = pulse(SPACE_PULSE_START)
# Both curves show complete from the start, with their end dots and names.
# For the race they fade out, then are drawn again from t = 0 at once,
# behind dots that stay at the finish, where the names reappear.
RACE_PROGRESS = Keyframes(1.0).hold(RACE_START + FADE_SECONDS).to(0.0, 0.0).to(1.0, RACE_SECONDS)
RACE_OPACITY = (
    Keyframes(0.0)
    .hold(GRID_START)
    .to(1.0, FADE_SECONDS, ease=smoothstep)
    .hold(RACE_START - GRID_START - FADE_SECONDS)
    .to(0.0, FADE_SECONDS, ease=smoothstep)
    .to(1.0, 0.0)
)
TIP_OPACITY = RACE_OPACITY
NAME_OPACITY = (
    Keyframes(0.0)
    .hold(GRID_START)
    .to(1.0, FADE_SECONDS, ease=smoothstep)
    .hold(RACE_START - GRID_START - FADE_SECONDS)
    .to(0.0, FADE_SECONDS, ease=smoothstep)
    .hold(RACE_SECONDS)
    .to(1.0, FADE_SECONDS, ease=smoothstep)
)
# The vertical bar sweeps across time, then fades out. The horizontal bar
# rises to PLACE, waits, then sets off again, gathering speed, and leaves
# through the top of the view, a little past which it is no longer drawn.
INSTANT_OPACITY = fade_in(INSTANT_START).hold(PLACE_START - INSTANT_START - FADE_SECONDS).to(0.0, FADE_SECONDS, ease=smoothstep)
INSTANT_TIME = Keyframes(0.0).hold(INSTANT_START + FADE_SECONDS).to(END_TIME, SWEEP_SECONDS, ease=smoothstep)
EXIT_POSITION = X_RANGE[1] + 0.5


def ease_in(progress: float) -> float:
    """Easing that starts at rest and leaves at full speed."""
    return progress * progress


PLACE_OPACITY = fade_in(PLACE_START).hold(HISTORY_START + EXIT_SECONDS - PLACE_START - FADE_SECONDS).to(0.0, 0.0)
PLACE_POSITION = (
    Keyframes(0.0)
    .hold(PLACE_START + FADE_SECONDS)
    .to(PLACE, RISE_SECONDS, ease=smoothstep)
    .hold(HISTORY_START - PLACE_START - FADE_SECONDS - RISE_SECONDS)
    .to(EXIT_POSITION, EXIT_SECONDS, ease=ease_in)
)


def position_a(t: float) -> float:
    """Return A's position at time ``t``: forward, back, then forward again."""
    return 0.065 * (33.0 * t - 11.25 * t * t + t**3)


# B's pause: it slows to rest over PAUSE_RAMP seconds from PAUSE_START, stays,
# and sets off again over PAUSE_RAMP seconds, back at full speed at PAUSE_END.
B_SPEED = 0.9
PAUSE_START = 4.0
PAUSE_END = 6.0
PAUSE_RAMP = 0.5


def paused_time(t: float) -> float:
    """Return how much of B's motion up to ``t`` is lost to its pause, in seconds of travel.

    B's speed falls smoothly (a smoothstep) to 0 over PAUSE_RAMP, stays at 0,
    and rises back the same way; this integrates the missing speed.
    """
    def ramp(u: float) -> float:
        # The integral of the smoothstep 3u^2 - 2u^3 from 0 to u.
        return u**3 - u**4 / 2.0

    rest_start, rest_end = PAUSE_START + PAUSE_RAMP, PAUSE_END - PAUSE_RAMP
    if t <= PAUSE_START:
        return 0.0
    if t <= rest_start:
        return PAUSE_RAMP * ramp((t - PAUSE_START) / PAUSE_RAMP)
    if t <= rest_end:
        return PAUSE_RAMP / 2.0 + (t - rest_start)
    if t <= PAUSE_END:
        u = (t - rest_end) / PAUSE_RAMP
        return PAUSE_RAMP / 2.0 + (rest_end - rest_start) + PAUSE_RAMP * (u - ramp(u))
    return PAUSE_END - PAUSE_START - PAUSE_RAMP


def position_b(t: float) -> float:
    """Return B's position at time ``t``: steady, with a pause between PAUSE_START and PAUSE_END."""
    return B_SPEED * (t - paused_time(t))


POSITIONS = [position_a, position_b]
CURVE_COLORS = [A_COLOR, B_COLOR]


def crossing_times(position, place: float, steps: int = 900) -> list[float]:
    """Return the times, up to END_TIME, at which a curve reaches ``place``: sign changes, refined by bisection."""
    times = []
    step = END_TIME / steps
    for index in range(steps):
        t0, t1 = index * step, (index + 1) * step
        d0, d1 = position(t0) - place, position(t1) - place
        if d0 == 0.0:
            times.append(t0)
        elif d0 * d1 < 0.0:
            for _ in range(40):
                middle = (t0 + t1) / 2.0
                if (position(middle) - place) * d0 > 0.0:
                    t0 = middle
                else:
                    t1 = middle
            times.append((t0 + t1) / 2.0)
    return times


def curve(index: int, progress: float, opacity: float) -> ParametricCurve | None:
    """Return a curve drawn from t = 0 up to ``progress`` (0..1) of END_TIME, or None before it starts."""
    if progress <= 0.0:
        return None
    position = POSITIONS[index]
    return ParametricCurve(
        callback=lambda t: (position(t), t),
        p_min=0.0,
        p_max=progress * END_TIME,
        steps=180,
        color=CURVE_COLORS[index],
        thickness=WORLDLINE_THICKNESS,
        opacity=opacity,
    )


# How far the position axis's name stays left of the axis, its right edge
# held there as it swells, in units of t.
SPACE_NAME_GAP = 0.15


def space_name_t(text: str, text_size: int) -> float:
    """Return where the position axis's name starts, so it ends SPACE_NAME_GAP left of the axis at ``text_size``.

    A label grows from its top-left corner, so a name right of nothing but
    left of its axis must move left as it swells, or it would run into the
    axis.
    """
    return -SPACE_NAME_GAP - label_width(text, label_character_width(T_RANGE) * text_size / LABEL_TEXT_SIZE)


def axis_names() -> tuple[Label, Label]:
    """Return the axes' names, in coordinates (x, t), each on the side of its axis away from its coordinates: t's below the time axis, x's left of the position axis."""
    return (
        Label(-0.12, 9.15, "t [s]", color=UNIT_COLOR),
        Label(9.85, space_name_t("x [m]", LABEL_TEXT_SIZE), "x [m]", color=UNIT_COLOR),
    )


def build_scene() -> tuple:
    """Build the scene; return the rest frame, each axis's coordinates and name, the curves' tips, and the bars' crossing dots."""
    time_name, space_name = axis_names()
    # The library's grid coordinates, each axis's from its own observer, so
    # each fades in with its own step.
    time_coordinates = Observer(tag="time_coordinates", show_grid_coordinates=True, show_spatial_grid_coordinates=False)
    space_coordinates = Observer(tag="space_coordinates", show_grid_coordinates=True, show_time_grid_coordinates=False)
    tips = [event_marker(f"tip_{index}", 0.0, 0.0, color=color) for index, color in enumerate(CURVE_COLORS)]
    # Where the bars meet the curves: one dot per curve on the vertical bar,
    # one per crossing on the horizontal bar.
    instant_dots = [event_marker(f"instant_{index}", 0.0, 0.0, color=color) for index, color in enumerate(CURVE_COLORS)]
    place_dots = [
        [event_marker(f"place_{index}_{k}", 0.0, 0.0, color=color) for k in range(3)]
        for index, color in enumerate(CURVE_COLORS)
    ]
    rest_frame = rest_frame_observer(
        show_grid_coordinates=False,
        show_axis_names=False,
        show_line_segments=True,
        show_parametric_curves=True,
        sub_observers=[time_coordinates, space_coordinates, *tips, *instant_dots, *(dot for dots in place_dots for dot in dots)],
    )
    time_axis = (time_coordinates, time_name)
    space_axis = (space_coordinates, space_name)
    return rest_frame, time_axis, space_axis, tips, instant_dots, place_dots


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    rest_frame, time_axis, space_axis, tips, instant_dots, place_dots = scene
    # The grid fades in with both axes, their coordinates and units; each
    # axis's coordinates and unit then pulse when the narration comes to it.
    rest_frame.opacity = GRID_OPACITY.at(seconds)
    labels = []
    segments = []
    for (coordinates, name), emphasis in ((time_axis, TIME_PULSE), (space_axis, SPACE_PULSE)):
        swell = emphasis.at(seconds)
        coordinates.coordinates_text_size = round(COORDINATES_TEXT_SIZE * (1.0 + PULSE_GROWTH * swell))
        coordinates.grid_coordinates_color = [
            round(light + (dark - light) * swell) for light, dark in zip(COORDINATES_COLOR, COORDINATES_PULSE_COLOR)
        ]
        name.text_size = round(LABEL_TEXT_SIZE * (1.0 + PULSE_GROWTH * swell))
        if name is space_axis[1]:
            name.t = space_name_t(name.text, name.text_size)
        labels.append(name)
    curves = []

    # The race: both curves drawn at once, from t = 0.
    progress = RACE_PROGRESS.at(seconds)
    opacity = RACE_OPACITY.at(seconds)
    tip_time = progress * END_TIME
    for index, position in enumerate(POSITIONS):
        drawn = curve(index, progress, opacity)
        if drawn is not None:
            curves.append(drawn)
        tips[index].set_pos(position(tip_time), tip_time)
        tips[index].opacity = TIP_OPACITY.at(seconds)
    # Each curve's name, at the finish, just past where it stops; the names'
    # tops sit a little above the ends, so the text is centered on them.
    name_opacity = NAME_OPACITY.at(seconds)
    for position, color, text in zip(POSITIONS, CURVE_COLORS, ("A(t)", "B(t)")):
        labels.append(Label(position(END_TIME) + 0.14, END_TIME + 0.15, text, color=color, opacity=name_opacity))

    # One instant: the vertical bar, meeting each curve at exactly one point.
    instant_opacity = INSTANT_OPACITY.at(seconds)
    instant = INSTANT_TIME.at(seconds)
    segments.append(LineSegment(X_RANGE[0], instant, X_RANGE[1], instant, color=BAR_COLOR, opacity=instant_opacity))
    for position, dot in zip(POSITIONS, instant_dots):
        dot.set_pos(position(instant), instant)
        dot.opacity = instant_opacity

    # One place: the horizontal bar, meeting a curve as often as its object
    # comes by.
    place_opacity = PLACE_OPACITY.at(seconds)
    place = PLACE_POSITION.at(seconds)
    segments.append(LineSegment(place, T_RANGE[0], place, T_RANGE[1], color=BAR_COLOR, opacity=place_opacity))
    for position, dots in zip(POSITIONS, place_dots):
        times = crossing_times(position, place) if place_opacity > 0.0 else []
        for k, dot in enumerate(dots):
            if k < len(times):
                dot.set_pos(place, times[k])
                dot.opacity = place_opacity
            else:
                dot.opacity = 0.0

    rest_frame.line_segments = segments
    rest_frame.parametric_curves = curves
    rest_frame.labels = labels
    return rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        orientation=ORIENTATION,
        title="Timespace Diagram",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
