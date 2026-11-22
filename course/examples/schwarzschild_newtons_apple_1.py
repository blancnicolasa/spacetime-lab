"""Show the twin paradox on its head: Newton throws an apple up, and when it falls back, the apple is older.

Newton stands on the surface of a planet, at r = PLANET_X, the planet's
surface from ``schwarzschild_free_fall_intro``: his worldline is vertical,
at rest on the grid. He throws an apple straight up; from the moment it
leaves his hand, the apple falls freely, rising, slowing and falling back,
until he catches it again. A dot marks each unit of proper time on each
worldline, and two readouts count each one's proper time as the flight
unfolds. When they meet again, the apple has aged 8.10 units, Newton 7.19:
eight dots against seven. The apple followed a geodesic, the worldline that
takes the most proper time; Newton did not, as the ground keeps pushing him
off his.

The apple's worldline is integrated exactly: radial free fall, with the
energy E = g_00 dt/dtau conserved, obeys d^2r/dtau^2 = -1 / (2 r^2) in these
units, integrated with a fixed-step RK4. Newton's proper time is
sqrt(g_00(r)) t at his fixed r.

Distances and times are in units of the Schwarzschild radius,
``r_s = 2GM/c^2 = 1``, as in the chapter's other animations, in the same
orientation: the planet on the right, r growing leftward. The view is
square, with equal scales, as every diagram of the series: the apple's
flight, about 0.8 high and 12 long, shows as a slim bow. The horizon, at
r = 1, lies inside the planet, where this metric no longer holds, and is
left out.
"""

from __future__ import annotations

import math
from pathlib import Path

from spacetime_lab import (
    FADE_SECONDS,
    PULSE_SECONDS,
    AnimationRenderer,
    DiagramOrientation,
    Keyframes,
    Observer,
    fade_in,
    pulse,
    rest_frame_observer,
)
from spacetime_lab.geometry import GOLD, GREEN, LABEL_TEXT_SIZE, LIGHT_GREY, WORLDLINE_THICKNESS, Label, LineSegment, label_character_width, label_width
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30

# Newton on the planet's surface, the apple thrown up from his hand, at
# this speed, dr/dtau: just enough for eight units of the apple's proper
# time against seven of Newton's.
PLANET_X = 1.56
THROW_SPEED = 0.47
NEWTON_COLOR = GOLD
APPLE_COLOR = GREEN

# The view, square, from just before the throw to just after the catch,
# with the time axis and its values on the right.
T_RANGE = (-0.6, 12.8)
X_RANGE = (-0.6, 12.8)
ORIENTATION = DiagramOrientation.SPACETIME_X_INC_LEFT
CHARACTER_WIDTH = label_character_width(X_RANGE)

TIME_AXIS_NAME = "$t$ [$r_s$]"
SPACE_AXIS_NAME = "$r$ [$r_s$]"
# The readouts, in the view's empty upper left, and how much they grow at
# the height of their pulse.
READOUT_X = X_RANGE[1] - 0.4
READOUT_T = (T_RANGE[1] - 0.6, T_RANGE[1] - 1.4)
READOUT_SIZE = round(LABEL_TEXT_SIZE * 1.4)
PULSE_GROWTH = 0.3
# The dots marking each unit of proper time, and the step of the apple's
# integration, in units of its proper time.
TICK_SIZE = 6
STEP = 1e-3


def g00(r: float) -> float:
    """Return the metric's time factor at r: 1 - r_s/r, with r_s = 1."""
    return 1.0 - 1.0 / r


def flight() -> list[tuple[float, float, float]]:
    """Return the apple's free flight as (tau, r, t) samples, from the throw at Newton's hand to the catch, every STEP of its proper time."""
    energy = math.sqrt(THROW_SPEED * THROW_SPEED + g00(PLANET_X))
    tau, r, speed, t = 0.0, PLANET_X, THROW_SPEED, 0.0
    samples = [(tau, r, t)]

    def rates(r: float, speed: float) -> tuple[float, float, float]:
        return speed, -1.0 / (2.0 * r * r), energy / g00(r)

    while True:
        k1 = rates(r, speed)
        k2 = rates(r + STEP / 2 * k1[0], speed + STEP / 2 * k1[1])
        k3 = rates(r + STEP / 2 * k2[0], speed + STEP / 2 * k2[1])
        k4 = rates(r + STEP * k3[0], speed + STEP * k3[1])
        r += STEP / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        speed += STEP / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        t += STEP / 6 * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2])
        tau += STEP
        if r <= PLANET_X and speed < 0.0:
            # The catch, back at Newton's hand.
            samples.append((tau, PLANET_X, t))
            return samples
        samples.append((tau, r, t))


FLIGHT = flight()
CATCH_T = FLIGHT[-1][2]
APPLE_AGE = FLIGHT[-1][0]
NEWTON_RATE = math.sqrt(g00(PLANET_X))
NEWTON_AGE = NEWTON_RATE * CATCH_T
# The apple's dots, one per unit of its proper time; Newton's, one per unit
# of his.
APPLE_TICKS = [(r, t) for tau, r, t in FLIGHT if tau > 0 and abs(tau - round(tau)) < STEP / 2]
NEWTON_TICKS = [(PLANET_X, k / NEWTON_RATE) for k in range(1, int(NEWTON_AGE) + 1)]

