"""Slide 2.06: the Galilean transformation shears the whole spacetime, and preserves its distances.

Slide 2.05 read the metric off the transformation. This slide shows what
the transformation does to spacetime as a whole: sheared at any angle, its
events slide along horizontal lines, the farther from the origin in time,
the faster; every worldline, the accelerated one too, is carried along. Yet
a space distance and a time distance, each measured with the metric
centered on its first event, which follows that event through the swings,
stay the same at every angle: the transformation preserves both.

Chapter 2, slide 6 of the video. The slide frames ``galilean_transform_1``,
played as it is, in the series' standard layout (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title,
"The Galilean transformation", and the chapters, Galilean spacetime
current; the diagram on the left; and on the right, the transformation, as
a matrix, time first, as the headline, with below it the key points of the
narration, bulleted, each appearing on its beat as the shear swings:

1. two inertial observers, one accelerated -- as the worldlines appear;
2. accelerated, yet inertial at each instant -- as the tangent appears;
3. now we shear the whole spacetime -- as the first swing starts;
4. events slide along equidistant lines from the origin -- as the
   narration says it, the frame swinging on;
5. the farther in time, the faster they slide -- likewise;
6. the accelerated worldline shears like any other -- likewise;
7. in red, a space distance, d_sigma = 2 km -- as it appears, before the
   metric glides to its first event;
8. at any angle, d_sigma stays 2 km -- as the swings resume around it;
9. in blue, a time distance, d_tau = 2 h -- as it replaces the red one,
   the metric gliding to its first event;
10. and d_tau stays 2 h: both are preserved -- as the last swings start
    around it;

and, as the narration closes the chapter, once the headline has changed:

11. all observers agree on distances;
12. the next chapter: Minkowski spacetime;
13. historically, spacetime was born with special relativity;
14. here, we built it on Newtonian physics first.

To close, the headline states what the swings show: shearing shows
spacetime through different observers' eyes.

All the text, its math included, is typeset in the labels' font, by LaTeX
(see ``spacetime_lab.latex_text``). Time is blue, space red.
"""

from __future__ import annotations

from pathlib import Path

import galilean_transform_1 as transform

from spacetime_lab import AnimationRenderer
from discover_spacetime import references
from spacetime_lab.narration import beat
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band, reference_footer

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = transform.FRAME_RATE
FRAME_COUNT = transform.FRAME_COUNT

CHAPTER = 2
TITLE = "The Galilean transformation"

# The headline: the transformation, as slide 2.05 has it, pinned through the
# swings; and, to close, what they show.
HEADLINE = [
    (
        transform.A_START,
        r"\textbf{Galilean transformation}\\[15.6pt] $\begin{bmatrix} t_B \\ x_B \end{bmatrix} = "
        r"\begin{bmatrix} 1 & 0 \\ -v_B & 1 \end{bmatrix} \begin{bmatrix} t_A \\ x_A \end{bmatrix}$",
    ),
    (transform.ENDING_START, r"\textbf{Shearing shows spacetime through different observers' eyes}"),
]

# The conclusion's key points, each on its cue as the narration closes the
# chapter; without narration, one a second after the headline's last
# message, so all show before the animation ends.
AGREE_START = beat("agree", transform.ENDING_START + 1.0, earliest=transform.ENDING_START)
NEXT_START = beat("next", AGREE_START + 1.0, earliest=AGREE_START)
HISTORY_START = beat("history", NEXT_START + 1.0, earliest=NEXT_START)
AROUND_START = beat("around", HISTORY_START + 1.0, earliest=HISTORY_START)

# A key point held back by its animation step appears on its cue all the
# same: the beat read without its earliest, the narration's own time.
SPATIAL_POINT = beat("spatial", transform.SPATIAL_START)

