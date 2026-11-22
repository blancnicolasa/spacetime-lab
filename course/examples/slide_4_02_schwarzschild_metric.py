"""Slide 4.02: the Schwarzschild metric, and how it deforms near the horizon.

Slide 4.01 named the Schwarzschild metric. This slide shows it: its
equation, the spacetime around a mass, which depends on the distance r from
the mass's center but not on the time t; the grid it is drawn on, the
coordinates of an observer far away, which, as the viewer knows by now,
only labels events, near the mass or far from it -- only the metric
measures; the event horizon, at the Schwarzschild
radius, named but left aside, as many other videos cover it; then the
metric itself, placed on the grid, moved in time, where it keeps its shape,
and toward the horizon, where it deforms, and back. It closes on the
question the chapter answers: objects move in straight lines, yet a
vertical line, with the same metric all along, is not straight in this
spacetime.

Chapter 4, slide 2 of the video, in the series' standard layout (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title,
"The Schwarzschild metric", and the chapters, Schwarzschild spacetime
current; on the left, ``schwarzschild_metric_1``, played on the narration's
beats; on the right, the metric's equation as the headline, simplified as
the narration chooses the diagram's units, G = c = 1 and M = 1/2, so that
r_s = 1; Schwarzschild's
paper cited at the slide's bottom, and below it the key points of the
narration, each appearing on its cue. The metric is written as the series
writes it, space-positive, as on slide 3.06. A first draft, to refine.
"""

from __future__ import annotations

from pathlib import Path

import schwarzschild_metric_1 as metric

from spacetime_lab import FADE_SECONDS, AnimationRenderer, frame_count
from discover_spacetime import references
from spacetime_lab.narration import beat, ending
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band, reference_footer

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = metric.FRAME_RATE

CHAPTER = 4
TITLE = "The Schwarzschild metric"

# The key points the narration makes between the animation's beats, each on
# its cue; without narration, a moment after the beat before.
UNITS_START = beat("units", 4.0, earliest=0.5 + FADE_SECONDS)
DEPENDS_START = beat("depends", UNITS_START + 3.0, earliest=UNITS_START + FADE_SECONDS)
GRID_START = beat("grid", metric.HORIZON_START - 3.0, earliest=DEPENDS_START + FADE_SECONDS)
CAREFUL_START = beat("careful", metric.HORIZON_START - 1.5, earliest=GRID_START + FADE_SECONDS)
END = ending(metric.END, earliest=metric.UP_START + metric.UP_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)

# The headline: the metric, space-positive, as slide 3.06 writes
# Minkowski's, and the Schwarzschild radius, which sets the horizon; then, as
# the narration chooses the units, the same metric simplified, G = c = 1 and
# M = 1/2 making r_s = 1, as the diagram draws it.
HEADLINE = [
    (
        0.5,
        r"\textbf{Schwarzschild metric$^{1}$}\\[15.6pt] "
        r"$\mathrm{d}s^2 = -\left(1 - \dfrac{r_s}{r}\right) c^2\,\mathrm{d}t^2 + \left(1 - \dfrac{r_s}{r}\right)^{-1} \mathrm{d}r^2$"
        r"\\[12pt] $r_s = \dfrac{2GM}{c^2}$",
    ),
    (
        UNITS_START,
        r"\textbf{Schwarzschild metric$^{1}$}\\[15.6pt] "
        r"$\mathrm{d}s^2 = -\left(1 - \dfrac{1}{r}\right) \mathrm{d}t^2 + \left(1 - \dfrac{1}{r}\right)^{-1} \mathrm{d}r^2$"
        r"\\[12pt] $G = c = 1,\ M = \tfrac{1}{2}\ \Rightarrow\ r_s = 1$",
    ),
]

