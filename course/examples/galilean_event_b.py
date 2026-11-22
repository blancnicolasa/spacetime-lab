"""The same event in observer B's grid: the right half of the Galilean transformation.

``galilean_event_a`` shows an event E in observer A's grid, at x_A = 3 km
and t_A = 2 h, while B moves at v_B = 1 km/h. Here is B's own grid: B is at
rest, on the time axis, and A moves at v_A = -1 km/h, the opposite velocity,
the two still meeting at the origin. E is drawn where it is for B,
x_B = 1 km and t_B = 2 h, read along its guides, which the Galilean
transformation confirms:

    x_B = x_A - v_B t_A = 1 km,    t_B = t_A = 2 h:

the same time, and 1 km from B.

The view, colors and timeline are A's, from ``galilean_event_a``, so the
two play side by side as one picture. B's grid fades in complete with A's,
A gold and B purple, A's velocity beside its worldline, and E with its
guides and coordinates, which pulse once the transformation's result is
shown, matching it.
"""

from __future__ import annotations

from pathlib import Path

import galilean_event_a as view

from spacetime_lab import AnimationRenderer, Observer, pulse

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = view.FRAME_RATE
FRAME_COUNT = view.FRAME_COUNT
X_RANGE = view.X_RANGE
T_RANGE = view.T_RANGE

MATCH_PULSE = pulse(view.MATCH_START)


def build_scene() -> tuple:
    """Build B's view; return its rest frame."""
    return view.build_view("b", view.EVENT_B)


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set B's view, built by ``build_scene``, to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    match = MATCH_PULSE.at(seconds)
    return view.update_view(
        scene,
        seconds,
        observer="b",
        rest=("B", view.B_COLOR),
        moving=("A", view.A_COLOR, -view.SPEED, "$v_A = -1$ km/h"),
        event=view.EVENT_B,
        x_emphasis=match,
        t_emphasis=match,
        velocity_emphasis=0.0,
        rest_emphasis=view.B_REST_PULSE.at(seconds),
        event_emphasis=view.EVENT_PULSE.at(seconds),
    )


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        title="Galilean Transformation: B's Grid",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