# The timeline, in seconds, following the narration of slide 4.06: the grid
# from the start; Newton, his worldline up to the throw; the throw, the
# flight unfolding in coordinate time over FLIGHT_SECONDS, both worldlines
# growing with their dots and readouts; the catch, the readouts pulsing.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice.
FLIGHT_SECONDS = 12.0
NEWTON_START = beat("newton", 1.0, earliest=0.5)
THROW_START = beat("throw", NEWTON_START + 5.0, earliest=NEWTON_START + FADE_SECONDS)
CATCH_START = beat("catch", THROW_START + FLIGHT_SECONDS + 1.0, earliest=THROW_START + FLIGHT_SECONDS)
END = ending(CATCH_START + PULSE_SECONDS + 3.0, earliest=CATCH_START + PULSE_SECONDS)
FRAME_COUNT = round(END * FRAME_RATE)

NEWTON_OPACITY = fade_in(NEWTON_START)
APPLE_OPACITY = fade_in(THROW_START)
CATCH_PULSE = pulse(CATCH_START)
# The coordinate time reached, "now": the throw's, at 0, until the throw;
# then the flight, evenly in coordinate time, up to the catch.
NOW = Keyframes(0.0).hold(THROW_START).to(CATCH_T, FLIGHT_SECONDS)


def apple_at(now: float) -> tuple[float, float, int]:
    """Return the apple's r and proper time at coordinate time ``now``, and how many samples of its flight it has reached."""
    low, high = 0, len(FLIGHT) - 1
    while low < high:
        middle = (low + high + 1) // 2
        if FLIGHT[middle][2] <= now:
            low = middle
        else:
            high = middle - 1
    tau, r, _ = FLIGHT[low]
    return r, tau, low + 1


def dot(tag: str, x: float, t: float, color, opacity: float) -> Observer:
    """Return a dot marking a unit of proper time at (x, t)."""
    return Observer(
        tag=tag, x=x, t=t, show_observer_position_mark=True, observer_position_mark_color=color,
        observer_position_mark_size=TICK_SIZE, opacity=opacity,
    )


def build_scene() -> Observer:
    """Build the scene; return its root, the grid, to which update_scene adds the worldlines, dots and labels."""
    return rest_frame_observer(
        show_axis_names=False,
        show_grid_coordinates=True,
        grid_coordinates_color=LIGHT_GREY,
        x_coordinates_below_axis=True,
        show_labels=True,
        show_line_segments=True,
    )


def update_scene(root: Observer, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root, to draw."""
    newton_opacity = NEWTON_OPACITY.at(seconds)
    apple_opacity = APPLE_OPACITY.at(seconds)
    emphasis = CATCH_PULSE.at(seconds)
    now = NOW.at(seconds)
    apple_r, apple_age, reached = apple_at(now)
    newton_age = NEWTON_RATE * now

    # Newton's worldline, from the view's bottom up to now; the apple's,
    # from the throw up to now, every fortieth sample, smooth enough.
    segments = [
        LineSegment(PLANET_X, T_RANGE[0], PLANET_X, now, color=NEWTON_COLOR, thickness=WORLDLINE_THICKNESS, opacity=newton_opacity),
    ]
    path = FLIGHT[:reached:40] + [FLIGHT[reached - 1]]
    segments += [
        LineSegment(r0, t0, r1, t1, color=APPLE_COLOR, thickness=WORLDLINE_THICKNESS, opacity=apple_opacity)
        for (_, r0, t0), (_, r1, t1) in zip(path, path[1:])
    ]
    root.line_segments = segments

    # The dots each one has reached, and the apple where it is now.
    dots = [dot(f"newton_tick_{index}", x, t, NEWTON_COLOR, newton_opacity) for index, (x, t) in enumerate(NEWTON_TICKS) if t <= now]
    dots += [dot(f"apple_tick_{index}", x, t, APPLE_COLOR, apple_opacity) for index, (x, t) in enumerate(APPLE_TICKS) if t <= now]
    apple = Observer(tag="apple", x=apple_r, t=now, show_observer_position_mark=True, observer_position_mark_color=APPLE_COLOR, opacity=apple_opacity)
    root.sub_observers = dots + [apple]

    size = round(READOUT_SIZE * (1.0 + PULSE_GROWTH * emphasis))
    root.labels = [
        # The time axis's name left of it on screen, the view's margin right
        # of it being too narrow.
        Label(0.15 + label_width("t [rs]", CHARACTER_WIDTH), T_RANGE[1] - 0.3, TIME_AXIS_NAME),
        Label(X_RANGE[1] - 0.2, 0.7, SPACE_AXIS_NAME),
        # The names: Newton's right of his line on screen, x growing
        # leftward, near the bottom; the apple's left of its highest point.
        Label(PLANET_X - 0.12, 1.45, "Newton", color=NEWTON_COLOR, opacity=newton_opacity),
        Label(FLIGHT[len(FLIGHT) // 2][1] + 0.3 + label_width("apple", CHARACTER_WIDTH), CATCH_T / 2 + 0.3, "apple", color=APPLE_COLOR, opacity=apple_opacity),
        Label(READOUT_X, READOUT_T[0], f"Newton: $\\tau = {newton_age:.2f}$", color=NEWTON_COLOR, opacity=newton_opacity, text_size=size),
        Label(READOUT_X, READOUT_T[1], f"apple: $\\tau = {apple_age:.2f}$", color=APPLE_COLOR, opacity=apple_opacity, text_size=size),
    ]
    return root


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        orientation=ORIENTATION,
        title="Newton's Apple",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
