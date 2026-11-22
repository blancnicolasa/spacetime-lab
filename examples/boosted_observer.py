"""A minimal spacetime_lab animation: an observer boosted back and forth inside the Minkowski metric.

The rest frame shows its grid, axes and light cone. Observer B, in gold,
shares the origin; its rapidity swings smoothly from 0 to 0.8, over to -0.8
and back to 0, so its time and space axes close in on the light cone and
open again, while the metric's hyperbolas stay where they are: every
observer measures the same distances.

Run it from any folder; the video is written to
``artifacts/boosted_observer/video/boosted_observer.mp4`` there::

    python examples/boosted_observer.py              # a 10 fps draft
    python examples/boosted_observer.py --fps 30     # the full video
    python examples/boosted_observer.py --frames 0,60,120   # three PNG frames only
"""

from __future__ import annotations

from pathlib import Path

from spacetime_lab import (
    AnimationRenderer,
    Keyframes,
    Observer,
    frame_count,
    minkowski_metric_observer,
    rest_frame_observer,
    smoothstep,
)
from spacetime_lab.geometry import GOLD

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30
X_RANGE = (-4.0, 4.0)
T_RANGE = (-4.0, 4.0)

# B's rapidity over time, in seconds: out to one side, over to the other, back.
RAPIDITY = (
    Keyframes(0.0)
    .hold(1.0)
    .to(0.8, 3.0, ease=smoothstep)
    .to(-0.8, 6.0, ease=smoothstep)
    .to(0.0, 3.0, ease=smoothstep)
    .hold(1.0)
)
FRAME_COUNT = frame_count(RAPIDITY.duration, FRAME_RATE)


def build_scene() -> tuple[Observer, Observer]:
    """Return the rest frame, with the metric and B inside it, and B."""
    metric = minkowski_metric_observer("metric", distances=[1.0, 2.0, 3.0], view_extent=4.0)
    observer_b = Observer(
        tag="observer_b",
        show_time_axis=True,
        show_time_axis_ticks=True,
        time_axis_color=GOLD,
        show_spatial_axis=True,
        show_spatial_axis_ticks=True,
        spatial_axis_color=GOLD,
    )
    rest_frame = rest_frame_observer(sub_observers=[metric, observer_b])
    return rest_frame, observer_b


def main() -> None:
    with AnimationRenderer(ANIMATION_NAME, x_range=X_RANGE, t_range=T_RANGE, title="Boosted observer", frame_rate=FRAME_RATE) as animation:
        rest_frame, observer_b = build_scene()
        for frame in range(FRAME_COUNT):
            observer_b.set_hyperbolic_transform(RAPIDITY.at(frame / FRAME_RATE))
            animation.render(rest_frame)


if __name__ == "__main__":
    main()
