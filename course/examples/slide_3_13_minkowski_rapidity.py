"""Slide 3.13: the rapidity, the natural measure of speed in Minkowski spacetime.

Slide 3.12 ended on the need for a better measure of speed. An observer's
worldline tilts; it crosses the unit hyperbola, one unit of proper time from
the origin, at an event; up to it, the blue leg, a time, cosh(eta); across,
the red leg, a distance, sinh(eta); their ratio is the speed, v = tanh(eta);
and the purple arc of the hyperbola, from the time axis to the worldline, is
the rapidity eta. For slow motion the arc and the red leg are nearly equal.
Tilted further, the speed saturates below 1, while the rapidity keeps
growing: the natural measure of speed, as rapidities add up, which the
uniform acceleration of slides 3.14 and 3.15 builds on.

Chapter 3, slide 13 of the video. The slide frames ``minkowski_rapidity``,
played as it is, in the series' standard layout (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title,
"Rapidity", and the chapters, Minkowski spacetime current; the diagram on
the left, stacked below its Galilean counterpart, ``galilean_rapidity``,
driven by the same beats, the two with the same x range so their time axes
line up; and on the right the key points of the narration, bulleted, each
appearing on its beat, scrolling as the column fills. First the introduction's, as it is spoken:

1. a Lorentz transformation is a hyperbolic rotation;
2. the unit circle and the unit hyperbola, x^2 + y^2 = 1 and t^2 - x^2 = 1;
3. the formulas differ only by a sign;
4. a hyperbolic rotation: a double shear, rescaled;
5. Euclidean rotation: add angles;
6. shearing: add velocities;
7. hyperbolic rotation: add rapidities.

Then the animation's, with the slide's own between them, each on its cue:

1. speed: the worldline's slope, v -- as it tilts;
2. tilting: a shear, or a hyperbolic rotation;
3. blue: the time up to the unit curve -- as the time leg appears;
4. red: the distance across -- as the distance leg appears;
5. cosh(eta), sinh(eta): the cosine and sine of the hyperbola;
6. cosh^2 - sinh^2 = 1, as cos^2 + sin^2 = 1;
7. v = red over blue -- as the speed appears;
8. purple: Galilean velocity, Minkowski rapidity eta -- as it appears;
9. each purple tick: another 0.5;
10. on the hyperbola, the ticks drift apart: equal steps;
11. eta grows without limit, Minkowski v stays below 1 -- as the worldline
    tilts further;
12. rapidity: the Galilean velocity of Minkowski spacetime -- to close.

The headline states the slide's message: first the rapidity, eta, and the
hyperbola's formula, cosh^2 - sinh^2 = 1, from the start; then, to close,
the Lorentz transformation written with it, a rotation's matrix with cosh
and sinh in place of cos and sin.
"""

from __future__ import annotations

from pathlib import Path

import galilean_rapidity as galilean
import minkowski_rapidity as rapidity

from spacetime_lab import AnimationRenderer
from spacetime_lab.animation import INSET_BORDER_COLOR
from spacetime_lab.narration import beat
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = rapidity.FRAME_RATE
FRAME_COUNT = rapidity.FRAME_COUNT

CHAPTER = 3
TITLE = "Rapidity"

# The closing's key point, on its cue; without narration, as the second tilt
# ends.
NATURAL_START = beat("natural", rapidity.SECOND_TILT_START + rapidity.SECOND_TILT_SECONDS, earliest=rapidity.SECOND_TILT_START)

# The introduction's key points, each on its cue, before the animation
# starts; without narration, all at once, at the start.
INTRO_POINTS = [
    ("lorentz", "A Lorentz transformation is a hyperbolic rotation"),
    ("circle", r"$x^2 + y^2 = 1$ and $t^2 - x^2 = 1$"),
    ("sign", "The formulas differ only by a sign"),
    ("double_shear", "A hyperbolic rotation: a double shear, rescaled"),
    ("angles", "Euclidean rotation: add angles"),
    ("velocities", "Shearing: add velocities"),
    ("rapidities", "Hyperbolic rotation: add rapidities"),
]

