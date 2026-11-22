"""Slide 3.15: shrinking the steps: the uniformly accelerated worldline is a hyperbola.

Slide 3.14 built uniform acceleration from boosts: the same rapidity gained
over the same proper time. Its chain is only an approximation, each vector
keeping its starting rapidity a whole step long. This slide shrinks the
steps, keeping the acceleration: half, a quarter, an eighth, the rapidity
step shrinking with the proper-time step. Each chain reaches further along
the same proper time, 5, bending sooner, closer to the light cone, where a
unit of proper time is drawn ever longer. In the limit, the chain becomes
the worldline of constant proper acceleration: a hyperbola, blue as a
timelike one, approaching the light cone without ever reaching it.

Chapter 3, slide 15 of the video, the chapter's last. The slide frames
``minkowski_uniform_acceleration_2``, played as it is, in the series'
standard layout (see ``discover_spacetime.slides.StandardLayout``): the navy
band with the title, "The accelerated worldline", and the chapters,
Minkowski spacetime current; the diagram on the left; and on the right the
key points of the narration, bulleted, each appearing on its beat:

1. the chain of rapidity gains, steps of one year;
2. halve the steps, keep the acceleration -- as the second chain is drawn;
3. the same proper time reaches further -- as the third is drawn;
4. in the limit: a hyperbola -- as the exact worldline is drawn;
5. it nears the light cone, never reaching it -- to close.

The headline goes from the approximation to the exact worldline: first
each step, t and x as sums of cosh(eta) and sinh(eta) times the proper-time
step, eta = a tau; in the limit, the exact worldline, t = sinh(a tau)/a,
x = (cosh(a tau) - 1)/a; to close, the hyperbola, (x + 1/a)^2 - t^2 =
1/a^2.
"""

from __future__ import annotations

from pathlib import Path

import minkowski_uniform_acceleration_2 as refined

from spacetime_lab import AnimationRenderer
from spacetime_lab.narration import beat
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = refined.FRAME_RATE
FRAME_COUNT = refined.FRAME_COUNT

CHAPTER = 3
TITLE = "The accelerated worldline"

# The closing's key point, on its cue; without narration, once the exact
# worldline is drawn.
NEVER_START = beat("never", refined.EXACT_COMPLETE_TIME + 2.0, earliest=refined.EXACT_COMPLETE_TIME)

# The headline, from the approximation to the exact worldline, on the
# narration's beats: first each step of the chain, the legs of slide 3.13
# scaled by the step's proper time, the rapidity growing as a tau; then, in
# the limit, the sums become integrals, solved exactly; to close, the
# hyperbola's own formula, whose asymptotes are the light cone.
HEADLINE = [
    (
        0.5,
        r"\textbf{Step by step, $\eta = a\tau$}\\[15.6pt] "
        r"$t \approx \sum \cosh\eta\,\Delta\tau, \quad x \approx \sum \sinh\eta\,\Delta\tau$",
    ),
    (
        refined.EXACT_START,
        r"\textbf{The exact worldline}\\[15.6pt] "
        r"$t = \dfrac{\sinh a\tau}{a}, \quad x = \dfrac{\cosh a\tau - 1}{a}$",
    ),
    (
        NEVER_START,
        r"\textbf{A hyperbola}\\[15.6pt] "
        r"$\left(x + \dfrac{1}{a}\right)^2 - t^2 = \dfrac{1}{a^2}$",
    ),
]

# The key points, each appearing on its beat of the animation's timeline.
POINTS = [
    (refined.PASS_STARTS[0], "The chain of rapidity gains, steps of one year"),
    (refined.PASS_STARTS[1], "Halve the steps, keep the acceleration"),
    (refined.PASS_STARTS[2], "The same proper time reaches further"),
    (refined.EXACT_START, r"In the limit: a ${\color{time}\textrm{hyperbola}}$"),
    (NEVER_START, "It nears the light cone, never reaching it"),
]

# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   Here is the chain of the last slide, in steps of one unit.
#   It is only an approximation of constant acceleration:
#   a rapidity gain of zero point five per unit of proper time.
#   Each vector keeps its starting rapidity for a whole step.
#   Each step climbs the hyperbolic cosine of the rapidity
#   times its proper time, and moves across the hyperbolic sine:
#   the chain is a sum of steps.
#   .
#   [Let's halve the steps],
#   keeping the acceleration the same:
#   the rapidity step shrinks with the proper-time step.
#   .
#   [Halve them again].
#   The same proper time, five, now reaches further:
#   each step bends the worldline sooner.
#   .
#   [And once more].
#   .
#   [In the limit], the chain becomes a smooth worldline.
#   As in the accelerated trip, the sum becomes an integral,
#   and this one can be solved exactly.
#   This is the worldline of constant acceleration.
#   .
#   [Look how it bends] toward the light cone,
#   nearing it forever without ever reaching it:
#   however long the traveller accelerates,
#   it never reaches the speed of light.
#   .
#   We have now covered acceleration in Minkowski spacetime.
#   This closes our chapter on special relativity.
#   Next, we turn to gravity.
#   .
#
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid numbers, which the transcription may
# write as digits.
CUES = {
    "half_steps": "let's halve the steps",
    "quarter_steps": "halve them again",
    "eighth_steps": "and once more",
    "exact": "in the limit",
    "never": "look how it bends",
}


def main() -> None:
    layout = StandardLayout(HEADLINE)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="The Accelerated Worldline",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(x_range=refined.X_RANGE, t_range=refined.T_RANGE, pos=layout.diagram_pos, size=(layout.diagram_size,) * 2)
        scene = refined.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(
                refined.update_scene(scene, seconds),
                slide_labels=band_labels + layout.key_points(POINTS, seconds),
                slide_pictures=layout.headline_pictures(seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
