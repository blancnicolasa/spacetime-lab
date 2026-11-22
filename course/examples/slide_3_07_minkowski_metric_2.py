"""Slide 3.07: the Minkowski metric at work, measuring a path segment by segment.

Slide 3.06 read the Minkowski metric off the Lorentz transformation. This
slide puts it to work, as slide 2.05 did with the Galilean metric: centered
on each segment's first event, it measures the path P, Q, R, S and back to
P. PQ, inside the light cone, is a time distance, 3, though Q is almost four
units up the grid; QR, at one time, a space distance, 2; RS, the longest
segment on screen, only 2; and SP, 4. So from now on, only the metric
measures distances: the coordinate grid just labels events with t and x
values.

Chapter 3, slide 7 of the video. The slide frames ``minkowski_metric_2``,
played as it is, in the series' standard layout (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title,
"The metric at work", and the chapters, Minkowski spacetime
current; the diagram on the left; and on the right, the metric, as the
headline, and below it the key points of the narration, bulleted, each
appearing on its beat:

1. measure a path with the Minkowski metric;
2. centered on each segment's first event -- as the metric appears;
3. PQ, inside the light cone: a time distance, 3 -- as it is measured;
4. QR, at one time: a space distance, 2;
5. RS, the longest on screen, yet only 2;
6. only the metric measures; the grid labels events -- as the metric fades.
"""

from __future__ import annotations

from pathlib import Path

import minkowski_metric_2 as metric

from spacetime_lab import AnimationRenderer
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = metric.FRAME_RATE
FRAME_COUNT = metric.FRAME_COUNT

CHAPTER = 3
TITLE = "The metric at work"

# The headline: the metric, as slide 3.06 closed on it.
HEADLINE = [
    (0.5, r"\textbf{Minkowski metric}\\[15.6pt] $\mathrm{d}s^2 = \mathrm{d}x^2 - \mathrm{d}t^2$"),
]

# The key points, each appearing on its beat of the animation's timeline.
POINTS = [
    (0.5, "Measure a path with the Minkowski metric"),
    (metric.METRIC_START, "Centered on each segment's first event"),
    (metric.SIDE_STARTS[0], r"PQ, inside the light cone: a time distance, ${\color{time} 3}$"),
    (metric.SIDE_STARTS[1], r"QR, at one time: a space distance, ${\color{space} 2}$"),
    (metric.SIDE_STARTS[2], r"RS, the longest on screen, yet only ${\color{space} 2}$"),
    (metric.ENDING_START, "Only the metric measures; the grid labels events"),
]

# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   Let's put the Minkowski metric to work,
#   as we did with the Galilean one:
#   let's measure a path, P, Q, R, S, and back to P.
#   .
#   The metric is the [same everywhere],
#   so we center it on the first event of each segment.
#   .
#   [The first segment], from P to Q:
#   Q lies inside the light cone of P, so this is a time distance.
#   The segment crosses two blue hyperbolas and ends on the third:
#   three, although Q is almost four units up the grid.
#   .
#   [The second segment] stays at one time:
#   a space distance, two.
#   .
#   [The third segment] is the longest one on screen,
#   and yet it measures only two.
#   .
#   And [the last segment], back to P: four.
#   .
#   [From now on], the metric is the only correct way to measure distances.
#   The coordinate grid cannot be used for this purpose.
#   [Its role is reduced] to labeling events with t and x values.
#   That's it.
#   .
#
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid the events' names, which the
# transcription may mishear, and numbers, which it may write as digits.
CUES = {
    "metric": "same everywhere",
    "first_segment": "the first segment",
    "second_segment": "the second segment",
    "third_segment": "the third segment",
    "last_segment": "the last segment",
    "ending": "from now on",
    "labels": "its role is reduced",
}


def main() -> None:
    layout = StandardLayout(HEADLINE)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="The Metric at Work",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(x_range=metric.X_RANGE, t_range=metric.T_RANGE, pos=layout.diagram_pos, size=(layout.diagram_size,) * 2)
        scene = metric.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(
                metric.update_scene(scene, seconds),
                slide_labels=band_labels + layout.key_points(POINTS, seconds),
                slide_pictures=layout.headline_pictures(seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
