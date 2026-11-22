"""Slide 2.05: the Galilean metric, read off the transformation and carried to any event.

Slide 2.04 found an observer's proper time and proper distance. This slide
generalizes them. The Galilean transformation, time first, tells which
events are one unit from the origin for an observer B at any speed: in
time, t_A = d_tau and x_A = v_B d_tau, so all events on a line t = d_tau are
d_tau from the origin; in space, t_A = 0 and x_A = d_sigma, so only events
at one time have a space distance. That is the metric, d_tau = |Delta t|
and d_sigma = |Delta x| if Delta t = 0. Spacetime is flat, so the metric can
be centered on any event and measures every distance from it.

Chapter 2, slide 5 of the video. The slide frames ``galilean_metric_1``,
played as it is, in the series' standard layout (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title,
"The Galilean metric", and the chapters, Galilean spacetime current; the
diagram on the left; and on the right, the transformation, as a matrix,
time first, as the headline, and below it the derivation, built step by
step and kept on screen, as the prototype's slide had it:

- Time distance, in blue: B's tau, [d_tau; 0], in the transformation; then
  its solution, t_A = d_tau, x_A = v_B d_tau; and the formula it gives, in
  bold, d_tau = |t_A| if t_A != 0, which the diagram then draws, line by
  line;
- Space distance, in red: B's sigma, [0; d_sigma], in it; then its
  solution, t_A = 0, x_A = d_sigma; and the formula, d_sigma = |x_A| if
  t_A = 0, which the diagram then draws, event by event.

Once both formulas are drawn, the derivation fades and its short version takes
its place, d_tau = |Delta t| if Delta t != 0 and d_sigma = |Delta x| if
Delta t = 0; only then does the diagram draw the whole metric. Below the
short version come the key points of the narration as the metric measures
the path, bulleted, each appearing as the narration reaches it:

1. the Galilean metric: one measuring device for all observers -- as the whole metric appears;
2. the metric can be centered on any event -- as the path appears;
3. let's measure the path P, Q, R, S, back to P -- as the metric starts
   along the path;
4. the shear slides events along equidistant lines -- as the metric
   returns, centered on the origin.

To close, the headline states what the metric means: it measures time to
any past or future event and space only to simultaneous ones.

All the text, its math included, is typeset in the labels' font, by LaTeX
(see ``spacetime_lab.latex_text``). Time is blue, space red.
"""

from __future__ import annotations

from pathlib import Path

import galilean_metric_1 as metric

from spacetime_lab import FADE_SECONDS, AnimationRenderer, Keyframes, smoothstep
from spacetime_lab.narration import beat
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = metric.FRAME_RATE
FRAME_COUNT = metric.FRAME_COUNT

CHAPTER = 2
TITLE = "The Galilean metric"

# The Galilean matrix, time first, acting on A's coordinates.
MATRIX = r"\begin{bmatrix} 1 & 0 \\ -v_B & 1 \end{bmatrix} \begin{bmatrix} t_A \\ x_A \end{bmatrix}"

# The headline: the transformation, pinned through the derivation and the
# measuring; and, to close, what the metric means.
HEADLINE = [
    (metric.DIAGRAM_START, r"\textbf{Galilean transformation}\\[15.6pt] $\begin{bmatrix} t_B \\ x_B \end{bmatrix} = " + MATRIX + "$"),
    (metric.ENDING_START, r"\textbf{The metric measures time to any past or future event and space only to simultaneous ones}"),
]

# The two remarks on the time solution, each on its cue: t_A = 0 holds only
# at the origin, and a distance is positive; the rule they lead to follows.
# Without narration, between the solution and the rule.
CORNER_START = beat("corner", metric.TIME_SOLUTION_START + FADE_SECONDS + 1.5, earliest=metric.TIME_SOLUTION_START + FADE_SECONDS)
POSITIVE_START = beat("positive", CORNER_START + 1.5, earliest=CORNER_START)

# The derivation, below the headline, built step by step: time first, its
# heading, B's tau in the transformation, its solution, the remarks on it;
# then space, alike.
DERIVATION = [
    (metric.TIME_HEADING_START, r"\textbf{\color{time}Time distance $\mathrm{d}\tau$}"),
    (metric.TIME_EQUATION_START, r"$\begin{bmatrix} {\color{time} \mathrm{d}\tau} \\ 0 \end{bmatrix} = " + MATRIX + "$"),
    (metric.TIME_SOLUTION_START, r"$\Rightarrow\ t_A = {\color{time} \mathrm{d}\tau},\ x_A = v_B\,{\color{time} \mathrm{d}\tau}$"),
    (CORNER_START, r"• If $t_A = 0$, only the origin: we leave it out"),
    (POSITIVE_START, r"• A distance is positive, so we take $|t_A|$"),
    (metric.TIME_RULE_START, r"{\bfseries\boldmath • ${\color{time} \mathrm{d}\tau} = |t_A|$ if $t_A \neq 0$}"),
    (metric.SPACE_HEADING_START, r"\textbf{\color{space}Space distance $\mathrm{d}\sigma$}", True),
    (metric.SPACE_EQUATION_START, r"$\begin{bmatrix} 0 \\ {\color{space} \mathrm{d}\sigma} \end{bmatrix} = " + MATRIX + "$"),
    (metric.SPACE_SOLUTION_START, r"$\Rightarrow\ t_A = 0,\ x_A = {\color{space} \mathrm{d}\sigma}$"),
    (metric.SPACE_RULE_START, r"{\bfseries\boldmath • ${\color{space} \mathrm{d}\sigma} = |x_A|$ if $t_A = 0$}"),
]
# Its short version, in its place once the whole metric is drawn.
SUMMARY = [
    (metric.SUMMARY_START, r"${\color{time} \mathrm{d}\tau} = |\Delta t|$ if $\Delta t \neq 0$"),
    (metric.SUMMARY_START, r"${\color{space} \mathrm{d}\sigma} = |\Delta x|$ if $\Delta t = 0$"),
]
# The derivation fades as its short version fades in.
DERIVATION_OPACITY = Keyframes(1.0).hold(metric.SUMMARY_START).to(0.0, FADE_SECONDS, ease=smoothstep)

