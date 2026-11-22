"""Slide 3.03: the double shear's metric, read off its formula as slide 2.05 did, and its second problem: it is not reversible.

Slide 3.02 found the double shear's first problem, scaling. This slide reads
its metric off the formula, the way slide 2.05 read the Galilean one, time
first: B's vector tau, [d_tau; 0], gives the events at time distance d_tau
from O, t_A = d_tau / (1 - v_B^2) and x_A = v_B d_tau / (1 - v_B^2);
squared and subtracted, the speed cancels only once, t_A^2 - x_A^2 =
d_tau t_A, a blue curve t^2 - x^2 = d_tau t; and space alike, a red curve
x^2 - t^2 = d_sigma x. Then B, at rest, its ticks on the curves; gradually
sheared, as slide 3.02 draws it, the grey grid double-sheared, its ticks
fall short of the curves. The shear that draws B and the formula that
measures it disagree: the double shear is not reversible. By how much is
left to slide 3.04, which derives the factor.

Chapter 3, slide 3 of the video. The slide frames ``double_shear_metric_1``,
played as it is, in the series' standard layout (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title, "The
double shear's metric", and the chapters, Minkowski spacetime current; the
diagram on the left; and on the right, the double shear, as slide 3.02 has
it, as the headline, and below it the derivation, built step by step and
kept on screen, as on slide 2.05:

- Time distance, in blue: [d_tau; 0] in the double shear; its solution;
  then, squared, t_A^2 - x_A^2 = d_tau t_A;
- Space distance, in red: [0; d_sigma] in it; its solution; then
  x_A^2 - t_A^2 = d_sigma x_A.

Once both families of curves are drawn, the derivation fades and its short
version takes its place, the two curves' equations, with below it the key
points of the narration, bulleted, each appearing on its beat:

1. the double shear's metric: these curves;
2. at rest, B's ticks sit on the curves -- as B appears, at rest;
3. sheared, they fall short of the curves -- as B is gradually sheared to
   0.6c, its ticks leaving the curves, then pulsing;
4. the double shear is not reversible;
5. double shear: almost correct;
6. only one scaling factor off;
7. known as the Lorentz factor -- leading to slide 3.04.
"""

from __future__ import annotations

from pathlib import Path

import double_shear_metric_1 as metric
import slide_3_02_double_shear as previous

from spacetime_lab import FADE_SECONDS, AnimationRenderer, Keyframes, smoothstep
from spacetime_lab.narration import beat
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = metric.FRAME_RATE
FRAME_COUNT = metric.FRAME_COUNT

CHAPTER = 3
TITLE = "The double shear's metric"

DOUBLE_SHEAR = r"\begin{bmatrix} 1 & -v_B \\ -v_B & 1 \end{bmatrix}"
A_COORDINATES = previous.A_COORDINATES
# The headline: the double shear, as slide 3.02 has it.
HEADLINE = [
    (
        metric.DIAGRAM_START,
        r"\textbf{Double shear}\\[15.6pt] $" + previous.B_COORDINATES + " = " + DOUBLE_SHEAR + A_COORDINATES + "$",
    ),
]

# Each family's last step, its solution squared, on its cue, before the
# curves it gives; without narration, halfway from its solution to them.
TIME_SQUARE_START = beat(
    "time_square",
    (metric.TIME_SOLUTION_START + FADE_SECONDS + metric.TIME_CURVES_START) / 2,
    earliest=metric.TIME_SOLUTION_START + FADE_SECONDS,
)
SPACE_SQUARE_START = beat(
    "space_square",
    (metric.SPACE_SOLUTION_START + FADE_SECONDS + metric.SPACE_CURVES_START) / 2,
    earliest=metric.SPACE_SOLUTION_START + FADE_SECONDS,
)

# The derivation, below the headline, built step by step: time first, its
# heading, B's tau in the double shear, its solution, and its square, the
# speed cancelling only once; then space, alike, its square written short,
# the cancelling being the same, and the column too short for it again.
DERIVATION = [
    (metric.TIME_HEADING_START, r"\textbf{\color{time}Time distance $\mathrm{d}\tau$}"),
    (metric.TIME_EQUATION_START, r"$\begin{bmatrix} {\color{time} \mathrm{d}\tau} \\ 0 \end{bmatrix} = " + DOUBLE_SHEAR + A_COORDINATES + "$"),
    (
        metric.TIME_SOLUTION_START,
        r"$\Rightarrow\ t_A = \frac{{\color{time} \mathrm{d}\tau}}{1 - v_B^2},\ x_A = \frac{v_B\,{\color{time} \mathrm{d}\tau}}{1 - v_B^2}$",
    ),
    (
        TIME_SQUARE_START,
        r"$\Rightarrow\ t_A^2 - x_A^2 = \frac{(1 - v_B^2)\,{\color{time} \mathrm{d}\tau}^2}{(1 - v_B^2)^2} = {\color{time} \mathrm{d}\tau}\; t_A$",
    ),
    (metric.SPACE_HEADING_START, r"\textbf{\color{space}Space distance $\mathrm{d}\sigma$}", True),
    (metric.SPACE_EQUATION_START, r"$\begin{bmatrix} 0 \\ {\color{space} \mathrm{d}\sigma} \end{bmatrix} = " + DOUBLE_SHEAR + A_COORDINATES + "$"),
    (
        metric.SPACE_SOLUTION_START,
        r"$\Rightarrow\ t_A = \frac{v_B\,{\color{space} \mathrm{d}\sigma}}{1 - v_B^2},\ x_A = \frac{{\color{space} \mathrm{d}\sigma}}{1 - v_B^2}$",
    ),
    (SPACE_SQUARE_START, r"$\Rightarrow\ x_A^2 - t_A^2 = {\color{space} \mathrm{d}\sigma}\; x_A$"),
]
# Its short version, in its place once both families of curves are drawn:
# the curves' equations.
SUMMARY = [
    (metric.SUMMARY_START, r"$t^2 - x^2 = {\color{time} \mathrm{d}\tau}\; t$"),
    (metric.SUMMARY_START, r"$x^2 - t^2 = {\color{space} \mathrm{d}\sigma}\; x$"),
]
# The derivation fades as its short version fades in.
DERIVATION_OPACITY = Keyframes(1.0).hold(metric.SUMMARY_START).to(0.0, FADE_SECONDS, ease=smoothstep)

