"""Slide 1.04: velocity in timespace, the last slide of the introduction.

Slide 1.03 drew velocity vectors in the Euclidean plane, tangent to the
path, as long as the speed. This slide draws one in timespace, on B's
curve alone: differentiating the event (t, x) with respect to time gives
the velocity vector [dt/dt, dx/dt] = [1, dx/dt], tangent to the curve, one
second across. At rest it is [1, 0]: it points along time, for time always
flows. But the vector's components are a second and some meters: its
length combines different units, and no longer gives the speed. The
narration closes the introduction: this vector needs a new meaning, and,
surprisingly, it always has length one, everywhere on the curve; to
understand why, we need to study what is hiding in plain sight, Galilean
spacetime.

Chapter 1, slide 4 of the video. The slide frames ``timespace_velocity_1``,
played as it is, in the series' standard layout (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title,
"Velocity in timespace", and the chapters, the introduction current; the
diagram on the left; and on the right the headline and, below it, the key
points of the narration, bulleted, each appearing as the narration reaches
it, on the animation's own beats:

1. the vector: the derivatives of t and x by time -- with the
   vector;
2. the vector is tangent, its tip one second ahead -- with the line one
   second ahead;
3. B at rest: its vector points along time -- as the vector pulses;
4. time always flows, even for B at rest -- as the instant creeps on;
5. the vector's length combines different units -- as the instant
   sweeps out of the pause, before the components appear;
6. it does not give the speed anymore -- as the narration says it;
7. we need to give this vector a new meaning -- as the closing narration
   begins;
8. surprisingly, it always has length one -- as the narration says it;
9. to understand why, we study Galilean spacetime -- as the narration
   names it.

The headline first names the slide's subject, velocity in timespace;
then, with the vector, gives the formula: the velocity vector,
[dt/dt, dx/dt] = [1, dx/dt]; and, with its components, adds its length,
the square root of (1 s)^2 + (0.9 m)^2, which has no meaning yet.
"""

from __future__ import annotations

from pathlib import Path

import timespace_velocity_1 as velocity

from spacetime_lab import AnimationRenderer
from spacetime_lab.narration import beat
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = velocity.FRAME_RATE
FRAME_COUNT = velocity.FRAME_COUNT

CHAPTER = 1
TITLE = "Velocity in timespace"

# Key points the narration explains over a few sentences, each on its own
# cue; and the closing one, on the narration's naming of Galilean spacetime.
SPEED_START = beat("speed", velocity.COMPONENTS_START + 2.0, earliest=velocity.UNITS_START)
SURPRISE_START = beat("surprise", velocity.CLOSING_START + 3.0, earliest=velocity.CLOSING_START)
ANSWER_START = beat("answer", SURPRISE_START + 5.0, earliest=SURPRISE_START)

# The key points, each appearing on its beat of the animation's timeline.
POINTS = [
    (velocity.VECTOR_START, "The vector: the derivatives of t and x by time"),
    (velocity.TANGENT_START, "The vector is tangent, its tip one second ahead"),
    (velocity.REST_START, "B at rest: its vector points along time"),
    (velocity.FLOW_START, "Time always flows, even for B at rest"),
    (velocity.UNITS_START, "The vector's length combines different units"),
    (SPEED_START, "It does not give the speed anymore"),
    (velocity.CLOSING_START, "We need to give this vector a new meaning"),
    (SURPRISE_START, "Surprisingly, it always has length one"),
    (ANSWER_START, "To understand why, we study Galilean spacetime"),
]

# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   In space, the velocity vector is tangent to the path,
#   and its length is the speed.
#   Now, back to our timespace diagram.
#   .
#   We differentiate the position with respect to time.
#   [This gives] the velocity vector: the derivative of t with respect to t, which is one,
#   and the derivative of x with respect to t.
#   .
#   [It is tangent] to the curve,
#   and its tip lies exactly one second ahead:
#   delta t equals one.
#   .
#   Now, let's [move on] to where B stops.
#   .
#   B [is at rest]: dx over dt is zero.
#   Its velocity vector is one, zero:
#   it points along time.
#   .
#   [In fact], time always flows.
#   Even at rest, B keeps moving through time:
#   it stands still in space,
#   but not in time.
#   .
#   [So the length] of the vector combines
#   space and time components with different units.
#   [It does not give] the speed anymore.
#   .
#   [We need to give] a new meaning to this vector.
#   And [you might be surprised] to learn that it always
#   has length one, everywhere on the curve.
#   To understand why, we need to study what has been
#   [hiding in] plain sight all along:
#   .
#   Galilean spacetime.
#   .
#
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid the words the transcription misses:
# "B", often heard as "p", "arrow", as "a row", and "steeply".
CUES = {
    "vector": "this gives",
    "tangent": "it is tangent",
    "sweep": "move on",
    "rest": "is at rest",
    "flow": "in fact",
    "units": "so the length",
    "speed": "it does not give",
    "closing": "we need to give",
    "surprise": "you might be surprised",
    "answer": "hiding in",
}

# The headline: first the slide's subject, keeping the formula for the
# vectors; then, with them, the formula, the velocity vector with its time
# component 1; and, with its components, its length, which mixes
# seconds and meters.
VELOCITY = r"$\vec{v} = \begin{bmatrix} \dfrac{\mathrm{d}t}{\mathrm{d}t} \\[40pt] \dfrac{\mathrm{d}x}{\mathrm{d}t} \end{bmatrix} = \begin{bmatrix} 1 \\[40pt] \dfrac{\mathrm{d}x}{\mathrm{d}t} \end{bmatrix}$"
HEADLINE = [
    (0.5, r"\textbf{Velocity in timespace}"),
    (velocity.VECTOR_START, r"\textbf{Velocity vector}\\[15.6pt] " + VELOCITY),
    (
        velocity.COMPONENTS_START,
        r"\textbf{Velocity vector}\\[15.6pt] " + VELOCITY
        + r"\\[15.6pt] $\|\vec{v}_B\| = \sqrt{(1\,\mathrm{s})^2 + (0.9\,\mathrm{m})^2} = $ ?",
    ),
]

def main() -> None:
    layout = StandardLayout(HEADLINE)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="Velocity in Timespace",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(
            x_range=velocity.X_RANGE, t_range=velocity.T_RANGE, orientation=velocity.ORIENTATION,
            pos=layout.diagram_pos, size=(layout.diagram_size,) * 2,
        )
        scene = velocity.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(
                velocity.update_scene(scene, seconds),
                slide_labels=band_labels + layout.key_points(POINTS, seconds),
                slide_pictures=layout.headline_pictures(seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