# The key points, each appearing on its beat of the animation's timeline.
POINTS = [
    (transform.ACCELERATED_START, "Two inertial observers, one accelerated"),
    (transform.TANGENT_START, "Accelerated, yet inertial at each instant"),
    (transform.SWINGS_START, "Now we shear the whole spacetime"),
    (transform.SLIDE_POINT_START, "Events slide along equidistant lines from the origin"),
    (transform.FASTER_POINT_START, "The farther in time, the faster they slide"),
    (transform.CLEAN_POINT_START, "The accelerated worldline shears like any other"),
    (SPATIAL_POINT, r"In red, a space distance: ${\color{space} \mathrm{d}\sigma} = 2$ km"),
    (transform.SPATIAL_SWINGS_START, r"At any angle, ${\color{space} \mathrm{d}\sigma}$ stays 2 km"),
    (transform.TEMPORAL_START, r"In blue, a time distance: ${\color{time} \mathrm{d}\tau} = 2$ h"),
    (transform.TEMPORAL_SWINGS_START, r"And ${\color{time} \mathrm{d}\tau}$ stays 2 h: both are preserved"),
    (AGREE_START, "All observers agree on distances"),
    (NEXT_START, "The next chapter: Minkowski spacetime"),
    (HISTORY_START, r"Historically, spacetime was born with special relativity$^{1}$"),
    (AROUND_START, "Here, we built it on Newtonian physics first"),
]

# The works the narration names, at the slide's bottom, each group with the
# key point that refers to it.
REFERENCES = [(HISTORY_START, [references.MINKOWSKI_1909])]

# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   Here is observer A, in gold, at rest.
#   [Next to it], observer B, in purple, moving at a steady speed.
#   [And a third observer], in green, who accelerates.
#   So, two inertial observers, and one accelerated.
#   .
#   The Galilean transformation [relates inertial] observers only.
#   But we can still draw an accelerated observer in their diagrams,
#   and at each instant, it moves just like an inertial observer
#   with the same velocity:
#   along the tangent to its worldline.
#   .
#   [Now, let's] shear the whole spacetime,
#   back and forth,
#   with the metric centered on the origin.
#   .
#   The [diagram shows] the events sliding along its horizontal lines,
#   the lines of events equidistant from the origin in time.
#   .
#   [The farther] an event is from the origin in time,
#   the faster it slides.
#   On the line t equals zero, the events stay put.
#   .
#   [The accelerated] worldline is sheared
#   like any inertial one: its turns stretch,
#   but it remains the same worldline.
#   .
#   .
#   [Now, in red], a space distance:
#   two events at the same time,
#   two kilometers apart.
#   Let's center the metric on its first event.
#   .
#   [And swing again].
#   At any angle, the other end stays on the second red dot:
#   the red distance stays two kilometers.
#   .
#   [And now in blue], a time distance:
#   two events, two hours apart.
#   The metric moves to its first event.
#   .
#   [Let's swing once more].
#   The other end slides along the second blue line:
#   the blue distance stays two hours.
#   Both distances are preserved.
#   .
#   So shearing shows spacetime
#   [through the eyes] of different observers,
#   and [they all agree] on the distances:
#   in other words: the shear transformation preserves distances.
#   .
#   .
#   This closes our chapter on Galilean spacetime.
#   Its concepts and ideas will be the basis of [the next one]:
#   Minkowski spacetime, which is the spacetime of special relativity.
#   [Historically], the concept of spacetime
#   was developed by Minkowski for special relativity.
#   We have gone [the other way around]:
#   we built the idea of spacetime on Newtonian physics first,
#   where it is easier to see,
#   and we will now carry it over to special relativity.
#   .
#
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid the observers' names, such as "B",
# often heard as "p", numbers, which the transcription may write as digits,
# and "shear", which it may hear as "sheer".
CUES = {
    "b": "next to it",
    "accelerated": "and a third observer",
    "tangent": "relates inertial",
    "swings": "now let's",
    "slide": "the diagram shows",
    "faster": "the farther",
    "clean": "the accelerated",
    "spatial": "now in red",
    "spatial_swings": "and swing again",
    "temporal": "and now in blue",
    "temporal_swings": "let's swing once more",
    "ending": "through the eyes",
    "agree": "they all agree",
    "next": "the next one",
    "history": "historically",
    "around": "the other way around",
}


def main() -> None:
    layout = StandardLayout(HEADLINE)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="The Galilean Transformation",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(x_range=transform.X_RANGE, t_range=transform.T_RANGE, pos=layout.diagram_pos, size=(layout.diagram_size,) * 2)
        scene = transform.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(
                transform.update_scene(scene, seconds),
                slide_labels=band_labels + layout.key_points(POINTS, seconds) + reference_footer(REFERENCES, seconds),
                slide_pictures=layout.headline_pictures(seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
