"""Slide 3.11: the twin paradox, and why changing direction costs the traveller time.

Slide 3.10 compared two observers who meet only once, through each one's
simultaneity: time dilation for one, length contraction for the other.
This slide makes two clocks meet twice, at a departure and a reunion, so
they can be compared side by side. A twin stays home, at rest: observer A.
The traveller leaves aboard the orange observer, and comes back aboard the
green one. The three worldlines form a triangle, from the departure to the
reunion, each side measured by the metric: about 2.30 for the twin at home,
0.57 for each leg of the trip.

The slide's core is why the traveller ages less. Riding along its path, the
traveller carries its line of simultaneity, which reads purple's clock
where it crosses purple's worldline. On each leg, purple's clock runs slow:
0.28 per leg. At the turnaround, the traveller's simultaneity swings, from
orange's slope to green's, and purple's "now" leaps 1.74 years:
0.28 + 1.74 + 0.28 = 2.30. Purple's simultaneity never swings: only the
traveller changed direction. Between two events, the straight, inertial
worldline has the most proper time.

Chapter 3, slide 11 of the video. The slide frames
``minkowski_twin_paradox``, played as it is, in the series' standard layout
(see ``discover_spacetime.slides.StandardLayout``): the navy band with the title,
"The twin paradox", and the chapters, Minkowski spacetime current; the
diagram on the left; and on the right the key points of the narration,
bulleted, each appearing on its beat:

1. purple at rest -- as it pulses;
2. orange (v = 0.87 c) leaves purple at A (t = 0, x = 0) -- as it pulses;
3. orange meets green at B (t = 1.15, x = 1.00) -- as green pulses;
4. green (v = -0.87 c) meets purple at C (t = 2.30, x = 0) -- as C pulses;
5. a triangle: two paths from A to C -- as it is highlighted;
6. |AB| + |BC| < |AC| -- as the narration notes the straight line is the
   longest;
7. on each leg, purple's clock runs slow for the traveller -- as the ride
   starts;
8. at B, purple's clock jumps 1.74 years for the traveller -- at the
   turnaround;
9. the traveller ages 1.14, the twin at home 2.30 -- as the path pulses.

The headline first describes the problem, then asks which twin is younger,
when each finds the clock of the other running slow. To close, it states the
message: straight worldlines maximize proper time, the reverse of Euclid's
straight line, the shortest.
"""

from __future__ import annotations

from pathlib import Path

import minkowski_twin_paradox as twins

from spacetime_lab import AnimationRenderer
from discover_spacetime import references
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band, reference_footer

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = twins.FRAME_RATE
FRAME_COUNT = twins.FRAME_COUNT

CHAPTER = 3
TITLE = "The twin paradox"

# The animation's own beats: the resolution, and the triangle's inequality,
# on which the metric leaves.
LESSON_START = twins.LESSON_START
INEQUALITY_START = twins.INEQUALITY_START

# The headline: first the problem, as the narration poses it; to close, the
# slide's message, the reverse of Euclid's, where the straight line is the
# shortest.
PROBLEM = (
    r"One twin stays home, the other travels at high speed and comes back.$^{1}$"
    r" Each finds the clock of the other running slow.\\[15.6pt] \textbf{Which twin is younger?}"
)
# The works the narration names, at the slide's bottom, each group with the
# key point that refers to it.
REFERENCES = [(0.5, [references.LANGEVIN_1911])]

HEADLINE = [
    (0.5, PROBLEM),
    (LESSON_START, r"\textbf{Straight worldlines maximize proper time}"),
]

def event(name: str, coordinates: tuple[float, float]) -> str:
    """Return an event's name with its coordinates in full, time first, as the key points introduce it; the diagram tags it bare, (t, x)."""
    x, t = coordinates
    ct, x = (f"{value:.2f}" if abs(value) > 1e-9 else "0" for value in (t, x))
    return rf"{name} $(t = {ct},\ x = {x})$"


# The moving observers' velocities, given though the coordinates hold them.
ORANGE_VELOCITY = rf"($v = {twins.SPEED:.2f}\,c$)"
GREEN_VELOCITY = rf"($v = {-twins.SPEED:.2f}\,c$)"

