"""Slide 3.05: the double shear's scaling problem, fixed by rescaling each shear, and the retry.

Slide 3.02 found B's grid too small after shearing both ways. This
slide works out why, and fixes it: the round trip scales B by 1 - v_B^2;
splitting the correction evenly between the two shears rescales each by
1/sqrt(1 - v_B^2). Retried with the rescaled double shear, B's grid lands
exactly on the grey one.

Chapter 3, slide 5 of the video. The slide frames ``double_shear_fixed_1``,
played as it is, in the series' standard layout (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title, "The
double shear, rescaled", and the chapters, Minkowski spacetime current; the
diagram on the left; and on the right, the double shear, as slide 3.02 has
it, as the headline; below it the derivation, built step by step and kept
on screen -- the round trip, then the rescaled double shear; and below that
the key points of the narration, bulleted, each appearing on its beat:

1. not reversible: it shrinks by 1 - v_B^2 -- as the round trip appears;
2. split the fix between both shears -- as the rescaled double shear
   appears;
3. let's rescale B's grid -- as it grows;
4. and shear in both directions again -- as the view counter-shears;
5. B's ticks now land on the grey grid -- as they pulse;
6. the heart of special relativity, rediscovered -- to close.
"""

from __future__ import annotations

from pathlib import Path

import double_shear_fixed_1 as fixed
import slide_3_02_double_shear as previous

from spacetime_lab import AnimationRenderer
from spacetime_lab.narration import beat
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = fixed.FRAME_RATE
FRAME_COUNT = fixed.FRAME_COUNT

CHAPTER = 3
TITLE = "The double shear, rescaled"

DOUBLE_SHEAR = r"\begin{bmatrix} 1 & -v_B \\ -v_B & 1 \end{bmatrix}"
# The headline: the double shear, as slide 3.02 has it.
HEADLINE = [
    (
        fixed.DIAGRAM_START,
        r"\textbf{Double shear}\\[15.6pt] $" + previous.B_COORDINATES + " = " + DOUBLE_SHEAR + previous.A_COORDINATES + "$",
    ),
]

# The derivation, below the headline: the round trip, then the fix.
DERIVATION = [
    (fixed.ROUND_TRIP_START, r"\textbf{Not reversible}"),
    (fixed.ROUND_TRIP_START, r"$T(-v_B)\,\vec{b} = (1 - v_B^2)\,\vec{a}$"),
    (fixed.FIX_START, r"\textbf{Rescaled double shear}", True),
    (
        fixed.FIX_START,
        "$" + previous.B_COORDINATES + r" = \frac{1}{\sqrt{1 - v_B^2}}" + DOUBLE_SHEAR + previous.A_COORDINATES + "$",
    ),
]
POINTS_GAP = 50

# The closing's key point, on its cue as the narration draws the lesson;
# without narration, a moment after B's ticks land.
HEART_START = beat("heart", fixed.LANDS_START + 3.0, earliest=fixed.LANDS_START)

# The key points, each appearing on its beat of the animation's timeline.
POINTS = [
    (fixed.ROUND_TRIP_START, r"Not reversible: it shrinks by $1 - v_B^2$"),
    (fixed.FIX_START, "Split the fix between both shears"),
    (fixed.RESCALE_START, "Let's rescale B's grid"),
    (fixed.COUNTER_START, "And shear in both directions again"),
    (fixed.LANDS_START, "B's ticks now land on the grey grid"),
    (HEART_START, "The heart of special relativity, rediscovered"),
]


# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   Here is B again, at zero point six times the speed of light,
#   with its grid, double sheared.
#   .
#   [Recall the problem]: applied both ways,
#   the double shear shrinks everything by one minus v B squared.
#   .
#   [The fix is] the Lorentz factor we just found:
#   it rescales each shear by one over the square root of one minus v B squared,
#   splitting the correction evenly between the two directions,
#   just as our assumption required.
#   .
#   [Let's rescale] the grid of B.
#   .
#   [Now let's] shear back, in both directions,
#   until B stands upright, as before.
#   .
#   [This time], the ticks of B land exactly on the grey grid.
#   The double shear, rescaled by the Lorentz factor,
#   keeps the light cone, keeps the scale, and is reversible.
#   .
#   [And with this], we have just rediscovered
#   the heart of special relativity,
#   with nothing more than a few shears and simple algebra.
#   .
#
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid the observers' names, such as "B",
# often heard as "p", and "shear", which the transcription may hear as
# "sheer".
CUES = {
    "round_trip": "recall the problem",
    "fix": "the fix is",
    "rescale": "let's rescale",
    "counter": "now let's",
    "lands": "this time",
    "heart": "and with this",
}


def main() -> None:
    layout = StandardLayout(HEADLINE)
    derivation = layout.stack(DERIVATION)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="The Double Shear, Rescaled",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(x_range=fixed.X_RANGE, t_range=fixed.T_RANGE, pos=layout.diagram_pos, size=(layout.diagram_size,) * 2)
        scene = fixed.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(
                fixed.update_scene(scene, seconds),
                slide_labels=band_labels + layout.key_points(POINTS, seconds, top=derivation.bottom + POINTS_GAP),
                slide_pictures=layout.headline_pictures(seconds) + derivation.pictures(seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
