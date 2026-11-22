"""Slide 4.05: the worldline built by parallel transport takes the most proper time: a geodesic.

Slide 4.04 built a free-falling worldline by parallel transport. This
slide opens on its claim: the worldline takes the most proper time, so it
is called straight, a geodesic. Recalling slide 3.11, where the straight
worldline took the most proper time, it compares two steps of it, A -> B
-> B', two units of proper time, with the grid's straight line, A -> B',
which seems longer, measured in one leg with the metric at A; but that is
not fair, as the metric at A holds only near A: split into two legs of
equal proper time, each measured with the metric where it starts, it is
shorter. Then any fair path, a stop M with equal legs: above the one-unit
curve of the metric at A, the first leg is longer than one unit; below
that of the reverse metric of B' (slide 4.03), the second is; to beat the
worldline, a stop must lie in both regions, shaded, and they meet only at
B, so no fair path takes more than two units. Its conclusion: Newton's apple follows a geodesic, and is
inertial. With steps this
coarse the curves overlap by a hair; with smaller steps, they touch
exactly at B. Not a formal proof, the slide says, but the idea behind
one: Taylor and Wheeler's principle of maximal aging.

Chapter 4, slide 5 of the video, in the series' standard layout (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title,
"Geodesics in spacetime", and the chapters, Schwarzschild spacetime current; on
the left, ``schwarzschild_fair_stop_1``, played on the narration's beats;
on the right, the headline, the comparison,
then the geodesic, Taylor and Wheeler's book cited at the slide's bottom
as the narration names the principle, and below it the key points of the
narration, each appearing on its cue. A first draft, to refine.
"""

from __future__ import annotations

from pathlib import Path

import schwarzschild_fair_stop_1 as fair

from spacetime_lab import FADE_SECONDS, AnimationRenderer, frame_count
from discover_spacetime import references
from spacetime_lab.narration import beat, ending
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band, reference_footer

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = fair.FRAME_RATE

CHAPTER = 4
TITLE = "Geodesics in spacetime"

# The key points the narration makes between and after the animation's
# beats, each on its cue; without narration, a moment after the beat
# before.
CATCH_START = beat("catch", fair.CHORD_START + 4.0, earliest=fair.CHORD_START + FADE_SECONDS)
PROOF_START = beat("proof", fair.NONE_START + 6.0, earliest=fair.NONE_START + fair.PULSE_SECONDS)
CONCLUSION_START = beat("conclusion", PROOF_START + 10.0, earliest=PROOF_START + FADE_SECONDS)
END = ending(max(fair.END, CONCLUSION_START + 8.0), earliest=max(fair.NONE_START + fair.PULSE_SECONDS, CONCLUSION_START + FADE_SECONDS))
FRAME_COUNT = frame_count(END, FRAME_RATE)

# The headline: the claim, named from the start.
HEADLINE = [(0.5, r"\textbf{Geodesic$^{1}$}\\[15.6pt] The worldline that takes the most proper time")]

# The key points, each appearing on its beat.
POINTS = [
    (fair.CHAIN_START, r"Two steps of the worldline: $1 + 1 = 2$"),
    (fair.CHORD_START, "The grid's straight line, in one leg: slightly more"),
    (CATCH_START, "Not fair: the metric at A holds only near A"),
    (fair.SPLIT_START, "In two equal legs: slightly less"),
    (fair.KISS_START, "Every fair path loses: take a fair stop M"),
    (fair.ABOVE_START, "Above the metric at A, the first leg is over one unit"),
    (fair.BELOW_START, "Below the reverse metric of B', the second is"),
    (fair.BOTH_START, "To beat our worldline, a stop must lie in both"),
    (fair.MEET_START, "But the two regions meet only at B"),
    (fair.NONE_START, "No fair path takes more than two units"),
    (PROOF_START, r"Not a formal proof, but the idea behind one$^{1}$"),
    (CONCLUSION_START, "Newton's apple follows a geodesic: it is inertial"),
]

# Taylor and Wheeler's book, the edition the narration was checked
# against, cited from the start, with the headline.
REFERENCES = [(0.5, [references.TAYLOR_WHEELER_1992])]

# The narration's script, a first draft; each "." marks a pause, and
# [brackets] mark the cues:
#
#   .
#   The last slide built a worldline by parallel transport.
#   It takes the most proper time, so we call it straight:
#   such a worldline is called a geodesic.
#   This is not obvious, and this slide shows why it holds.
#   .
#   In the last chapter, the twin who stayed home followed a straight worldline,
#   and it took the most proper time.
#   .
#   [Here are two steps] of our worldline, from A to B, then to B prime:
#   one unit of proper time each, two in all.
#   On the grid, the line from A straight to B prime looks straighter.
#   [Measured with] the metric at A, it takes slightly more than two.
#   .
#   [But here is] the catch: this measure is not fair.
#   We approximate spacetime with tangent spaces,
#   and the metric at A holds only near A.
#   Our worldline is measured in two legs of equal proper time,
#   so the line to B prime must be as well.
#   .
#   [Split into two] equal legs, each measured with the metric where it starts,
#   it takes slightly less than two: our worldline wins.
#   .
#   [Every fair path] loses the same way.
#   Take any fair stop M: its two legs are equal.
#   .
#   [Above the curve] of the metric at A,
#   the first leg is longer than one unit.
#   .
#   [Below the curve] of the reverse metric of B prime,
#   the second leg is longer than one unit.
#   .
#   [To beat our worldline], a fair path needs both:
#   its stop must lie in both regions.
#   [But the two regions] meet only at B.
#   [So no fair path] takes more than two units,
#   and only our worldline reaches two.
#   With steps this coarse, the curves overlap by a hair;
#   with smaller steps, they touch exactly at B.
#   .
#   [This is not] a formal proof, but it is the idea behind one:
#   for smooth spacetimes and nearby paths, mathematicians make it rigorous.
#   Taylor and Wheeler call this the principle of maximal aging:
#   between two events, a free-falling object follows
#   the worldline that takes the most proper time.
#   .
#   [With this], we have shown that Newton's apple follows a geodesic,
#   the worldline that takes the most proper time.
#   A geodesic is straight, by definition,
#   so the apple is not accelerating in spacetime: it is inertial.
#   On the next slide, we explain why Newton is accelerating in spacetime.
#   .
#
# The narration's cues: for each of the slide's beats, the phrase at whose
# first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid the events' letters, which the
# transcription may hear as words.
CUES = {
    "chain": "here are two steps",
    "chord": "measured with",
    "catch": "but here is",
    "split": "split into two",
    "kiss": "every fair path",
    "above": "above the curve",
    "below": "below the curve",
    "both": "to beat our",
    "meet": "but the two regions",
    "none": "so no fair path",
    "proof": "this is not",
    "conclusion": "with this",
}


def main() -> None:
    layout = StandardLayout(HEADLINE)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="Geodesics in Spacetime",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(
            x_range=fair.X_RANGE, t_range=fair.T_RANGE, pos=layout.diagram_pos, size=(layout.diagram_size,) * 2,
            orientation=fair.ORIENTATION,
        )
        scene = fair.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(
                fair.update_scene(scene, min(seconds, fair.END - 1.0 / FRAME_RATE)),
                slide_labels=band_labels + layout.key_points(POINTS, seconds) + reference_footer(REFERENCES, seconds),
                slide_pictures=layout.headline_pictures(seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
