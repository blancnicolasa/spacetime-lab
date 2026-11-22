"""Slide 4.03: measuring from P or from Q differs in Schwarzschild spacetime; the reverse metric.

Slide 4.02 showed the Schwarzschild metric, which changes from one event to
the next. This slide shows what that does to a measurement. In Minkowski
spacetime, measuring from P to Q or from Q to P gives the same result;
here, each event has its own metric, on its own tangent space. Two events
at one time, P far from the horizon and Q closer: measured from P, with the
metric at P, the distance is 2.31; from Q, with the metric at Q, 2.83. With
smaller steps, each measured where it starts, the two come closer, and in
the limit both reach the true distance, 2.49: the difference comes from
the approximation, not from nature. Then the reverse question, from which
events Q, the head of PQ, lies one, two or three units away, each measured with its own
metric: the reverse metric of Q, the series' own device, built by fixing
the head Q and plugging the step from the tail P into the metric at P, the
headline then showing that equation; P, keeping Q on its own hyperbola,
traces the tails 2.31 from Q. P lies on the reverse metric of Q at 2.31.
The metric measures from its event, the reverse metric toward it; the
reverse metric is not a hyperbola, and the next slides use it.

Chapter 4, slide 3 of the video, in the series' standard layout (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title,
"The reverse metric", and the chapters, Schwarzschild spacetime current; on
the left, ``schwarzschild_reverse_metric_1``, played on the narration's
beats; on the right, the headline, and below it the key points of the
narration, each appearing on its cue. A first draft, to refine.
"""

from __future__ import annotations

from pathlib import Path

import schwarzschild_reverse_metric_1 as reverse

from spacetime_lab import FADE_SECONDS, AnimationRenderer, frame_count
from spacetime_lab.narration import beat, ending
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = reverse.FRAME_RATE

CHAPTER = 4
TITLE = "The reverse metric"

# The key points the narration makes between the animation's beats, each
# on its cue; without narration, a moment after the beat before.
MINKOWSKI_START = beat("minkowski", 0.5, earliest=0.0)
HERE_START = beat("here", MINKOWSKI_START + 6.0, earliest=MINKOWSKI_START + FADE_SECONDS)
TWO_START = beat("two", reverse.FROM_Q_START + 5.0, earliest=reverse.FROM_Q_START + FADE_SECONDS)
NATURE_START = beat("nature", reverse.LIMIT_START + 4.0, earliest=reverse.LIMIT_START + FADE_SECONDS)
# The build, step by step: the step from P to Q, then plugged into the
# metric at P, the headline then showing the result.
STEP_START = beat("step", reverse.BUILD_START + 4.0, earliest=reverse.BUILD_START + FADE_SECONDS)
PLUG_START = beat("plug", STEP_START + 6.0, earliest=STEP_START + FADE_SECONDS)
END = ending(reverse.END, earliest=reverse.NOT_HYPERBOLA_START + FADE_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)

# The headline: the method, tangent spaces, and the slide's claim, from the
# start; then the reverse metric of Q, the step from P to Q plugged into
# the metric at P, written as slide 4.02 leaves the metric, in units where
# G = c = 1 and r_s = 1.
HEADLINE = [
    (0.5, r"\textbf{Tangent spaces}\\[15.6pt] It matters where we measure from"),
    (
        PLUG_START,
        r"\textbf{The reverse metric of Q}\\[15.6pt] "
        r"$\Delta s^2 = -\left(1 - \dfrac{1}{r_P}\right) \left(t_Q - t_P\right)^2 + \left(1 - \dfrac{1}{r_P}\right)^{-1} \left(r_Q - r_P\right)^2$",
    ),
]

