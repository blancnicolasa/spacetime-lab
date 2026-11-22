"""Slide 3.09: time dilation, both ways: each observer sees the other's clock run slow.

Slide 3.08 showed the Lorentz transformation sliding events along
hyperbolas. This slide reads a consequence off them. Two inertial observers
pass each other at the origin, orange at rest, green at 0.87c, each with
its velocity vector, one unit of its own time, ending on the first grey
hyperbola. Seen from the orange observer, the green vector's tip is two
units of orange time up: when the green clock reads 1, the orange clock
reads 2. Switched to the green observer's view, the reverse holds. Both are
right: each compares distant clocks with its own lines of simultaneity,
and they differ. Only a reunion can settle who aged more: the twin paradox,
slide 3.11.

Chapter 3, slide 9 of the video. The slide frames ``minkowski_transform_2``,
played as it is, in the series' standard layout (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title,
"Time dilation, both ways", and the chapters, Minkowski spacetime current;
the diagram on the left; and on the right the key points of the narration,
bulleted, each appearing on its beat:

1. two inertial observers pass each other -- as they appear;
2. for orange, green's clock runs twice as slow -- with the first reading;
3. the grid only tags events: it cannot measure distances -- as the
   narration resolves the reading: the grid tags the green tip t = 2, yet
   the metric measures the green arrow 1, like the orange one;
4. now from green's point of view -- as the view switches;
5. for green, orange's clock runs twice as slow -- with the second reading;
6. simultaneity of events is relative -- as the narration turns to the
   lines of simultaneity, both space axes pulsing;
7. both velocity vectors have length one;
8. next: simultaneity at work, slide 3.10.
"""

from __future__ import annotations

from pathlib import Path

import minkowski_transform_2 as dilation

from spacetime_lab import FADE_SECONDS, AnimationRenderer
from spacetime_lab.narration import beat
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = dilation.FRAME_RATE
FRAME_COUNT = dilation.FRAME_COUNT

CHAPTER = 3
TITLE = "Time dilation, both ways"

# The grid's point, on its cue after the first reading; without narration,
# a moment after it, before the view switches.
GRID_START = beat("grid", dilation.FIRST_READING_START + FADE_SECONDS + 4.0, earliest=dilation.FIRST_READING_START)
# The closing's key points, each on its cue; without narration, one after
# the other once the second reading is shown. The first is the animation's
# own beat: both space axes pulse on it.
BOTH_RIGHT_START = dilation.BOTH_RIGHT_START
LENGTH_START = beat("length", BOTH_RIGHT_START + 3.0, earliest=BOTH_RIGHT_START)
REUNION_START = beat("reunion", LENGTH_START + 3.0, earliest=LENGTH_START)

# The key points, each appearing on its beat of the animation's timeline.
POINTS = [
    (dilation.OBSERVERS_START, "Two inertial observers pass each other"),
    (dilation.FIRST_READING_START, "For orange, green's clock runs twice as slow"),
    (GRID_START, "The grid only tags events: it cannot measure distances"),
    (dilation.BOOST_START, "Now from green's point of view"),
    (dilation.SECOND_READING_START, "For green, orange's clock runs twice as slow"),
    (BOTH_RIGHT_START, "Simultaneity of events is relative"),
    (LENGTH_START, "Both velocity vectors have length one"),
    (REUNION_START, "Next: simultaneity at work"),
]

# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   [Here are two] inertial observers, passing each other at the origin:
#   the orange one at rest,
#   and the green one moving fast.
#   Each arrow is its observer's velocity vector:
#   one unit of its own time, ending on the first hyperbola.
#   .
#   [Seen from the orange] observer,
#   the tip of the green arrow lies two units of orange time up.
#   When the green clock reads one, the orange observer tags
#   this event with t equals two: in its coordinate grid,
#   the event is simultaneous with its own clock reading two.
#   .
#   [But careful]: you cannot measure distances with the grid.
#   It only tags the tip of the green arrow with t equals two.
#   The metric measures the arrow: its tip lies on the first hyperbola,
#   so it is one unit long, like the orange one,
#   however longer it looks on screen.
#   .
#   [Now let's switch] to the point of view of the green observer.
#   .
#   [From there], we find the reverse:
#   when the orange clock reads one, the green clock reads two.
#   .
#   So here again: the tip of the orange arrow is tagged
#   with t equals two in the grid of the green observer. But it
#   is not a distance.
#   .
#   [The observers' lines] of simultaneity
#   are tilted with respect to each other,
#   so they stamp the same events with different time coordinates.
#   [Yet both] velocity vectors have length one: neither clock
#   is slower.
#   .
#   [Having said this], time can truly differ
#   along different paths between the same two events.
#   But first, let's see these tilted lines of simultaneity at work.
#   .
#
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid numbers, which the transcription may
# write as digits.
CUES = {
    "observers": "here are two",
    "first_reading": "seen from the orange",
    "grid": "but careful",
    "boost": "now let's switch",
    "second_reading": "from there",
    "both_right": "the observers' lines",
    "length": "yet both",
    "reunion": "having said this",
}


def main() -> None:
    layout = StandardLayout()
    with AnimationRenderer(
        ANIMATION_NAME,
        title="Time Dilation, Both Ways",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(x_range=dilation.X_RANGE, t_range=dilation.T_RANGE, pos=layout.diagram_pos, size=(layout.diagram_size,) * 2)
        scene = dilation.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(
                dilation.update_scene(scene, seconds),
                slide_labels=band_labels + layout.key_points(POINTS, seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
