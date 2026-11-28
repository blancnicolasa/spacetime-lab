"""Slide 3.06: the Minkowski metric, read off the Lorentz transformation, and kept by it.

Slides 3.04 and 3.05 found the transformation of special relativity: the
double shear, rescaled by the Lorentz factor, the Lorentz transformation.
This slide reads its metric off it, as slides 2.05 and 3.03 did for the
Galilean transformation and the double shear, time first: B's vector tau,
[d_tau; 0], gives the events at time distance d_tau from the origin,
t_A = d_tau / sqrt(1 - v_B^2) and x_A = v_B d_tau / sqrt(1 - v_B^2); squared
and subtracted, the speed cancels, t_A^2 - x_A^2 = d_tau^2, the blue
hyperbola; and space alike, x_A^2 - t_A^2 = d_sigma^2, the red one; between
them, the light cone, at zero distance. Then an observer swings, and its
ticks slide along the hyperbolas, never off them, unlike the double
shear's: the Lorentz transformation keeps the metric, one formula for time
and space, ds^2 = dx^2 - dt^2.

Chapter 3, slide 6 of the video. The slide frames ``minkowski_metric_1``,
played as it is, in the series' standard layout (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title, "The
Minkowski metric", and the chapters, Minkowski spacetime current; the
diagram on the left; and on the right, the Lorentz transformation, time
first, with c = 1, as the headline, giving way to the Minkowski metric,
ds^2 = dx^2 - dt^2, to close; below it the derivation, built step by step,
as on slide 3.03, with one step more, the speed cancelling:

- Time distance, in blue: [d_tau; 0] in the transformation; its solution;
  then, squared, t_A^2 - x_A^2 = d_tau^2 -- the blue hyperbolas appearing
  after it;
- Space distance, in red: [0; d_sigma] in it; its solution; then
  x_A^2 - t_A^2 = d_sigma^2 -- the red ones after it.

Once both families are drawn, the derivation fades and its short version
takes its place, the two hyperbolas' equations, with below it the key
points of the narration, bulleted, each appearing on its beat:

1. the light cone: zero distance, between space and time -- as it pulses,
   shown since the start, as the narration refers to it before naming it;
2. the ticks stay on the hyperbolas: the metric is kept -- as the
   observer swings;
3. ds^2 is a variable: it can be negative -- after the metric appears;
4. ds^2 > 0: proper space distance, ds^2 = d_sigma^2;
5. ds^2 < 0: proper time distance, ds^2 = -d_tau^2.
"""

from __future__ import annotations

from pathlib import Path

import minkowski_metric_1 as metric

from spacetime_lab import FADE_SECONDS, AnimationRenderer, Keyframes, pulse, smoothstep
from discover_spacetime import references
from spacetime_lab.geometry import LIGHT_CONE_THICKNESS
from spacetime_lab.narration import beat
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band, reference_footer

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = metric.FRAME_RATE
FRAME_COUNT = metric.FRAME_COUNT

CHAPTER = 3
TITLE = "The Minkowski metric"

LORENTZ = r"\frac{1}{\sqrt{1 - v_B^2}} \begin{bmatrix} 1 & -v_B \\ -v_B & 1 \end{bmatrix}"
A_COORDINATES = r"\begin{bmatrix} t_A \\ x_A \end{bmatrix}"
TAU = r"{\color{time} \mathrm{d}\tau}"
SIGMA = r"{\color{space} \mathrm{d}\sigma}"

# The derivation's steps, each on its cue, the hyperbolas of each family
# appearing after its last step (see ``minkowski_metric_1``); without
# narration, one after another from the start.
TIME_HEADING_START = beat("time_heading", 1.0, earliest=0.5 + FADE_SECONDS)
TIME_EQUATION_START = beat("time_equation", TIME_HEADING_START + 1.0, earliest=TIME_HEADING_START + FADE_SECONDS)
TIME_SOLUTION_START = beat("time_solution", TIME_EQUATION_START + 1.0, earliest=TIME_EQUATION_START + FADE_SECONDS)
TIME_SQUARE_START = beat("time_square", TIME_SOLUTION_START + 1.0, earliest=TIME_SOLUTION_START + FADE_SECONDS)
SPACE_HEADING_START = beat("space_heading", TIME_SQUARE_START + 1.0, earliest=metric.TIME_CURVES_START)
SPACE_EQUATION_START = beat("space_equation", SPACE_HEADING_START + 1.0, earliest=SPACE_HEADING_START + FADE_SECONDS)
SPACE_SOLUTION_START = beat("space_solution", SPACE_EQUATION_START + 1.0, earliest=SPACE_EQUATION_START + FADE_SECONDS)
SPACE_SQUARE_START = beat("space_square", SPACE_SOLUTION_START + 1.0, earliest=SPACE_SOLUTION_START + FADE_SECONDS)
SUMMARY_START = beat("summary", SPACE_SQUARE_START + 1.0, earliest=metric.SPACE_CURVES_START)

