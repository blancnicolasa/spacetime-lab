"""Slide 3.14: uniform acceleration, built from boosts: the same rapidity gained over the same proper time.

Slide 3.13 found the rapidity, the natural measure of speed. This slide
builds uniform acceleration from it. A chain of observers, each one unit of
proper time long, starts straight: inertial motion. Then each in turn is
boosted by the same rapidity, 0.5, its tip sliding along its own unit
hyperbola, and the rest of the chain turns with it: the worldline bends.
The rapidity grows evenly, half a unit a step, while the speed rises ever
more slowly toward 1. The same rapidity gained over the same proper time:
that is uniform acceleration, as the traveller feels it. Slide 3.15 shrinks
the steps toward the smooth worldline they converge to.

Chapter 3, slide 14 of the video. The slide frames
``minkowski_uniform_acceleration``, played as it is, in the series'
standard layout (see ``discover_spacetime.slides.StandardLayout``): the navy
band with the title, "Uniform acceleration", and the chapters, Minkowski
spacetime current; the diagram on the left; and on the right the key points
of the narration, bulleted, each appearing on its beat:

1. a chain of observers, each one unit of proper time -- as it appears;
2. boost each by the same rapidity, 0.5 -- with the first boost;
3. rapidity grows evenly, speed ever more slowly -- with the second;
4. uniform acceleration: equal rapidity per proper time -- to close.
"""

from __future__ import annotations

from pathlib import Path

import minkowski_uniform_acceleration as acceleration

from spacetime_lab import AnimationRenderer
from spacetime_lab.narration import beat
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = acceleration.FRAME_RATE
FRAME_COUNT = acceleration.FRAME_COUNT

CHAPTER = 3
TITLE = "Uniform acceleration"

# The closing's key point, on its cue; without narration, as the last vector
# turns green.
UNIFORM_START = beat("uniform", acceleration.GREEN_STARTS[-1], earliest=acceleration.BOOST_STARTS[-1])

# The key points, each appearing on its beat of the animation's timeline.
POINTS = [
    (acceleration.GREEN_STARTS[0], "A chain of observers, each one unit of proper time"),
    (acceleration.BLUE_STARTS[1], r"Boost each by the same rapidity, ${\color{purple} 0.5}$"),
    (acceleration.BLUE_STARTS[2], "Rapidity grows evenly, speed ever more slowly"),
    (UNIFORM_START, "Uniform acceleration: equal rapidity per proper time"),
]

# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   [Let's build] uniform acceleration from what we know.
#   Here is a chain of observers,
#   each with its velocity vector, one unit of its own time.
#   For now, they form a straight worldline: inertial motion.
#   .
#   [Now the first boost]:
#   the next observer gains a rapidity of one half.
#   Its tip slides along its own unit hyperbola as the vector turns,
#   and the rest of the chain turns with it: the worldline bends.
#   .
#   [Another boost], by the same rapidity,
#   after the same proper time.
#   The rapidity grows evenly, half a unit each time,
#   but the speed rises more and more slowly toward one.
#   .
#   [And again],
#   .
#   [and once more].
#   .
#   [This is uniform acceleration]:
#   the same rapidity gained over the same proper time.
#   It is the acceleration the traveller feels:
#   constant, step after step.
#   .
#   Let's shrink the steps,
#   and see the worldline they converge to.
#   .
#
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid numbers, which the transcription may
# write as digits.
CUES = {
    "chain": "let's build",
    "first_boost": "now the first boost",
    "second_boost": "another boost",
    "third_boost": "and again",
    "fourth_boost": "and once more",
    "uniform": "this is uniform acceleration",
}


def main() -> None:
    layout = StandardLayout()
    with AnimationRenderer(
        ANIMATION_NAME,
        title="Uniform Acceleration",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(x_range=acceleration.X_RANGE, t_range=acceleration.T_RANGE, pos=layout.diagram_pos, size=(layout.diagram_size,) * 2)
        scene = acceleration.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(
                acceleration.update_scene(scene, seconds),
                slide_labels=band_labels + layout.key_points(POINTS, seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