# The key points, each appearing on its beat.
POINTS = [
    (DEPENDS_START, r"It depends on $r$, not on $t$"),
    (GRID_START, "The grid: the coordinates of a far observer"),
    (CAREFUL_START, "The grid only labels events: only the metric measures"),
    (metric.HORIZON_START, r"At $r = r_s = 1$: the event horizon"),
    (metric.METRIC_START, "The metric holds only at its event, or very near it"),
    (metric.IN_TIME_START, "Moving in time, the metric keeps its shape"),
    (metric.TOWARD_START, "Near the horizon, it deforms strongly"),
    (metric.STRAIGHT_START, "Objects naturally move in straight lines"),
    (metric.VERTICAL_START, "Yet a vertical line is not straight here"),
]

# Schwarzschild's paper, cited from the start, with the headline.
REFERENCES = [(0.5, [references.SCHWARZSCHILD_1916])]

# The narration's script, a first draft; each "." marks a pause, and
# [brackets] mark the cues:
#
#   .
#   This is the Schwarzschild metric in 1+1 dimensions:
#   the spacetime around a mass, such as a planet or a star.
#   r is the distance from its center,
#   and r s, the Schwarzschild radius, depends on its mass.
#   [We chose] M to be 0.5, so r s is 1 in the units of the diagram.
#   .
#   [Notice that it depends] on r, but not on t:
#   the metric is the same at all times.
#   Other models, with several moving masses,
#   give metrics that change in time.
#   .
#   [On the diagram], time runs up and the distance r runs horizontally,
#   both in units of the Schwarzschild radius.
#   In these units, the diagram looks the same for any mass.
#   The grid gives the coordinates of an observer far away from the mass.
#   .
#   [By now, you know] that the grid cannot be used to measure distances,
#   neither close to the mass nor far away from it:
#   it only labels events.
#   Only the metric measures.
#   .
#   At the Schwarzschild radius, r equals 1, [lies the event horizon] of the black hole.
#   It is not the focus of this course:
#   many other videos cover black holes and their horizons.
#   .
#   [Let's place the metric] on the grid, far from the horizon.
#   Here, it looks almost like the Minkowski metric.
#   But it holds only at the event where it is placed, or very near it:
#   the spacetime changes from one place to the next.
#   The metric describes a flat spacetime, the tangent space,
#   that touches the Schwarzschild spacetime only at that event.
#   That is why its drawing fades away from that event.
#   .
#   [Moving in time], it keeps its shape:
#   the metric does not depend on t.
#   .
#   [Now toward the horizon]: halfway, it barely changes,
#   but close to the horizon, it deforms strongly.
#   A unit of proper time spans ever more coordinate time,
#   and a unit of proper distance ever less of r.
#   .
#   [And back]: down in time, then out again,
#   the deformation undoes itself: it depends on r alone.
#   .
#   [Objects naturally move] in straight lines.
#   But in this spacetime, what is straight is no longer obvious.
#   .
#   [Take a vertical line]: its metric is the same all along it,
#   and yet it is not a straight line in this spacetime.
#   The next slides show why.
#   .
#
# The narration's cues: for each of the slide's beats, the phrase at whose
# first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid "r", which the transcription may hear
# as "are", and "t".
CUES = {
    "units": "we chose",
    "depends": "notice that it depends",
    "grid": "on the diagram",
    "careful": "by now you know",
    "horizon": "lies the event horizon",
    "metric": "let's place",
    "in_time": "moving in time",
    "toward": "now toward the horizon",
    "back": "and back",
    "straight": "objects naturally move",
    "vertical": "take a vertical line",
}


def main() -> None:
    layout = StandardLayout(HEADLINE)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="The Schwarzschild Metric",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(
            x_range=metric.X_RANGE, t_range=metric.T_RANGE, pos=layout.diagram_pos, size=(layout.diagram_size,) * 2,
            orientation=metric.ORIENTATION,
        )
        scene = metric.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(
                metric.update_scene(scene, seconds),
                slide_labels=band_labels + layout.key_points(POINTS, seconds) + reference_footer(REFERENCES, seconds),
                slide_pictures=layout.headline_pictures(seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