# The key points, each appearing on its beat.
POINTS = [
    (MINKOWSKI_START, "In Minkowski spacetime, PQ and QP measure the same"),
    (HERE_START, "Here, each event has its metric, on its tangent space"),
    (reverse.EVENTS_START, "Two events: P far from the horizon, Q closer to it"),
    (reverse.FROM_P_START, "Measured from P, with the metric at P: 2.31"),
    (reverse.FROM_Q_START, "Measured from Q, with the metric at Q: 2.83"),
    (TWO_START, "We measured in two tangent spaces, two metrics"),
    (reverse.STEPS_START, "With smaller steps, the two results come closer"),
    (reverse.LIMIT_START, "In the limit, both reach the true distance, 2.49"),
    (NATURE_START, "The difference comes from our approximation"),
    (reverse.DEVICE_START, "The reverse metric: from where Q is 1, 2 or 3 units away"),
    (reverse.BUILD_START, r"The metric: $\Delta s^2 = -\left(1 - 1/r\right) \Delta t^2 + \left(1 - 1/r\right)^{-1} \Delta r^2$"),
    (STEP_START, r"The step from P to Q: $\Delta t = t_Q - t_P$, $\Delta r = r_Q - r_P$"),
    (PLUG_START, r"Plugged into the metric at P: $r = r_P$, $t = t_P$"),
    (reverse.TRACE_START, "Moving along, P stays 2.31 from Q, by its own metric"),
    (reverse.ON_REVERSE_START, "On the reverse metric of Q, P lies at 2.31"),
    (reverse.BOTH_START, "The metric measures from Q, its reverse toward Q"),
    (reverse.NOT_HYPERBOLA_START, "Not a hyperbola: each event uses its own metric"),
]

# The narration's script, a first draft; each "." marks a pause, and
# [brackets] mark the cues:
#
#   .
#   [In Minkowski spacetime], the metric is the same everywhere:
#   measuring from P to Q, or from Q to P, gives the same result.
#   [Here, each event] has its own metric, on its own tangent space.
#   .
#   [Take two events] at the same time:
#   P, far from the horizon, and Q, closer to it.
#   .
#   [Measured from] P, with the metric at P,
#   the distance to Q is two point three one.
#   .
#   [Now from] Q, with the metric at Q: two point eight three.
#   The same two events, two different distances:
#   [we measured in] two tangent spaces, one at P, one at Q,
#   and their metrics differ.
#   .
#   [With smaller steps], each measured in the tangent space where it starts,
#   the two results come closer:
#   with eight steps, [PQ gives] two point four five and
#   [QP] two point five two.
#   [In the limit], both reach the true distance, two point four nine.
#   [The difference comes] from our approximation, not from nature.
#   .
#   [The metric at] Q answers one question:
#   which events lie one, two or three units from Q?
#   [Now the reverse] question: from which events does Q lie
#   one, two or three units away, each measured with its own metric?
#   [This new device] is the reverse metric.
#   Its center has four triangles pointing to Q,
#   to remind us that it measures toward Q.
#   With it, we can fairly compare paths that end at the same event,
#   at small scale.
#   .
#   [To build it], we fix the head Q and the distance,
#   and look for the tails P.
#   [The step from] P to Q has delta t, t Q minus t P,
#   and delta r, r Q minus r P.
#   [We plug them] into the metric at P, the tail, not at Q,
#   and solve for t P and r P.
#   .
#   [Moving along], P stays two point three one from Q, by its own metric,
#   and traces the reverse metric.
#   .
#   [On the reverse] metric of Q, P lies at two point three one:
#   the distance measured from P.
#   [The metric of] Q gives the distance from Q,
#   its reverse, the distance to Q.
#   .
#   [The reverse metric is] not a hyperbola:
#   each of its events measures with its own metric.
#   It is our own construction for this course;
#   soon, we will use it to find which line is straight.
#   .
#
# The narration's cues: for each of the slide's beats, the phrase at whose
# first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid the events' letters, which the
# transcription may hear as words.
CUES = {
    "minkowski": "in minkowski",
    "here": "here each event",
    "events": "take two events",
    "from_p": "measured from",
    "from_q": "now from",
    "two": "we measured in",
    "steps": "with smaller steps",
    "pq": "pq gives",
    "qp": "qp",
    "limit": "in the limit",
    "nature": "the difference comes",
    "question": "the metric at",
    "reverse": "now the reverse",
    "device": "this new device",
    "build": "to build it",
    "step": "the step from",
    "plug": "we plug them",
    "trace": "moving along",
    "on_reverse": "on the reverse",
    "both": "the metric of",
    "not_hyperbola": "the reverse metric is",
}


def main() -> None:
    layout = StandardLayout(HEADLINE)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="The Reverse Metric",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(
            x_range=reverse.X_RANGE, t_range=reverse.T_RANGE, pos=layout.diagram_pos, size=(layout.diagram_size,) * 2,
            orientation=reverse.ORIENTATION,
        )
        scene = reverse.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(
                reverse.update_scene(scene, min(seconds, reverse.END - 1.0 / FRAME_RATE)),
                slide_labels=band_labels + layout.key_points(POINTS, seconds),
                slide_pictures=layout.headline_pictures(seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
