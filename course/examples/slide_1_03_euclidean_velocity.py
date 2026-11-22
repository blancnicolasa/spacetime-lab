"""Slide 1.03: the velocity vector in the Euclidean plane, the familiar case.

In the Euclidean plane, where both axes are space, the velocity vector is
easy to write and draw: [dx/dt, dy/dt], tangent to the path. That is what
is taught in high school. What is not taught is how to draw velocity on a
timespace diagram: the slide ends by stating that its time axis requires
a different solution. The next slide draws it there, and concludes that giving it a meaning
takes Galilean spacetime, closing the introduction.

Chapter 1, slide 3 of the video. The slide frames ``euclidean_velocity_1``,
played as it is, in the series' standard layout (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title,
"Velocity in Euclidean space", and the chapters, the introduction current;
the diagram on the left; and on the right the headline and, below it, the
key points of the narration, bulleted, each appearing as the narration
reaches it, on the animation's own beats:

1. both axes are in space, like a map -- with the plane;
2. time is not shown; it is the paths' parameter -- as the narration notes
   it, while A and B trace them;
3. the velocity vector is tangent to the path -- with the vectors;
4. the vector's length is the speed -- as the vectors run;
5. the path is steep, but A's vector is short -- as A crawls up its steep
   final stretch;
6. B's vector keeps the same length on any slope -- as the narration turns
   to B;
7. a vector is defined by a length and a direction -- as the narration
   defines a vector;
8. timespace diagrams have a time axis -- as the closing narration
   begins.

The headline carries the formulas, the slide's message: the velocity
vector, [dx/dt, dy/dt], from the start; then, as the narration turns to its
length, the speed, its magnitude, joins it.
"""

from __future__ import annotations

from pathlib import Path

import euclidean_velocity_1 as euclidean

from spacetime_lab import AnimationRenderer
from spacetime_lab.narration import beat
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = euclidean.FRAME_RATE
FRAME_COUNT = euclidean.FRAME_COUNT

CHAPTER = 1
TITLE = "Velocity in Euclidean space"

# The headline, the slide's message, in the formulas: the velocity vector
# from the start; then, as the narration turns to its length, the speed,
# its magnitude, joins it.
VELOCITY = r"$\vec{v}(t) = \begin{bmatrix} \dfrac{\mathrm{d}x}{\mathrm{d}t} \\[40pt] \dfrac{\mathrm{d}y}{\mathrm{d}t} \end{bmatrix}$"
HEADLINE = [
    (0.5, r"\textbf{Velocity vector}\\[15.6pt] " + VELOCITY),
    (
        euclidean.MAGNITUDE_POINT,
        r"\textbf{Velocity vector}\\[15.6pt] " + VELOCITY
        + r"\\[10pt] $\textrm{speed} = \|\vec{v}\| = \sqrt{\left(\dfrac{\mathrm{d}x}{\mathrm{d}t}\right)^2 + \left(\dfrac{\mathrm{d}y}{\mathrm{d}t}\right)^2}$",
    ),
]

# Key points the narration explains over a few sentences, each on its own
# cue; without narration, between the beats around them.
STEADY_START = beat("steady", (euclidean.STEEP_POINT + euclidean.CLOSING_START) / 2, earliest=euclidean.STEEP_POINT)
DIRECTION_START = beat("direction", (STEADY_START + euclidean.CLOSING_START) / 2, earliest=STEADY_START)

# The key points, each appearing on its beat of the animation's timeline.
POINTS = [
    (euclidean.DIAGRAM_START, "Both axes are in space, like a map"),
    (euclidean.TIME_POINT, "Time is not shown; it is the paths' parameter"),
    (euclidean.VECTOR_START, "The velocity vector is tangent to the path"),
    (euclidean.MAGNITUDE_POINT, "The vector's length is the speed"),
    (euclidean.STEEP_POINT, "The path is steep, but A's vector is short"),
    (STEADY_START, "B's vector keeps the same length on any slope"),
    (DIRECTION_START, "A vector is defined by a length and a direction"),
    (euclidean.CLOSING_START, "Timespace diagrams have a time axis"),
]

# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   .
#   Here is a new diagram.
#   This time, x and y, are in meters:
#   [both axes] are in space
#   like a map seen from above.
#   .
#   .
#   [The diagram shows] A and B traveling in this 2 dimensional space.
#   .
#   [Notice that time] is not shown on this map.
#   It only tells where each object is along its path:
#   at time t, A is at the point x of t, y of t.
#   .
#   In other words, A and B are parametric curves,
#   and time is the parameter.
#   .
#   Now, each object [carries its velocity vector]:
#   the derivatives of x and y with respect to t.
#   .
#   It is tangent to the path,
#   and its [length is] the speed.
#   .
#   On screen, A, is now [climbing steeply].
#   The path is steep, but A slows down:
#   its velocity vector is short.
#   .
#   [Meanwhile], B keeps a steady pace:
#   its velocity vector keeps the same length
#   on flat and steep segments.
#   .
#   [A vector is defined] by a length and a direction.
#   Speed is the length of the velocity vector, its magnitude.
#   The direction of the vector depends on the shape
#   of the curve, not its length.
#   .
#   This is the velocity vector in euclidean space.
#   .
#   [Timespace diagrams] have a time axis,
#   which requires a different solution for
#   interpreting vectors.
#   .
#
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). The run with the vectors keeps its pace: it
# starts so that A reaches its steep stretch on "climbing steeply".
CUES = {
    "axes_pulse": "both axes",
    "trace": "the diagram shows",
    "time_hidden": "notice that time",
    "vectors": "carries its velocity vector",
    "magnitude": "length is",
    "steep": "climbing steeply",
    "steady": "meanwhile",
    "direction": "a vector is defined",
    "closing": "time space diagrams",
}


def main() -> None:
    layout = StandardLayout(HEADLINE)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="Euclidean Velocity",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(
            x_range=euclidean.X_RANGE, t_range=euclidean.T_RANGE,
            pos=layout.diagram_pos, size=(layout.diagram_size,) * 2,
        )
        scene = euclidean.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(
                euclidean.update_scene(scene, seconds),
                slide_labels=band_labels + layout.key_points(POINTS, seconds),
                slide_pictures=layout.headline_pictures(seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
