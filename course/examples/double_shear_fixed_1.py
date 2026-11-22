"""Fix the double shear's scaling problem: rescale each shear by 1/sqrt(1 - v^2), and retry.

``double_shear_transform_1`` showed B's grid coming back too small: sheared
to 0.6c and back, B is scaled by

    [[1, v], [v, 1]] [[1, -v], [-v, 1]] = (1 - v^2) I,

0.64 for v = 0.6. The fix splits the correction evenly between the two
shears: each is rescaled by 1/sqrt(1 - v^2), 1.25 for v = 0.6, so the round
trip gives (1 - v^2) / (1 - v^2) I = I.

The same scene as ``double_shear_transform_1``: B at 0.6c with its purple
grid, over the fixed grey grid and the fixed light cone. While the slide
works out the fix, B's grid stays as it was; then it grows by 1.25, the
rescaled double shear, as the Lorentz factor's formula and its value,
gamma = 1.25, appear at the top left; and counter-sheared until B stands
vertical, B's velocity in the view falling to 0 and gamma to 1, the
same retry as before, B's grid now lands exactly on the grey one, its ticks
on the grey grid's lines at 1, 2, 3.

The animation follows the narration, one step at a time, with a pause after
each: B and its grid; the round trip and the fix, on the slide; B's grid
rescaled; the counter-shear; and B's ticks pulsing on the grey lines.
"""

from __future__ import annotations

import math
from pathlib import Path

import double_shear_transform_1 as shear

from spacetime_lab import FADE_SECONDS, AnimationRenderer, Keyframes, Observer, fade_in, frame_count, pulse, smoothstep
from spacetime_lab.geometry import MARKER_SIZE
from spacetime_lab.latex_text import display
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30
X_RANGE = shear.X_RANGE
T_RANGE = shear.T_RANGE
B_SPEED = shear.B_SPEED

# The timeline, in seconds, following the narration; each step is followed by
# a pause for it. B fades in with its grid. Then, on the slide, the round
# trip, and the fix; then B's grid is rescaled; then the view counter-shears
# until B stands vertical, and B's ticks pulse on the grey grid's lines.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice.
RESCALE_SECONDS = 3.0
COUNTER_SECONDS = shear.COUNTER_SECONDS
DIAGRAM_START = 0.5
ROUND_TRIP_START = beat("round_trip", DIAGRAM_START + FADE_SECONDS + 4.0, earliest=DIAGRAM_START + FADE_SECONDS)
FIX_START = beat("fix", ROUND_TRIP_START + FADE_SECONDS + 6.0, earliest=ROUND_TRIP_START + FADE_SECONDS)
RESCALE_START = beat("rescale", FIX_START + FADE_SECONDS + 5.0, earliest=FIX_START + FADE_SECONDS)
COUNTER_START = beat("counter", RESCALE_START + RESCALE_SECONDS + 4.0, earliest=RESCALE_START + RESCALE_SECONDS)
LANDS_START = beat("lands", COUNTER_START + COUNTER_SECONDS + 1.0, earliest=COUNTER_START + COUNTER_SECONDS)
END = ending(LANDS_START + FADE_SECONDS + 6.0, earliest=LANDS_START + FADE_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)

DIAGRAM_OPACITY = fade_in(DIAGRAM_START)
# How far B's frame is rescaled, from the plain double shear (0) to the
# rescaled one (1).
RESCALE = Keyframes(0.0).hold(RESCALE_START).to(1.0, RESCALE_SECONDS, ease=smoothstep)
# The view's velocity, in units of c: at rest, then counter-sheared to B's.
VIEW_SPEED = Keyframes(0.0).hold(COUNTER_START).to(-B_SPEED, COUNTER_SECONDS, ease=smoothstep)
TICK_PULSE = pulse(LANDS_START)
# The Lorentz factor, as the grid is rescaled by it: its formula and its
# value for B's velocity in the view, one display on a white box, so the
# grid does not run through it, at the view's top left, its size in pixels.
# As the view counter-shears, B's velocity in it falls to 0, and gamma to 1.
GAMMA_OPACITY = fade_in(RESCALE_START)
GAMMA_POSITION = (-4.85, 4.85)
GAMMA_SIZE = 30


def rescale_factor(v: float) -> float:
    """Return the factor each double shear at velocity ``v`` is rescaled by: 1/sqrt(1 - v^2)."""
    return 1.0 / math.sqrt(1.0 - v * v)


def set_double_shear(observer: Observer, v: float, scale: float) -> None:
    """Set ``observer``'s frame to the double shear at velocity ``v``, scaled as a whole by ``scale``: scale * [[1, v], [v, 1]]."""
    observer.set_double_shear_transform(math.atan(scale * v), scale)


def relative_speed(view_speed: float) -> float:
    """Return B's velocity in the view moving at ``view_speed``, in units of c: B_SPEED and ``view_speed`` added relativistically, as the two rescaled double shears compose."""
    return (B_SPEED + view_speed) / (1.0 + B_SPEED * view_speed)


def gamma_display(v: float):
    """Return the Lorentz factor's display for B at velocity ``v`` in the view: its formula, ``v``'s value, and gamma's, to two decimals."""
    text = (
        r"\setlength{\fboxsep}{6pt}\colorbox{white}{$\gamma = \dfrac{1}{\sqrt{1 - v_B^2}} = \dfrac{1}{\sqrt{1 - "
        + f"{abs(v):.2f}"
        + r"^2}} = "
        + f"{rescale_factor(v):.2f}"
        + "$}"
    )
    return display(text, *GAMMA_POSITION, GAMMA_SIZE)


def build_scene() -> tuple:
    """Build the scene: ``double_shear_transform_1``'s, B and its grid, over the grey grid and the light cone; and the Lorentz factor, its formula and its value for B."""
    rest_frame, view, observer_b, b_grid = shear.build_scene()
    gamma = Observer(tag="gamma", pictures=[gamma_display(B_SPEED)])
    rest_frame.sub_observers.append(gamma)
    return rest_frame, view, observer_b, b_grid, gamma


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    rest_frame, view, observer_b, b_grid, gamma = scene
    observer_b.opacity = b_grid.opacity = DIAGRAM_OPACITY.at(seconds)
    gamma.opacity = GAMMA_OPACITY.at(seconds)
    observer_b.time_axis_tick_mark_size = MARKER_SIZE * (1.0 + shear.TICK_PULSE_GROWTH * TICK_PULSE.at(seconds))
    # B's frame, from the plain double shear to the rescaled one; and the
    # view, counter-sheared with the rescaled double shear.
    rescale = RESCALE.at(seconds)
    set_double_shear(observer_b, B_SPEED, 1.0 + rescale * (rescale_factor(B_SPEED) - 1.0))
    u = VIEW_SPEED.at(seconds)
    set_double_shear(view, u, rescale_factor(u))
    gamma.pictures = [gamma_display(relative_speed(u))]
    return rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        title="The Double Shear, Rescaled",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