# The closing's key points, each on its cue as the narration draws the
# lesson; without narration, one after another before the animation ends.
ALMOST_START = beat("almost", metric.NOT_REVERSIBLE_START + 1.5, earliest=metric.NOT_REVERSIBLE_START)
ONE_FACTOR_START = beat("one_factor", ALMOST_START + 1.5, earliest=ALMOST_START)
LORENTZ_START = beat("lorentz", ONE_FACTOR_START + 1.5, earliest=ONE_FACTOR_START)

# The key points, below the short version, each appearing on its beat of
# the animation's timeline.
POINTS = [
    (metric.SUMMARY_START + FADE_SECONDS, "The double shear's metric: these curves"),
    (metric.B_START, "At rest, B's ticks sit on the curves"),
    (metric.SHEAR_START, "Sheared, they fall short of the curves"),
    (metric.NOT_REVERSIBLE_START, "The double shear is not reversible"),
    (ALMOST_START, "Double shear: almost correct"),
    (ONE_FACTOR_START, "Only one scaling factor off"),
    (LORENTZ_START, "Known as the Lorentz factor"),
]
POINTS_GAP = 50


# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   On the last slide, the double shear failed to keep the scale.
#   Let's read its metric off its formula,
#   as we did for the Galilean transformation.
#   .
#   [First, time distance].
#   .
#   [In its own grid], the vector tau of B is d tau, zero.
#   Let's put it into the double shear.
#   .
#   [Solve for] the coordinates of A:
#   this is what we get.
#   .
#   [Now square them], and subtract:
#   one minus v B squared cancels only once.
#   What is left is d tau times t A.
#   .
#   [As the speed] of B changes, these events trace a curve,
#   one curve for each time distance.
#   The straight horizontal lines of Galilean spacetime
#   are bent into these curves.
#   .
#   [Now, space distance].
#   .
#   As before, [in its own] grid, the vector sigma of B is zero, d sigma.
#   .
#   [Solve again]: the same result,
#   with t A and x A swapped.
#   .
#   [Square again]: this time, what is left is d sigma times x A.
#   .
#   [And again], the events trace a curve,
#   one for each space distance.
#   Space distance, squeezed into a single line in Galilean spacetime,
#   now spreads out.
#   .
#   [In short]: these curves are the double shear's metric.
#   We can drop the A's: t A becomes t, and x A becomes x.
#   .
#   [Now let's check] it with B at rest.
#   The ticks of B, one unit apart, sit right on the curves.
#   .
#   [Let's gradually] shear B and see what happens to the ticks.
#   .
#   [The ticks now] fall short of the curves.
#   But according to the metric,
#   they should slide along them,
#   at the same distance from the origin.
#   .
#   [So the double] shear that draws B
#   and the formula that measures it disagree.
#   Going to the point of view of B and back
#   does not bring us back to where we started.
#   The double shear is not reversible.
#   .
#   [Fortunately], we can derive a scaling factor that makes it reversible.
#   [So this first] attempt is only missing one scaling factor.
#   Time is no longer absolute.
#   [Viewers who know] special relativity may already recognize it:
#   the Lorentz factor. We will derive it on the next slide.
#   .
#
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid the observers' names, such as "B",
# often heard as "p", the vectors' names, "tau" and "sigma", numbers, which
# the transcription may write as digits, and "shear", which it may hear as
# "sheer".
CUES = {
    "time_heading": "first time distance",
    "time_equation": "in its own grid",
    "time_solution": "solve for",
    "time_square": "now square them",
    "time_curves": "as the speed",
    "space_heading": "now space distance",
    "space_equation": "in its own",
    "space_solution": "solve again",
    "space_square": "square again",
    "space_curves": "and again",
    "summary": "in short",
    "b": "now let's check",
    "shear": "let's gradually",
    "short": "the ticks now",
    "not_reversible": "so the double",
    "almost": "fortunately",
    "one_factor": "so this first",
    "lorentz": "viewers who know",
}


def main() -> None:
    layout = StandardLayout(HEADLINE)
    derivation = layout.stack(DERIVATION)
    summary = layout.stack(SUMMARY)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="The Double Shear's Metric",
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
                slide_labels=band_labels + layout.key_points(POINTS, seconds, top=summary.bottom + POINTS_GAP),
                slide_pictures=(
                    layout.headline_pictures(seconds)
                    + derivation.pictures(seconds, DERIVATION_OPACITY.at(seconds))
                    + summary.pictures(seconds)
                ),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