# The key points, each appearing on its beat of the animation's timeline;
# each observer with its velocity and each event with its coordinates, as
# the narration introduces them.
POINTS = [
    (twins.A_START, "Purple at rest"),
    (twins.B_START, f"Orange {ORANGE_VELOCITY} leaves purple at {event('A', (0.0, 0.0))}"),
    (twins.C_START, f"Orange meets green at {event('B', twins.B_EVENT)}"),
    (twins.REUNION_START, f"Green {GREEN_VELOCITY} meets purple at {event('C', twins.C_EVENT)}"),
    (twins.TRIANGLE_START, "A triangle: two paths from A to C"),
    (INEQUALITY_START, r"${\color{time} |AB| + |BC|} < {\color{time} |AC|}$"),
    (twins.RIDE_START, "On each leg, purple's clock runs slow for the traveller"),
    (twins.TURN_START, r"At B, purple's clock jumps ${\color{time} 1.74}$ years for the traveller"),
    (twins.PATH_START, r"The traveller ages ${\color{time} 1.14}$, the twin at home ${\color{time} 2.30}$"),
]

# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   The twin paradox was posed by Paul Langevin, in nineteen eleven.
#   One twin stays on Earth; the other travels to a distant star
#   at high speed, and comes back.
#   During the trip, each finds the clock of the other running slow.
#   So which one is younger when they meet again?
#   .
#   Here, we model it in its purest form:
#   no rocket, no engine, no acceleration.
#   Just the worldlines of three observers
#   forming a triangle.
#   .
#   [The first observer], in purple, is at rest.
#   [The second observer], in orange, moves at high speed,
#   and crosses the purple observer at A.
#   [Then the orange observer] meets a green one at B,
#   moving with the opposite velocity, back toward purple.
#   [They meet again] at C.
#   .
#   [Together, their worldlines] form a triangle,
#   from the departure at A to the reunion at C:
#   two different paths from A to C.
#   .
#   [Let's measure each side] with the metric:
#   AC measures two point three years, and AB zero point five seven.
#   [Centered on B], the metric gives BC: zero point five seven too.
#   .
#   [The straight line] from A to C is the longest!
#   This goes against our Euclidean intuition.
#   .
#   [Let's ride] along the path from A to B to C.
#   The light orange line marks the events the traveller calls now:
#   its line of simultaneity. Where it crosses the worldline of purple,
#   it reads the clock of purple.
#   Going out, the traveller ages zero point five seven,
#   while the clock of purple advances only zero point two eight:
#   it runs slow.
#   .
#   [At the turnaround], the traveller jumps from orange to green.
#   Its own clock stands still, but its line of simultaneity swings,
#   and the clock of purple leaps from zero point two eight
#   to two point zero two: one point seven four years, in no time.
#   .
#   [On the way back], the traveller ages another zero point five seven,
#   while the clock of purple advances again only zero point two eight.
#   .
#   [All along], the line of simultaneity of purple stays horizontal.
#   Purple never turns, so its now never jumps.
#   .
#   In the story, purple is the twin at home,
#   and the traveller rides orange out and green back.
#   [So the traveller], along AB and BC, ages one point one four,
#   [And the twin at home], going straight from A to C,
#   ages two point three: [the sum of the three] segments.
#   .
#   [There is no paradox]:
#   the twins meet again, and compare their clocks side by side.
#   On each leg, the clock of the other runs slow.
#   But only the traveller changed direction,
#   and only its simultaneity swung.
#   Between two events, the straight, inertial worldline
#   has the most proper time.
#   .
#   Finally, a smooth, accelerated worldline can be approximated
#   by straight segments: at each small turn,
#   the line of simultaneity swings a little.
#   The next slide makes this point explicit.
#   .
#
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid the observers' names, such as "B",
# often heard as "p", and numbers, which the transcription may write as
# digits.
CUES = {
    "a": "the first observer",
    "b": "the second observer",
    "c": "then the orange observer",
    "reunion": "they meet again",
    "triangle": "together",
    "metric": "let's measure each",
    "metric_b": "centered on",
    "inequality": "the straight line",
    "ride": "let's ride",
    "turn": "at the turn",
    "back": "on the way back",
    "purple_now": "all along",
    "path": "so the traveller",
    "home": "and the twin at home",
    "stretches": "the sum of the three",
    "lesson": "there is no paradox",
}


def main() -> None:
    layout = StandardLayout(HEADLINE)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="The Twin Paradox",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(x_range=twins.X_RANGE, t_range=twins.T_RANGE, pos=layout.diagram_pos, size=(layout.diagram_size,) * 2)
        scene = twins.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(
                twins.update_scene(scene, seconds),
                slide_labels=band_labels + layout.key_points(POINTS, seconds) + reference_footer(REFERENCES, seconds),
                slide_pictures=layout.headline_pictures(seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