# The closing: the metric's formula, then its key points, each on its cue;
# without narration, a moment after the swing ends, and each a moment after
# the one before.
FORMULA_START = beat("formula", metric.SWING_END + 1.0, earliest=metric.SWING_START)
VARIABLE_START = beat("variable", FORMULA_START + 1.5, earliest=FORMULA_START)
POSITIVE_START = beat("positive", VARIABLE_START + 1.5, earliest=VARIABLE_START)
NEGATIVE_START = beat("negative", POSITIVE_START + 1.5, earliest=POSITIVE_START)

# The headline: the Lorentz transformation, time first, as slides 3.04 and
# 3.05 found it; then, on the closing, the metric read off it, as slide 3.07
# opens with.
HEADLINE = [
    (0.5, r"\textbf{Lorentz transformation$^{1,2}$}\\[15.6pt] $\begin{bmatrix} t_B \\ x_B \end{bmatrix} = " + LORENTZ + A_COORDINATES + "$"),
    (FORMULA_START, r"\textbf{Minkowski metric$^{3}$}\\[15.6pt] $\mathrm{d}s^2 = \mathrm{d}x^2 - \mathrm{d}t^2$"),
]

# The derivation, below the headline, built step by step: time first, its
# heading, B's tau in the transformation, its solution, and its square, the
# speed cancelling; then space, alike, its square written short, the
# cancelling being the same, and the column too short for it again.
DERIVATION = [
    (TIME_HEADING_START, r"\textbf{\color{time}Time distance $\mathrm{d}\tau$}"),
    (TIME_EQUATION_START, r"$\begin{bmatrix} " + TAU + r" \\ 0 \end{bmatrix} = " + LORENTZ + A_COORDINATES + "$"),
    (TIME_SOLUTION_START, r"$\Rightarrow\ t_A = \frac{" + TAU + r"}{\sqrt{1 - v_B^2}},\ x_A = \frac{v_B\," + TAU + r"}{\sqrt{1 - v_B^2}}$"),
    (TIME_SQUARE_START, r"$\Rightarrow\ t_A^2 - x_A^2 = \frac{(1 - v_B^2)\," + TAU + r"^2}{1 - v_B^2} = " + TAU + "^2$"),
    (SPACE_HEADING_START, r"\textbf{\color{space}Space distance $\mathrm{d}\sigma$}", True),
    (SPACE_EQUATION_START, r"$\begin{bmatrix} 0 \\ " + SIGMA + r" \end{bmatrix} = " + LORENTZ + A_COORDINATES + "$"),
    (SPACE_SOLUTION_START, r"$\Rightarrow\ t_A = \frac{v_B\," + SIGMA + r"}{\sqrt{1 - v_B^2}},\ x_A = \frac{" + SIGMA + r"}{\sqrt{1 - v_B^2}}$"),
    (SPACE_SQUARE_START, r"$\Rightarrow\ x_A^2 - t_A^2 = " + SIGMA + "^2$"),
]
# Its short version, in its place once both families are drawn: the
# hyperbolas' equations.
SUMMARY = [
    (SUMMARY_START, r"$t^2 - x^2 = " + TAU + "^2$"),
    (SUMMARY_START, r"$x^2 - t^2 = " + SIGMA + "^2$"),
]
# The derivation fades as its short version fades in.
DERIVATION_OPACITY = Keyframes(1.0).hold(SUMMARY_START).to(0.0, FADE_SECONDS, ease=smoothstep)

# The key points, below the short version, each appearing on its beat of
# the animation's timeline, but not before the short version is in place:
# without narration, the animation shows the cone and swings at once.
POINTS_START = SUMMARY_START + FADE_SECONDS
POINTS = [
    (max(metric.CONE_START, POINTS_START), "The light cone: zero distance, between space and time"),
    (max(metric.SWING_START, POINTS_START), "The ticks stay on the hyperbolas: the metric is kept"),
    (VARIABLE_START, r"$\mathrm{d}s^2$ is a variable: it can be negative"),
    (POSITIVE_START, r"$\mathrm{d}s^2 > 0$: proper space distance, $\mathrm{d}s^2 = {\color{space} \mathrm{d}\sigma}^2$"),
    (NEGATIVE_START, r"$\mathrm{d}s^2 < 0$: proper time distance, $\mathrm{d}s^2 = -{\color{time} \mathrm{d}\tau}^2$"),
]

