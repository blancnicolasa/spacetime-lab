"""Slide 2.04: proper time, proper distance, and the spacetime velocity vector.

Slide 2.03 showed that the Galilean transformation is a shear. This slide
measures on an observer's own clock and ruler. For B, moving at 3 km/h,
the shear first sets B upright, where its clock and ruler are the grid's:
one hour later B is at the event E_tau, and E_sigma is one kilometer away
at t = 0, reached from the origin O by the vectors tau and sigma, each 1
long, B's basis vectors; they give proper time and proper distance.
Sheared back, E_tau slides along the line t = 1 to where A reads it, and
tau looks longer, though it is still one hour on B's clock; it is tangent
to B's worldline: it is called the spacetime velocity vector, slide 1.04's
[1, dx/dt], its Delta t = 1 now explained, and every observer's is 1 long.
Generalizing this into the metric is left to slide 2.05.

Chapter 2, slide 4 of the video. The slide frames ``galilean_velocity_1``,
played as it is, in the series' standard layout (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title,
"Spacetime velocity", and the chapters, Galilean spacetime current; the
diagram on the left; and on the right, the headline, the message to
remember, each replacing the last in place:

- the transformation, as a matrix, time first, from the start;
- ||tau|| = t_B = 1 h and ||sigma|| = x_B = 1 km, once B is upright;
- tau = [1, v_B], written as slide 1.04 wrote it, as it is called the
  spacetime velocity vector;
- all observers move with velocity 1 in spacetime!, to close;

and below it the key points of the narration, bulleted, each appearing as
the narration reaches it, on the animation's own beats, the list scrolling
up once it fills its column:

1. proper time is written τ, proper distance σ -- as the narration
   names them;
2. we shear until B stands upright -- with the shear;
3. one hour later on its clock, B is at E_τ -- as E_tau appears, read off
   B's grid;
4. τ⃗ goes from O to E_τ, straight up -- as tau appears;
5. E_σ is one kilometer away, at time zero -- as E_sigma appears;
6. σ⃗ goes from O to E_σ -- as sigma appears;
7. the length of τ⃗ is 1 h, of σ⃗ 1 km -- as their lengths appear;
8. they are the basis vectors of B -- as B's grid appears;
   together, they form its inertial frame of reference;
9. they give proper time and proper distance;
10. in the grid of A, E_τ is at 3 km and 1 h -- once sheared back;
11. τ⃗ looks longer, but is still 1 h for B -- as its length pulses;
12. τ⃗ is tangent to the worldline of B -- as tau pulses;
13. τ⃗ is called the spacetime velocity vector -- as tau's formula
    appears;
14. Δt = 1 is one hour on the clock of B;
15. the length of τ⃗ is the proper time of B.

All the text, its math included, is typeset in the labels' font, by LaTeX
(see ``spacetime_lab.latex_text``). From this slide on, the series' colors
apply: time in blue, space in red.
"""

from __future__ import annotations

from pathlib import Path

import galilean_velocity_1 as velocity

from spacetime_lab import AnimationRenderer
from spacetime_lab.narration import beat
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = velocity.FRAME_RATE
FRAME_COUNT = velocity.FRAME_COUNT

CHAPTER = 2
TITLE = "Spacetime velocity"

# The Galilean transformation, as a matrix, time first.
GALILEAN_MATRIX = (
    r"$\begin{bmatrix} t_B \\ x_B \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ -v_B & 1 \end{bmatrix} \begin{bmatrix} t_A \\ x_A \end{bmatrix}$"
)

# The headline: the transformation; the vectors' lengths, once B is upright;
# tau, the spacetime velocity vector; and every observer's.
HEADLINE = [
    (velocity.DIAGRAM_START, r"\textbf{Galilean transformation}\\[15.6pt] " + GALILEAN_MATRIX),
    (velocity.NORMS_START, r"${\color{time}\|\vec{\tau}\| = t_B = 1}$ h" "\n\n" r"${\color{space}\|\vec{\sigma}\| = x_B = 1}$ km"),
    (velocity.VELOCITY_START, r"${\color{time}\vec{\tau}} = \begin{bmatrix} \Delta t \\ \Delta x \end{bmatrix} = \begin{bmatrix} 1 \\ v_B \end{bmatrix}$"),
    (velocity.ALL_START, r"\textbf{All observers move with velocity 1 in spacetime!}"),
]

# Key points the narration explains over a few sentences, each on its own
# cue; without narration, between the beats around them.
A_READING_POINT = beat("a_reading", velocity.A_READING_START)
TANGENT_POINT = beat("tangent", velocity.TANGENT_START)
FRAME_POINT = beat("frame_of_reference", velocity.FRAME_START + 2.5, earliest=velocity.FRAME_START)
NAMES_START = beat("names", velocity.DIAGRAM_START + 4.0, earliest=velocity.DIAGRAM_START)
WHY_START = beat("why", velocity.VELOCITY_START + 3.0, earliest=velocity.VELOCITY_START)
SAME_START = beat("same", velocity.ALL_START + 2.0, earliest=velocity.ALL_START)

