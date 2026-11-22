"""Slide 3.10: simultaneity at work: time dilation for A, length contraction for B, one proper time for both, as muons confirm.

Slide 3.09 showed each observer reading the other's clock as slow, each
with its own simultaneity. This slide gives that a physical setting: a muon,
created high in the atmosphere, falling to the ground. In the ground's
frame, the atmosphere is 3 ly high, the ground's clock runs 5 years until
the muon arrives, and the muon's own clock, measured by the metric, only 4:
4^2 = 5^2 - 3^2, time dilation. The muon's line of simultaneity through its
creation meets the ground at D: measured by the metric, the atmosphere is
only 2.4 ly thick for the muon, length contraction. Switched to the muon's
frame, the ground comes up from 2.4 ly away and arrives after the same
4 years; from D, the ground's clock runs only 3.2: for the muon, the
ground's clock is the slow one. Two stories, one invariant: the muon's
proper time, measured by the metric along its worldline.

Chapter 3, slide 10 of the video. The slide frames ``minkowski_muon``,
played as it is, in the series' standard layout (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title,
"Simultaneity at work", and the chapters, Minkowski spacetime current; the
diagram on the left; and on the right the metric, as 3.06 wrote it, as the
headline, and below
it the key points of the narration, bulleted, each appearing on its beat:

1. B moves toward A at 0.6c -- as B appears;
2. for A: 3 ly apart, 5 years -- as the clock of A is shown;
3. B ages 4 years: time dilation -- as its clock is measured;
4. the simultaneity of B meets A at D -- as it appears;
5. for B, A is 2.4 ly away: length contraction;
6. for B, the clock of A runs slow -- after the switch;
7. both agree: B ages 4 years -- as its clock pulses;
8. muons: 15 km; ground 50 us, muon 5 us -- as the sketch takes the real
   values of a muon falling through the atmosphere, not to scale;
9. 10% live 5 us or more: they reach the ground -- while over the
   ground's 50 us, hardly any would survive.

The story is told abstractly, with observers A and B, then tied to the
experiment it models: muons created by cosmic rays, which reach the ground
only because of time dilation, as the ground sees it, or length
contraction, as the muon does.
"""

from __future__ import annotations

from pathlib import Path

import minkowski_muon as muon

from spacetime_lab import FADE_SECONDS, AnimationRenderer
from discover_spacetime import references
from spacetime_lab.narration import beat
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band, reference_footer

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = muon.FRAME_RATE
FRAME_COUNT = muon.FRAME_COUNT

CHAPTER = 3
TITLE = "Simultaneity at work"

# The headline: the metric, as 3.06 wrote it, the rule behind every
# distance on the diagram. Its numbers stay on the diagram, beside the
# segments they measure.
METRIC = r"\textbf{Minkowski metric}\\[15.6pt] $\mathrm{d}s^2 = \mathrm{d}x^2 - \mathrm{d}t^2$"
HEADLINE = [
    (0.5, METRIC),
]

# How many muons survive the fall, on its cue, once the sketch takes their
# real values; without narration, a moment after.
SURVIVE_START = beat("survive", muon.REAL_START + FADE_SECONDS + 3.0, earliest=muon.REAL_START + FADE_SECONDS)

# The experiments behind the story, at the slide's bottom, with the key
# point on the muons, which refers to them.
REFERENCES = [(muon.REAL_START, [references.ROSSI_HALL_1941, references.FRISCH_SMITH_1963])]