# The works the narration names, at the slide's bottom, each group with the
# key point that refers to it.
# Poincaré named the Lorentz transformation; Minkowski, its metric.
REFERENCES = [
    (0.5, [references.LORENTZ_1904, references.POINCARE_1905]),
    (FORMULA_START, [references.MINKOWSKI_1909]),
]
POINTS_GAP = 50

# The light cone, shown from the start with the axes rather than with the
# metric, as the narration refers to it before it is named; on its cue, it
# pulses, thickening.
CONE_OPACITY = metric.AXES_OPACITY
CONE_PULSE = pulse(metric.CONE_START)
CONE_PULSE_GROWTH = 1.5

# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   We have found the transformation of special relativity:
#   the double shear, rescaled by the Lorentz factor.
#   It is called the Lorentz transformation.
#   .
#   Let's read its metric off it,
#   as we did for the Galilean transformation and for the double shear.
#   .
#   [First, time distance].
#   .
#   [In its own grid], the vector tau of B is d tau, zero.
#   Let's put it into the Lorentz transformation.
#   .
#   [Solve for] the coordinates of A:
#   this is what we get.
#   .
#   [Now square them], and subtract:
#   one minus v B squared appears above and below,
#   and cancels. The speed is gone:
#   t A squared minus x A squared equals d tau squared.
#   .
#   [Whatever the speed] of B, these events lie on one curve,
#   a blue hyperbola, one for each time distance.
#   .
#   The straight blue horizontal lines from the Galilean spacetime are bent
#   into the hyperbolas.
#   .
#   [Now, space distance].
#   .
#   [Again in its own] grid, the vector sigma of B is zero, d sigma.
#   .
#   [Solve again]: the same result,
#   with t A and x A swapped.
#   .
#   [Square again]: the speed cancels once more,
#   and x A squared minus t A squared equals d sigma squared:
#   [the red hyperbolas].
#   .
#   The space region of Galilean spacetime,
#   squeezed into a single line at t equals zero,
#   now spreads everywhere outside the light cone.
#   .
#   [At this point], we can drop the A's from the metric:
#   t A becomes t, and x A becomes x.
#   .
#   [The light cone] separates space from time.
#   It holds the events at zero distance from the origin:
#   the ones light connects.
#   .
#   [Now let's swing] an observer, as we did with the double shear.
#   See the ticks: they slide along the hyperbolas,
#   and never leave them.
#   .
#   [Traditionally, the literature] merges these two formulas,
#   which differ only by a sign, into one:
#   d s squared equals d x squared minus d t squared.
#   [Despite its look], d s squared is not an expression: it is a variable,
#   which can be negative.
#   Its sign tells which distance it holds.
#   [Positive]: a proper space distance, d sigma squared.
#   [Negative]: a proper time distance, minus d tau squared.
#   Zero: the light cone.
#   .
#
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid the observers' names, such as "B",
# often heard as "p", the vectors' names, "tau" and "sigma", and "shear",
# which the transcription may hear as "sheer".
CUES = {
    "time_heading": "first time distance",
    "time_equation": "in its own grid",
    "time_solution": "solve for",
    "time_square": "now square them",
    "time_curves": "whatever the speed",
    "space_heading": "now space distance",
    "space_equation": "again in its own",
    "space_solution": "solve again",
    "space_square": "square again",
    "space_curves": "the red hyperbolas",
    "summary": "at this point",
    "cone": "the light cone",
    "swing": "now let's swing",
    "formula": "traditionally the literature",
    "variable": "despite its look",
    "positive": "positive a proper",
    "negative": "negative a proper",
}


def main() -> None:
    layout = StandardLayout(HEADLINE)
    derivation = layout.stack(DERIVATION)
    summary = layout.stack(SUMMARY)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="The Minkowski Metric",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(x_range=metric.X_RANGE, t_range=metric.T_RANGE, pos=layout.diagram_pos, size=(layout.diagram_size,) * 2)
        scene = metric.build_scene()
        light_cone = scene[2]
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            root = metric.update_scene(scene, seconds)
            light_cone.opacity = CONE_OPACITY.at(seconds)
            light_cone.light_cone_thickness = LIGHT_CONE_THICKNESS * (1.0 + CONE_PULSE_GROWTH * CONE_PULSE.at(seconds))
            animation.render(
                root,
                slide_labels=band_labels + layout.key_points(POINTS, seconds, top=summary.bottom + POINTS_GAP) + reference_footer(REFERENCES, seconds),
                slide_pictures=(
                    layout.headline_pictures(seconds)
                    + derivation.pictures(seconds, DERIVATION_OPACITY.at(seconds))
                    + summary.pictures(seconds)
                ),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
