"""Slide 1.02: velocity as a slope, the classic derivative.

Chapter 1, slide 2 of the video. The slide frames ``timespace_derivative_1``,
played as it is, in the series' standard layout (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title,
"Velocity as a slope", and the chapters, the introduction current; the
diagram on the left; and on the right the headline and, below it, the key
points of the narration, bulleted, each appearing as the narration reaches
it, on the animation's own beats:

1. over a short time Delta t, A moves by Delta x -- as the legs Delta t and
   Delta x appear;
2. Delta x over Delta t is the average velocity of A -- with the secant;
3. velocity is speed with a sign -- as the narration says so;
4. as Delta t goes to zero, we get the derivative -- as Delta t shrinks;
5. velocity is the slope of the tangent -- with the tangent;
6. the tangent steepens: A is running fast -- as P slides up the steep stretch;
7. the tangent flattens: A is barely moving -- as P slides down into A's dip.

The headline carries the formulas, the slide's message: first the average
velocity, Delta x over Delta t; then, as Delta t shrinks, the derivative,
dx/dt, its limit, the d set upright, as a differential.
"""

from __future__ import annotations

from pathlib import Path

import timespace_derivative_1 as derivative

from spacetime_lab import AnimationRenderer
from spacetime_lab.narration import beat
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = derivative.FRAME_RATE
FRAME_COUNT = derivative.FRAME_COUNT

CHAPTER = 1
TITLE = "Velocity as a slope"

# The headline, the slide's message, in the formulas: the average velocity,
# from the start, as the secant is the slide's first measure; then, as Delta t
# shrinks, the derivative, its limit.
HEADLINE = [
    (0.5, r"\textbf{Average velocity}\\[15.6pt] $\bar{v}_A = \dfrac{\Delta x}{\Delta t}$"),
    (derivative.SHRINK_START, r"\textbf{Velocity, the derivative}\\[15.6pt] $v_A(t) = \dfrac{\mathrm{d}A(t)}{\mathrm{d}t} = \lim\limits_{\Delta t \to 0} \dfrac{\Delta x}{\Delta t}$"),
]

# Key points the narration explains over a few sentences, each on its own
# cue; without narration, between the beats around them.
SIGN_START = beat("sign", (derivative.SECANT_START + derivative.SHRINK_START) / 2, earliest=derivative.SECANT_START)

# The key points, each appearing on its beat of the animation's timeline.
POINTS = [
    (derivative.LEGS_START, r"Over a short time $\Delta t$, A moves by $\Delta x$"),
    (derivative.SECANT_START, r"$\Delta x$ over $\Delta t$ is the average velocity of A"),
    (SIGN_START, "Velocity is speed with a sign"),
    (derivative.SHRINK_START, r"As $\Delta t$ goes to zero, we get the derivative"),
    (derivative.TANGENT_START, "Velocity is the slope of the tangent"),
    (derivative.STEEP_START, "The tangent steepens: A is running fast"),
    (derivative.FLAT_START, "The tangent flattens: A is barely moving"),
]

# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   We warm up by recalling simple definitions of speed and velocity
#   that we will use to crack spacetime open.
#   .
#   Here is our race from the previous slide.
#   Let's follow A.
#   .
#   [Pick an instant] on A's curve, and call it P.
#   A moment later, A is at Q.
#   .
#   Between P and Q, a short time delta t passes,
#   and A moves by a displacement delta x.
#   .
#   Divide delta x by delta t:
#   [delta x over] delta t is A's average velocity
#   over that short time.
#   .
#   [Delta x can be negative], and so can the velocity:
#   velocity is speed with a sign.
#   .
#   On the diagram, it is simply the slope
#   of the line through P and Q,
#   called the secant.
#   .
#   Now, [let delta t shrink].
#   On screen, Q slides down the curve toward P.
#   .
#   As delta t goes to zero,
#   the average velocity becomes the velocity at one single instant:
#   the instantaneous velocity.
#   .
#   You know it as the derivative of A with respect to t,
#   written d A over d t.
#   .
#   On the screen: the secant has [turned into the tangent].
#   .
#   So here is the picture to remember:
#   velocity is the slope of the tangent.
#   .
#   Let's move P up this [steep stretch].
#   The tangent steepens:
#   A is running fast.
#   .
#   And now [down into] the dip.
#   The tangent flattens:
#   A is barely moving,
#   just about to turn around.
#   .
#   So on a timespace diagram,
#   velocity is a slope.
#   .
#   But in physics, motion is usually drawn as an arrow,
#   a velocity vector.
#   Let's recall how that works
#   when both axes are space.
#
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). Whisper hears "dip" as "deep", too far apart to
# match, so the flat tangent's cue is the words before it.
CUES = {
    "legs": "pick an instant",
    "secant": "delta x over",
    "sign": "delta x can be negative",
    "shrink": "let delta t shrink",
    "tangent": "turned into the tangent",
    "steep": "steep stretch",
    "flat": "down into",
}


def main() -> None:
    layout = StandardLayout(HEADLINE)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="Velocity as a Slope",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(
            x_range=derivative.X_RANGE, t_range=derivative.T_RANGE, orientation=derivative.ORIENTATION,
            pos=layout.diagram_pos, size=(layout.diagram_size,) * 2,
        )
        scene = derivative.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(
                derivative.update_scene(scene, seconds),
                slide_labels=band_labels + layout.key_points(POINTS, seconds),
                slide_pictures=layout.headline_pictures(seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
