"""Slide 1.01: the familiar timespace diagram, opening the introduction.

Chapter 1, slide 1 of the video. The slide frames ``timespace_diagram_1``,
played as it is, in the series' standard layout (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title,
"Timespace: a gentle start", and the chapters, the introduction current;
the diagram on the left; and on the right the headline, the slide's first
idea -- position, a function of time, x = A(t) -- and below it the key
points of the narration, bulleted, each appearing as the narration reaches
it, on the animation's own beats:

1. a familiar timespace diagram, taught in high school -- as the opening narration begins,
   with the diagram;
2. the horizontal axis t is time, in seconds -- as the time axis pulses;
3. the vertical axis x is position, in meters -- as the position axis pulses;
4. A and B could be runners racing on a line -- as the race starts;
5. at each instant, A and B have one position -- with the vertical
   bar;
6. but a position can be revisited -- with the horizontal bar;
7. the diagram shows the race at any time -- as the closing
   narration begins;
8. the steeper the curve, the faster the runner.
"""

from __future__ import annotations

from pathlib import Path

import timespace_diagram_1 as timespace

from spacetime_lab import AnimationRenderer
from spacetime_lab.narration import beat
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = timespace.FRAME_RATE
FRAME_COUNT = timespace.FRAME_COUNT

CHAPTER = 1
TITLE = "Timespace: a gentle start"

# The headline, the slide's first idea, from the start: a position is a
# function of time, x = A(t), one position at each instant.
HEADLINE = [(0.5, r"\textbf{Position, a function of time}\\[15.6pt] $x = A(t)$")]

# Key points the narration explains over a few sentences, each on its own
# cue; without narration, between the beats around them.
FLOWS_START = beat("flows", timespace.INSTANT_START, earliest=timespace.RACE_START)
STEEPER_START = beat("steeper", timespace.HISTORY_START + 6.0, earliest=timespace.HISTORY_START)

# The key points, each appearing on its beat of the animation's timeline.
POINTS = [
    (0.5, "A familiar timespace diagram, taught in high school"),
    (timespace.TIME_PULSE_START, "The horizontal axis t is time, in seconds"),
    (timespace.SPACE_PULSE_START, "The vertical axis x is position, in meters"),
    (timespace.RACE_START, "A and B could be runners racing on a line"),
    (FLOWS_START, "At each instant, A and B have one position"),
    (timespace.PLACE_START, "But a position can be revisited"),
    (timespace.HISTORY_START, "The diagram shows the race at any time"),
    (STEEPER_START, "The steeper the curve, the faster the runner"),
]

# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   .
#   We start this journey easy
#   with a familiar-looking timespace diagram,
#   the kind of diagram taught in high school.
#   .
#   The units are arbitrary here.
#   .
#   [We choose] seconds for the horizontal axis t.
#   .
#   [And meters] for the vertical axis x.
#   .
#   The [two curves], A and B,
#   could be cars or runners racing on a line.
#   .
#   [Time flows] continuously.
#   .
#   At [each instant],
#   A and B each have exactly one position:
#   the vertical line crosses each curve only once.
#   .
#   This means that A and B are functions of time.
#   .
#   But a position [can be revisited]:
#   the horizontal line crosses the curves several times.
#   .
#   .
#   Here B moves away, stays put, and then continues;
#   while A moves away, comes back, and moves away again.
#   .
#   So the diagram shows the [state of the race] at any time.
#   .
#   And [the shape of] each curve tells more:
#   the steeper it climbs, the faster the runner.
#   .
#   How fast is given by the slope,
#   which we'll look at next.
#
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``).
CUES = {
    "time_pulse": "we choose",
    "space_pulse": "and meters",
    "race": "two curves",
    "flows": "time flows",
    "instant": "each instant",
    "place": "can be revisited",
    "history": "state of the race",
    "steeper": "the shape of",
}


def main() -> None:
    layout = StandardLayout(HEADLINE)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="Timespace Diagrams",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(
            x_range=timespace.X_RANGE, t_range=timespace.T_RANGE, orientation=timespace.ORIENTATION,
            pos=layout.diagram_pos, size=(layout.diagram_size,) * 2,
        )
        scene = timespace.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(
                timespace.update_scene(scene, seconds),
                slide_labels=band_labels + layout.key_points(POINTS, seconds),
                slide_pictures=layout.headline_pictures(seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
