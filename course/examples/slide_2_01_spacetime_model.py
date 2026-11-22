"""Slide 2.01: the spacetime diagram, the first slide of Galilean spacetime.

The introduction ended on Galilean spacetime, hiding in plain sight in the
timespace diagrams. This slide sets up its diagram: space horizontal, time
vertical, a convention only; worldlines, the trajectories of observers;
stationary observers, vertical, among them the grid's vertical lines and the
time axis, the current observer; and inertial observers, tilted, the
flatter the faster, never flat: a flat line is a line of simultaneous
events.

Chapter 2, slide 1 of the video. The slide frames ``galilean_worldlines_1``,
played as it is, in the series' standard layout, without a headline (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title, "The
spacetime diagram", and the chapters, Galilean spacetime current; the
diagram on the left; and on the right, the key points of the narration,
bulleted, each appearing as the narration reaches it, on the animation's own
beats, the list scrolling up once it fills its column:

1. space runs horizontally, time vertically -- with the diagram;
2. the math does not care which way we draw it -- after a pause;
3. a worldline x(t) is the path of an observer -- as the gold worldline is
   drawn;
4. any vertical line is an observer at rest -- with the green worldline;
5. even the grid's vertical lines are at rest -- as the grid's vertical lines
   pulse;
6. and the t axis is called the current observer -- as the time axis
   pulses, its dot appearing at the origin;
7. a tilted straight line is an inertial observer -- with the purple
   worldline;
8. the flatter the line, the faster the observer -- as it tips toward horizontal;
9. a worldline can never be flat -- as it tips on, ever faster;
10. a flat line is a line of simultaneous events -- as the narration
    defines it, the grid's horizontal lines pulsing from the sentence before.

The points are direct statements, each leading with its concept.
"""

from __future__ import annotations

from pathlib import Path

import galilean_worldlines_1 as worldlines

from spacetime_lab import AnimationRenderer
from spacetime_lab.narration import beat
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = worldlines.FRAME_RATE
FRAME_COUNT = worldlines.FRAME_COUNT

CHAPTER = 2
TITLE = "The spacetime diagram"

# The last key point appears on its own cue, as the narration defines a flat
# line, after the horizontal lines have started to pulse.
SIMULTANEITY_POINT = beat("flat_line", worldlines.SIMULTANEITY_START)

# The key points, each appearing on its beat of the animation's timeline.
POINTS = [
    (worldlines.DIAGRAM_START, "Space runs horizontally, time vertically"),
    (worldlines.CONVENTION_START, "The math does not care which way we draw it"),
    (worldlines.WORLDLINE_START, "A worldline x(t) is the path of an observer"),
    (worldlines.STATIONARY_START, "Any vertical line is an observer at rest"),
    (worldlines.GRID_PULSE_START, "Even the grid's vertical lines are at rest"),
    (worldlines.AXIS_PULSE_START, "And the t axis is called the current observer"),
    (worldlines.INERTIAL_START, "A tilted straight line is an inertial observer"),
    (worldlines.FASTER_START, "The flatter the line, the faster the observer"),
    (worldlines.LIMIT_START, "A worldline can never be flat"),
    (worldlines.PAN_START, "Flat would cover any distance in no time"),
    (SIMULTANEITY_POINT, "A flat line is a line of simultaneous events"),
]

# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   This is a spacetime diagram:
#   space runs horizontally, and time vertically.
#   .
#   It is [just a convention].
#   The timespace diagrams we saw before
#   showed the same thing, with the axes swapped:
#   the math doesn't care which way we draw it.
#   You might feel disoriented at first,
#   but this convention is widely used,
#   so let's adopt it right away.
#   .
#   The units are still arbitrary:
#   for this example, distances are in kilometers, and times in hours.
#   .
#   Now [draw a curve], x of t.
#   It is called a worldline and
#   represents the path of an object through spacetime.
#   We call such an object an observer.
#   .
#   [Here is an observer] at rest.
#   It stays at the same place as time goes by,
#   so its worldline is a vertical line.
#   In fact, any vertical line is an observer at rest.
#   .
#   [Even the grid's] vertical lines are observers at rest.
#   .
#   [And so is the time] axis:
#   we call it the current observer,
#   because the diagram shows spacetime from its point of view.
#   .
#   [Now take] an observer moving at a steady speed,
#   one kilometer per hour.
#   Its worldline is a tilted straight line:
#   we call it an inertial observer.
#   .
#   [The flatter] the line, the faster the observer:
#   here, five kilometers per hour.
#   .
#   [Faster still]: a hundred kilometers per hour.
#   The line looks flat,
#   but a worldline can never be flat.
#   .
#   Let's [slide along] the x axis to check.
#   Fifty kilometers away, the worldline is half an hour above the axis:
#   the time it took to cover those fifty kilometers.
#   A flat worldline would cover any distance in no time at all.
#   .
#   Let's [slide back].
#   .
#   [So flat lines] are not worldlines,
#   but they do have a meaning of their own:
#   [a flat line] is a line of simultaneous events:
#   all the events happening at the same time.
#   .
#   With these definitions in hand,
#   let's compute how the diagram looks to another observer.
#   .
#
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid "worldline", which the transcription
# may split into "world line", and numbers, which it may write as digits.
CUES = {
    "convention": "just a convention",
    "worldline": "draw a curve",
    "stationary": "here is an observer",
    "grid_pulse": "even the grid",
    "axis_pulse": "and so is the time",
    "inertial": "now take",
    "faster": "the flatter",
    "limit": "faster still",
    "pan": "slide along",
    "pan_back": "slide back",
    "simultaneity": "so flat lines",
    "flat_line": "a flat line",
}


def main() -> None:
    layout = StandardLayout()
    with AnimationRenderer(
        ANIMATION_NAME,
        title="The Spacetime Diagram",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        diagram = animation.add_diagram(
            x_range=worldlines.X_RANGE, t_range=worldlines.T_RANGE, pos=layout.diagram_pos, size=(layout.diagram_size,) * 2,
        )
        scene = worldlines.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            # The animation's view, sliding right and back at its fastest
            # speed.
            diagram.set_range(*worldlines.view(seconds))
            animation.render(
                worldlines.update_scene(scene, seconds),
                slide_labels=band_labels + layout.key_points(POINTS, seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