# The slide's own beats, for key points between the animation's: on their
# cues; without narration, a moment after the animation's beat before.
TILTING_START = beat("tilting", rapidity.FIRST_TILT_START + 1.0, earliest=rapidity.FIRST_TILT_START)
COSH_START = beat("cosh", rapidity.DISTANCE_LEG_START + 0.5, earliest=rapidity.DISTANCE_LEG_START)
IDENTITY_START = beat("identity", COSH_START + 0.5, earliest=COSH_START)
TICKS_START = beat("ticks", rapidity.RAPIDITY_START + 0.5, earliest=rapidity.RAPIDITY_START)
DRIFT_START = beat("drift", TICKS_START + 0.5, earliest=TICKS_START)

# The headline, the slide's message: the rapidity, and the hyperbola's
# formula its legs obey, as a rotation's angle obeys the circle's. Shown
# from the start, as the introduction compares the two formulas.
# To close, as the narration says it, the Lorentz transformation written
# with the rapidity: a rotation's matrix, cosh and sinh in place of cos and
# sin, one sign changed. The same transformation as slide 3.06's, time
# first, cosh(eta) being its gamma and sinh(eta) gamma v.
MATRIX_START = beat("matrix", NATURAL_START + 1.0, earliest=NATURAL_START)
LORENTZ_MATRIX = (
    r"\textbf{Lorentz transformation}\\[15.6pt] "
    r"$\begin{bmatrix} t_B \\ x_B \end{bmatrix} = "
    r"\begin{bmatrix} \cosh\eta & -\sinh\eta \\ -\sinh\eta & \cosh\eta \end{bmatrix}"
    r"\begin{bmatrix} t_A \\ x_A \end{bmatrix}$"
)
HEADLINE = [
    (0.5, r"\textbf{Rapidity $\eta$}\\[15.6pt] $\cosh^2\eta - \sinh^2\eta = 1$"),
    (MATRIX_START, LORENTZ_MATRIX),
]

# The key points, each appearing on its beat of the timeline: the
# introduction's, then the animation's.
POINTS = [(beat(name, 0.0, earliest=0.0), text) for name, text in INTRO_POINTS] + [
    (rapidity.FIRST_TILT_START, r"Speed: the worldline's slope, $v$"),
    (TILTING_START, "Tilting: a shear, or a hyperbolic rotation"),
    (rapidity.TIME_LEG_START, r"${\color{time}\textrm{Blue}}$: the time up to the unit curve"),
    (rapidity.DISTANCE_LEG_START, r"${\color{space}\textrm{Red}}$: the distance across"),
    (COSH_START, r"$\cosh\eta$, $\sinh\eta$: the cosine and sine of the hyperbola"),
    (IDENTITY_START, r"$\cosh^2\eta - \sinh^2\eta = 1$, as $\cos^2 + \sin^2 = 1$"),
    (rapidity.SPEED_START, r"$v$ = red over blue"),
    (rapidity.RAPIDITY_START, r"Purple: Galilean velocity, Minkowski rapidity $\eta$"),
    (TICKS_START, "Each purple tick: another 0.5"),
    (DRIFT_START, "On the hyperbola, the ticks drift apart: equal steps"),
    (rapidity.SECOND_TILT_START, r"$\eta$ grows without limit; Minkowski $v$ stays below 1"),
    (NATURAL_START, "Rapidity: the Galilean velocity of Minkowski spacetime"),
]

# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   As you have seen in previous slides, hyperbolas are [front and center].
#   A [Lorentz transformation] slides events along hyperbolas:
#   it is a hyperbolic rotation,
#   by analogy with a rotation in Euclidean space:
#   the formulas for the [unit circle] and the unit hyperbola
#   [differ only] by a sign.
#   This series emphasized first the analogy with shearing, because
#   a hyperbolic rotation is essentially a [double shear].
#   The Euclidean rotation, shearing, and hyperbolic rotation
#   have all in common a length along their unit curve:
#   the [angle for] the Euclidean rotation,
#   the [velocity for] shearing, and the new concept of
#   [rapidity for] the hyperbolic rotation, which we present now.
#   And each of them simply adds up
#   when we chain two transformations.
#   .
#   [Here is an observer], in green, at rest, in both spacetimes:
#   Galilean on top, Minkowski below.
#   .
#   [Let's tilt] its worldline: the observer now moves.
#   In Galilean spacetime, [tilting is] a shear;
#   in Minkowski spacetime, a hyperbolic rotation.
#   Its speed is the slope of its worldline, v.
#   .
#   Each worldline [crosses] a unit curve,
#   one unit of time from the origin:
#   a straight line in Galilean spacetime,
#   the hyperbola in Minkowski spacetime.
#   [The blue leg] is the time up to that event:
#   always one on the line, more than one on the hyperbola.
#   .
#   [The red leg] is the distance across.
#   On the hyperbola, the two legs are the [hyperbolic cosine]
#   and the hyperbolic sine of the rapidity, written with an 'h':
#   they play the roles of the cosine and the sine on a circle.
#   And like them, they obey the hyperbola's formula:
#   the hyperbolic cosine [squared minus] the hyperbolic sine squared
#   is one, where the circle has the cosine squared plus the sine squared.
#   .
#   [Divide the red] leg by the blue one: that is the speed, v.
#   In Galilean spacetime, the blue leg is one,
#   so the speed is the red leg itself.
#   .
#   [Now the purple] length along each unit curve,
#   from the time axis to the worldline.
#   Along the line, it is the velocity.
#   Along the hyperbola, it is the rapidity, eta.
#   Both measure one here.
#   Each [purple tick] marks another half unit:
#   of velocity along the line, of rapidity along the hyperbola.
#   On the hyperbola, the ticks [drift apart] on screen,
#   yet each step measures the same half unit.
#   .
#   [Let's tilt further], until both purple lengths measure two.
#   The Galilean speed doubles, to two, and grows without limit.
#   The Minkowski speed only reaches zero point nine six:
#   it saturates below the speed of light.
#   But the rapidity keeps growing, without limit,
#   just like the Galilean velocity.
#   .
#   [That is why] the rapidity is the counterpart
#   of the Galilean velocity in Minkowski spacetime.
#   As we will see, rapidities simply add up,
#   just as Galilean velocities do.
#   With the rapidity, the Lorentz transformation
#   [takes the form] of a rotation,
#   with the hyperbolic versions of cos and sin.
#   And as we will see, rapidities simply add up,
#   just as Galilean velocities do.
#   .
#
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid "eta", which the transcription may
# spell differently.
CUES = {
    "hyperbolas": "front and center",
    "lorentz": "lorentz transformation",
    "circle": "unit circle",
    "sign": "differ only",
    "double_shear": "double shear",
    "angles": "angle for",
    "velocities": "velocity for",
    "rapidities": "rapidity for",
    "a": "here is an observer",
    "first_tilt": "let's tilt",
    "tilting": "tilting is",
    "unit_curve": "crosses",
    "time_leg": "the blue leg",
    "distance_leg": "the red leg",
    "cosh": "hyperbolic cosine",
    "identity": "squared minus",
    "speed": "divide the red",
    "rapidity": "now the purple",
    "ticks": "purple tick",
    "drift": "drift apart",
    "second_tilt": "tilt further",
    "natural": "that is why",
    "matrix": "takes the form",
}


# The two diagrams, stacked in the diagram's square: the Galilean one, the
# familiar reference, on top, the Minkowski one below, both as wide as the
# square and as tall as their views' proportions ask, with the same x range,
# so their time axes line up and their purple lengths sit one above the
# other. The gap between them takes what height is left. Each is framed,
# with the insets' thin border, to set the two spacetimes apart.


def main() -> None:
    layout = StandardLayout(HEADLINE)
    left, top = layout.diagram_pos
    width = layout.diagram_size
    galilean_height = round(width * galilean.FRAME_HEIGHT / galilean.FRAME_WIDTH)
    minkowski_height = round(width * rapidity.FRAME_HEIGHT / rapidity.FRAME_WIDTH)
    minkowski_top = top + layout.diagram_size - minkowski_height
    with AnimationRenderer(
        ANIMATION_NAME,
        title="Rapidity",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(x_range=galilean.X_RANGE, t_range=galilean.T_RANGE, pos=(left, top), size=(width, galilean_height), border_color=INSET_BORDER_COLOR)
        animation.add_diagram(x_range=rapidity.X_RANGE, t_range=rapidity.T_RANGE, pos=(left, minkowski_top), size=(width, minkowski_height), border_color=INSET_BORDER_COLOR)
        galilean_scene = galilean.build_scene()
        scene = rapidity.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(
                galilean.update_scene(galilean_scene, seconds),
                rapidity.update_scene(scene, seconds),
                slide_labels=band_labels + layout.key_points(POINTS, seconds),
                slide_pictures=layout.headline_pictures(seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