# The key points, each appearing on its beat of the animation's timeline.
POINTS = [
    (muon.MUON_START, r"B moves toward A at $0.6\,c$"),
    (muon.GROUND_TIME_START, r"For A: ${\color{space} 3}$ ly apart, ${\color{time} 5}$ years"),
    (muon.MUON_TIME_START, r"B ages ${\color{time} 4}$ years: time dilation"),
    (muon.SIMULTANEITY_START, "The simultaneity of B meets A at D"),
    (muon.CONTRACTED_START, r"For B, A is ${\color{space} 2.4}$ ly away: length contraction"),
    (muon.GROUND_CLOCK_START, "For B, the clock of A runs slow"),
    (muon.INVARIANT_START, r"Both agree: B ages ${\color{time} 4}$ years"),
    (muon.REAL_START, r"Muons$^{1,2}$: ${\color{space} 15}$ km; ground ${\color{time} 50}$ $\mu$s, muon ${\color{time} 5}$ $\mu$s"),
    (SURVIVE_START, r"10\% live ${\color{time} 5}$ $\mu$s or more: they reach the ground"),
]

# The narration's script, a first draft; each "." marks a pause, and
# [brackets] mark the cues:
#
#   .
#   Let's now study the concrete effects of the Lorentz transformation
#   on time and space.
#   .
#   [Let's assume an observer], A, in gold, at rest.
#   .
#   [And a second one], B, in purple, moving fast toward A,
#   at six tenths of the speed of light.
#   They cross at C.
#   .
#   [In the frame of] A, B starts three light-years away:
#   a space distance, along the line of simultaneity of A.
#   .
#   [The clock of] A runs five years, from A to C.
#   .
#   [And the clock of] B? The metric measures it.
#   Here is the result: four years.
#   For A, the clock of B runs slow.
#   This is time dilation.
#   .
#   Now, B [has its own lines] of simultaneity.
#   The one through B meets the worldline of A at D, not at A.
#   .
#   [Measured with] the metric, B to D is only two point four light-years:
#   for B, A is closer.
#   This is length contraction.
#   .
#   [Let's switch] to the point of view of B.
#   B stands still, and A comes to meet it,
#   from two point four light-years away.
#   .
#   [Meanwhile], from D to C, the clock of A runs only three point two years:
#   for B, it is the clock of A that runs slow.
#   .
#   [So who is right]? Both are: each frame tells its own story,
#   time dilation for A, length contraction for B.
#   But both agree on one thing:
#   B ages four years, measured by the metric along its worldline.
#   .
#   This picture models a real experiment: the decay of muons.
#   Muons are unstable particles,
#   created some fifteen kilometers up, when cosmic rays hit the atmosphere.
#   .
#   [Take the ground as] A, and a muon as B, falling at nearly the speed of light.
#   It is the same sketch, with real values.
#   For the ground, the fall lasts about fifty microseconds.
#   For the muon, the fall lasts only five microseconds.
#   Only ten percent [of the muons live] five microseconds or more,
#   and this percentage drops exponentially with time.
#   But ten percent is enough: we detect plenty of muons on the ground.
#   For the muon, the atmosphere is only one and a half kilometers thick.
#   This experiment confirms the predictions of special relativity.
#   .
#   Next, a second classic example: the twin paradox.
#   The effect is real, and well understood today.
#   .
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid the events' letters and numbers, which
# the transcription may mishear or write as digits.
CUES = {
    "ground": "let's assume an observer",
    "muon": "and a second one",
    "height": "in the frame of",
    "ground_time": "the clock of",
    "muon_time": "and the clock of",
    "simultaneity": "has its own lines",
    "contracted": "measured with",
    "muon_view": "let's switch",
    "ground_clock": "meanwhile",
    "invariant": "so who is right",
    "real_values": "take the ground as",
    "survive": "of the muons",
}


def main() -> None:
    layout = StandardLayout(HEADLINE)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="Simultaneity at Work",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(x_range=muon.X_RANGE, t_range=muon.T_RANGE, pos=layout.diagram_pos, size=(layout.diagram_size,) * 2)
        scene = muon.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(
                muon.update_scene(scene, seconds),
                slide_labels=band_labels + layout.key_points(POINTS, seconds) + reference_footer(REFERENCES, seconds),
                slide_pictures=layout.headline_pictures(seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