# The key points, each appearing on its beat of the animation's timeline.
POINTS = [
    (NAMES_START, r"Proper time is written $\tau$, proper distance $\sigma$"),
    (velocity.SHEAR_START, "We shear until B stands upright"),
    (velocity.EVENT_TAU_START, r"One hour later on its clock, B is at $E_\tau$"),
    (velocity.TAU_START, r"$\vec{\tau}$ goes from $O$ to $E_\tau$, straight up"),
    (velocity.EVENT_SIGMA_START, r"$E_\sigma$ is one kilometer away, at time zero"),
    (velocity.SIGMA_START, r"$\vec{\sigma}$ goes from $O$ to $E_\sigma$"),
    (velocity.NORMS_START, r"The length of $\vec{\tau}$ is 1 h, of $\vec{\sigma}$ 1 km"),
    (velocity.FRAME_START, "They are the basis vectors of B"),
    (FRAME_POINT, "Together, they form its inertial frame of reference"),
    (velocity.PROPER_START, "They give proper time and proper distance"),
    (A_READING_POINT, r"In the grid of A, $E_\tau$ is at 3 km and 1 h"),
    (velocity.LONGER_START, r"$\vec{\tau}$ looks longer, but is still 1 h for B"),
    (TANGENT_POINT, r"$\vec{\tau}$ is tangent to the worldline of B"),
    (velocity.VELOCITY_START, r"$\vec{\tau}$ is called the spacetime velocity vector"),
    (WHY_START, r"$\Delta t = 1$ is one hour on the clock of B"),
    (SAME_START, r"The length of $\vec{\tau}$ is the proper time of B"),
]

# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   Here,
#   observer B moves at three kilometers per hour.
#   .
#   Let's find what B measures,
#   with its own clock and its own ruler.
#   In spacetime, [proper time, the time]
#   on the clock of B,
#   is traditionally written tau.
#   And for proper distance,
#   the distance on its ruler,
#   we'll write sigma.
#   .
#   [Let's apply] the shear,
#   until B stands upright.
#   Now the grid is the grid of B:
#   B is at rest.
#   .
#   [First, the clock].
#   One hour later on its clock,
#   B is at the event we call E tau:
#   zero kilometers and one hour.
#   .
#   [Draw the vector] tau,
#   from the origin O to E tau,
#   straight up.
#   .
#   [Now the ruler].
#   The event E sigma is one kilometer away,
#   at time zero.
#   .
#   [Draw the vector] sigma,
#   from the origin to E sigma.
#   .
#   [So the length] of tau is one hour,
#   and the length of sigma is one kilometer.
#   .
#   They are the [basis vectors] of B:
#   [together, they form] its inertial frame of reference.
#   They span its grid, the square one.
#   .
#   They give [proper time],
#   read on the clock of B,
#   and proper distance,
#   read on its ruler.
#   .
#   Now let's [go back] to the point of view of A.
#   .
#   [In the grid of] A,
#   E tau is at three kilometers and one hour:
#   the shear slid it along the line t equals one.
#   .
#   [On the diagram], tau looks longer.
#   But it is still one hour on the clock of B.
#   And sigma has not moved.
#   .
#   [It lies along] the worldline of B,
#   tangent to it.
#   .
#   Tau is [called the spacetime] velocity vector of B.
#   .
#   Its components are delta t, one,
#   and delta x, v B.
#   .
#   It is the [vector we drew] in the introduction,
#   and now we know why delta t is one:
#   it is the time basis vector of B,
#   one hour on its own clock.
#   .
#   And this holds for [every observer]:
#   all observers move with velocity one in spacetime,
#   whatever unit of time we choose.
#   .
#   [In this example],
#   tau has different coordinates in A and in B,
#   but it is the same vector.
#   In B, it points purely in the time direction:
#   it has no space component.
#   .
#   So we can give a meaning to the length of tau, even in A:
#   it is the proper time of B,
#   going from O to E tau:
#   one hour.
#   .
#   While defining spacetime velocity,
#   we implicitly touched a second core concept of spacetime:
#   the metric,
#   which we will develop next.
#   .
#
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid the observers' names, such as "B",
# often heard as "p", the vectors' names, "tau" and "sigma", numbers, which
# the transcription may write as digits, and "shear", which it may hear as
# "sheer".
CUES = {
    "names": "proper time the time",
    "shear": "let's apply",
    "event_tau": "first the clock",
    "tau": "draw the vector",
    "event_sigma": "now the ruler",
    "sigma": "draw the vector",
    "norms": "so the length",
    "frame": "basis vectors",
    "frame_of_reference": "together they form",
    "proper": "proper time",
    "back": "go back",
    "a_reading": "in the grid of",
    "longer": "on the diagram",
    "tangent": "it lies along",
    "velocity": "called the spacetime",
    "why": "vector we drew",
    "all": "every observer",
    "same": "in this example",
}


def main() -> None:
    layout = StandardLayout(HEADLINE)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="Spacetime Velocity",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(x_range=velocity.X_RANGE, t_range=velocity.T_RANGE, pos=layout.diagram_pos, size=(layout.diagram_size,) * 2)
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
