"""Slide 3.12: an accelerated worldline's proper time, measured with straight pieces.

Slide 3.11 settled the twin paradox with a sharp turn. This slide makes the
turn smooth: a traveller leaves, speeds up, turns round and comes back, its
acceleration changing all along. We can only measure straight pieces,
inertial motion, so we cut the worldline into them and add their proper
times: one piece, the observer at rest's own worldline, 10; then two, four,
eight, the sum shrinking, 9.47, 9.04, 8.81, as each new kink makes a
triangle whose two sides hold less proper time than the third; in the
limit, the integral of the worldline itself, 8.69. The traveller ages less
than the observer at rest: the straight worldline still has the most
proper time.

An inset plots the two proper times against each other: across, the
accelerated observer's; up, the clock at rest, read along the accelerated
observer's line of simultaneity. Along each piece the curve climbs below
the diagonal, the clock at rest running slow; at each kink, as the line of
simultaneity swings, it steps: up when the traveller accelerates toward
the observer at rest, down when it accelerates away, the more the farther.
Every curve ends at 10, the reunion, further left as the pieces multiply.
In the limit, the ride along the worldline spreads the steps into a smooth
climb, steep through the turn: the jump at slide 3.11's sharp turn, spread
over a smooth one.

Chapter 3, slide 12 of the video. The slide frames
``minkowski_acceleration``, played as it is, inset included, in the
series' standard layout (see ``discover_spacetime.slides.StandardLayout``): the
navy band with the title, "An accelerated trip", and the chapters,
Minkowski spacetime current; the diagram on the left; and on the right the
headline, the formula of the moment -- the sum of the pieces' proper
times, then, in the limit, its integral -- and below it the key points of
the narration, bulleted, each appearing on its beat:

1. a smooth trip: the traveller accelerates;
2. one straight piece: the observer at rest, 10 -- as it is drawn;
3. the inset: the clock at rest, as the traveller reads it -- as the
   narration introduces it;
4. each kink makes a triangle: the sum shrinks -- as the second chain is
   drawn;
5. between kinks it runs slow; at each kink it jumps -- as the narration
   points at the inset;
6. accelerating away, the clock at rest slips back -- at the step down;
7. in the limit: the traveller's proper time, 8.69 -- with the integral;
8. through the turn, the clock at rest races ahead -- as the traveller's
   line of simultaneity swings;
9. the straight worldline still has the most proper time -- to close.
"""

from __future__ import annotations

from pathlib import Path

import minkowski_acceleration as acceleration

from spacetime_lab import AnimationRenderer, pulse
from spacetime_lab.narration import beat
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = acceleration.FRAME_RATE
FRAME_COUNT = acceleration.FRAME_COUNT

CHAPTER = 3
TITLE = "An accelerated trip"

# The closing's key point, on its cue; without narration, once the
# worldline's own proper time is complete.
LESSON_START = beat("lesson", acceleration.COMPLETE_TIMES[-1] + 2.0, earliest=acceleration.COMPLETE_TIMES[-1])

# The turn's key point, on the animation's own beat, as the ride's line of
# simultaneity starts to swing.
TURN_START = acceleration.TURN_START

# The headline: the formula of the moment. First the sum of the straight
# pieces' proper times, as the narration presents the method; then, in the
# limit, its integral, each piece infinitely short, with the velocity of
# its instant.
HEADLINE = [
    (0.5, r"\textbf{Proper time, piece by piece}\\[15.6pt] $\tau \approx \sum \sqrt{\Delta t^2 - \Delta x^2}$"),
    (acceleration.INTEGRAL_START, r"\textbf{Proper time of a worldline}\\[15.6pt] $\tau = \int \sqrt{1 - v^2}\, \mathrm{d}t$"),
]

# The headline pulses as the narration points at its sum formula; without
# narration, a moment after the recalled triangle.
SUM_START = beat("sum", acceleration.TRIANGLE_START + 3.0, earliest=acceleration.TRIANGLE_START)
SUM_PULSE = pulse(SUM_START)
HEADLINE_PULSE_GROWTH = 0.15

# The key points, each appearing on its beat of the animation's timeline.
POINTS = [
    (acceleration.WORLDLINE_START, "A smooth trip: the traveller accelerates"),
    (acceleration.PASS_STARTS[0], r"One straight piece: the observer at rest, ${\color{time} 10}$"),
    (acceleration.INSET_START, "Inset: the clock at rest, as the traveller reads it"),
    (acceleration.PASS_STARTS[1], "Each kink makes a triangle: the sum shrinks"),
    (acceleration.LOOK_START, "Between kinks it runs slow; at each kink it jumps"),
    (acceleration.STEP_DOWN_START, "Accelerating away, the clock at rest slips back"),
    (acceleration.INTEGRAL_START, r"In the limit: the traveller's proper time, ${\color{time} 8.69}$"),
    (TURN_START, "Through the turn, the clock at rest races ahead"),
    (LESSON_START, "The straight worldline still has the most proper time"),
]

# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   Here is a traveller on a smooth worldline.
#   It leaves the twin at home at A, turns around at B, and comes back at C.
#   Its acceleration changes all along the way.
#   [The previous slide replaced] such a worldline with a triangle:
#   the path A, B, C holds less proper time than the path A C.
#   We refine this: we split each straight piece in two, again and again,
#   and add up their proper times. Here is the [sum formula].
#   .
#   The previous slide also showed why:
#   at the turn, the line of simultaneity swings
#   and points to a later event on the clock at rest.
#   This slide takes a closer look.
#   .
#   [We begin] again with one straight piece, from A to C:
#   the worldline of the observer at rest. It measures ten years.
#   [The inset] plots two proper times.
#   Across, the accelerated observer.
#   Up, the clock at rest, read along the line of simultaneity
#   of the accelerated observer.
#   The clock at rest jumps when this line swings.
#   For the first piece, both observers are the same,
#   so the curve is the diagonal. There is no jump.
#   .
#   [Now let's break] the piece in two, at the turn.
#   The two new pieces and the straight one form a triangle,
#   just like in the twin paradox.
#   The two new pieces hold less proper time: nine point four seven.
#   [Look at the inset.]
#   Along each piece, the curve stays below the diagonal:
#   for the traveller, the clock at rest runs slow.
#   The line of simultaneity swings at the kink,
#   and the clock at rest jumps ahead.
#   [The curve still] ends at ten, at the reunion,
#   but left from the diagonal:
#   the traveller is younger.
#   .
#   [Doubling again], each new kink makes a new triangle.
#   The sum shrinks further.
#   [Notice] the small step down.
#   Here the traveller speeds up, away from the observer at rest.
#   The line of simultaneity tilts back,
#   and the clock at rest slips back a little.
#   The rule: accelerate away from the observer at rest,
#   and its clock slips back; accelerate toward it, and its clock jumps ahead.
#   The farther away, the bigger the jump.
#   The big jumps come in the turn, far from the observer at rest.
#   .
#   [And once more]: more steps, smaller ones.
#   The curve ends further left still: eight point eight one.
#   .
#   [The pieces become] infinitely short in the limit.
#   Each takes the velocity of its instant,
#   and the sum becomes an integral.
#   [Let's ride along.]
#   The clock at rest runs slow going out.
#   [The line swings] smoothly through the turn,
#   and the clock at rest races ahead.
#   [It runs slow again] on the way back.
#   The inset shows the steps melted into a smooth curve.
#   The traveller has aged eight point six nine years at the reunion.
#   .
#   [So the traveller] ages less than the observer at rest.
#   Sharp turn or smooth acceleration:
#   the straight worldline has the most proper time.
#   .
#   We can now compute the proper time of any worldline.
#   Next, we go the other way:
#   we build a worldline from its acceleration.
#   But first, we need another concept for speed.
#   .
#
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid numbers, which the transcription may
# write as digits.
CUES = {
    "triangle": "the previous slide replaced",
    "sum": "sum formula",
    "one_chord": "we begin",
    "inset": "the inset",
    "two_chords": "now let's break",
    "look": "look at the inset",
    "curve_end": "the curve still",
    "four_chords": "doubling again",
    "step_down": "notice",
    "eight_chords": "and once more",
    "integral": "the pieces become",
    "worldline_pass": "let's ride along",
    "turn": "the line swings",
    "back": "it runs slow again",
    "lesson": "so the traveller",
}


def main() -> None:
    layout = StandardLayout(HEADLINE)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="An Accelerated Trip",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        diagram = animation.add_diagram(x_range=acceleration.X_RANGE, t_range=acceleration.T_RANGE, pos=layout.diagram_pos, size=(layout.diagram_size,) * 2)
        acceleration.add_clocks(animation, diagram)
        scene = acceleration.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(
                *acceleration.update_scene(scene, seconds),
                slide_labels=band_labels + layout.key_points(POINTS, seconds),
                slide_pictures=layout.headline_pictures(seconds, 1.0 + HEADLINE_PULSE_GROWTH * SUM_PULSE.at(seconds)),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