# Key points the narration explains over a few sentences, each on its own
# cue; without narration, between the beats around them.
MEASURE_START = beat("measure", metric.FIRST_SEGMENT_START, earliest=metric.POINTS_START)

# The key points, below the short version, each appearing on its beat of
# the animation's timeline.
POINTS = [
    (metric.METRIC_START + FADE_SECONDS, "Galilean metric: one measuring device for all observers"),
    (metric.POINTS_START, "The metric can be centered on any event"),
    (MEASURE_START, "Let's measure the path P, Q, R, S, back to P"),
    (metric.METRIC_AGAIN_START, "The shear slides events along equidistant lines"),
]
POINTS_GAP = 50

# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   The metric is nothing more than a formula that
#   gives the distance
#   between any two events either in time or in space.
#   Figuratively speaking,
#   it is a measuring device for time and space distances,
#   shared by all observers.
#   .
#   And we can derive this formula directly from the
#   Galilean transformation.
#   .
#   [First, time distance].
#   .
#   [In its own grid], the vector tau of B is d tau, zero.
#   Let's put it into the transformation.
#   .
#   [Solve for] the coordinates of A:
#   t A equals d tau,
#   and x A equals v B times d tau.
#   Whatever the speed of B,
#   t A is d tau.
#   .
#   [If] t A is zero, d tau is zero too, and so is x A:
#   the only solution is the origin itself.
#   No time distance reaches the other events at the same time,
#   so we leave this case out; the space distance will cover them.
#   And since a [distance is positive],
#   d tau is the absolute value of t A.
#   .
#   [So the time distance] from the origin
#   is the absolute value of t A,
#   as long as t A is not zero.
#   .
#   [All the events] one hour away fill the lines t equals plus minus one,
#   two [hours, the lines] t equals plus minus two,
#   three [hours, the lines] t equals plus minus three,
#   [and so on].
#   .
#   [Now, space distance].
#   .
#   [Again in its own] grid, the vector sigma of B is zero, d sigma.
#   .
#   [Solve again]:
#   t A is zero,
#   and x A is d sigma.
#   .
#   [So the space distance] from the origin
#   is the absolute value of x A,
#   but only when t A is zero.
#   .
#   [This gives] only two events for d sigma one:
#   one and minus one kilometer, on the line t equals zero.
#   For d sigma two, two [events as well]: two and minus two kilometers.
#   [For d sigma] three, three and minus three kilometers,
#   [and so on].
#   .
#   [At this point], we can drop the A's from the metric:
#   t A becomes t, and x A becomes x.
#   In short:
#   d tau is the absolute value of delta t, when delta t is not zero,
#   and d sigma is the absolute value of delta x, when delta t is zero.
#   .
#   [The picture shows] the Galilean metric:
#   a measuring device for every observer,
#   the same everywhere in spacetime.
#   .
#   [So it can be centered] on any event:
#   the crosshair marks its center.
#   [Let's measure] this path: P, Q, R, S, and back to P.
#   .
#   [The first segment], from P to Q:
#   Q is two kilometers away, but three hours later.
#   The metric measures time: three hours.
#   .
#   [The second segment] stays at one time:
#   it measures space, three kilometers.
#   .
#   [The third segment] goes one hour back in time:
#   one hour.
#   .
#   And [the last segment], back to P:
#   two hours.
#   .
#   [So time is measured] from the center of the metric
#   to any event in the past or in the future,
#   and space only to events at the same time.
#   .
#   [The time formula] shows that events equidistant from the origin
#   lie on a line parallel to the x axis.
#   And the shear slides every event along such a line.
#   This sheds a new light on the shear transformation:
#   let's see it on the next slide.
#   .
#
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid the observers' and events' names, such
# as "B", often heard as "p", the vectors' names, "tau" and "sigma", and
# numbers, which the transcription may write as digits; but "d sigma",
# heard reliably, marks the third pair of events. Each line, or pair of
# events, appears on its own cue, as the narration reaches its example.
CUES = {
    "time_heading": "first time distance",
    "time_equation": "in its own grid",
    "time_solution": "solve for",
    "corner": "if",
    "positive": "distance is positive",
    "time_rule": "so the time distance",
    "time_lines": "all the events",
    "time_line_2": "hours the lines",
    "time_line_3": "hours the lines",
    "time_line_4": "and so on",
    "space_heading": "now space distance",
    "space_equation": "again in its own",
    "space_solution": "solve again",
    "space_rule": "so the space distance",
    "space_dots": "this gives",
    "space_dot_2": "events as well",
    "space_dot_3": "for d sigma",
    "space_dot_4": "and so on",
    "summary": "at this point",
    "metric": "the picture shows",
    "points": "so it can be centered",
    "measure": "let's measure",
    "first_segment": "the first segment",
    "second_segment": "the second segment",
    "third_segment": "the third segment",
    "last_segment": "the last segment",
    "ending": "so time is measured",
    "slides": "the time formula",
}


def main() -> None:
    layout = StandardLayout(HEADLINE)
    derivation = layout.stack(DERIVATION)
    summary = layout.stack(SUMMARY)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="The Galilean Metric",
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
