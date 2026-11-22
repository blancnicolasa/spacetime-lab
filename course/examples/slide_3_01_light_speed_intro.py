"""Slide 3.01: light's speed is the same for every observer, which the Galilean shear cannot keep.

The bridge from Galilean to Minkowski spacetime. Maxwell's equations give
light one fixed speed, c; the Michelson-Morley experiment found it the same
in every direction. So the light cone must look the same to every observer.
Sheared as in Galilean spacetime, it cannot: in B's view C outruns light,
in C's view B does. A generation of physicists -- Lorentz, Poincaré,
Einstein, Minkowski -- took the puzzle on. How can one speed be a limit
for every observer? At rest, the light cone splits the observer's axes in
the middle; a moving observer needs that too, so its line of simultaneity
must tilt as much as its worldline. That tilt is a Galilean shear along
the time axis; with both shears, neither line crosses the light ray, and
light stays put: the double shear, the natural transformation to try.

Chapter 3, slide 1 of the video. The slide frames ``light_speed_intro_1``,
played as it is, in the series' standard layout (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title,
"The speed of light", and the chapters, Minkowski spacetime current; the
diagram on the left; and on the right, as the headline, light's speed, the
same for every observer, from the light cone on; and below it the key
points of the narration, bulleted, each appearing on its beat:

1. Maxwell: light moves at one fixed speed, c;
2. Michelson-Morley: the same c in every direction;
3. a light-year: how far light goes in a year;
4. time in years: light goes one light-year per year -- as the axes'
   names pulse;
5. so c = 1, which the rest of the video leaves out of its formulas:
   light runs at 45°, the light cone -- as it appears;
6. B moves at 0.6c, C at -0.6c -- as they appear;
7. shear to B's view: C outruns light -- as the view swings;
8. shear to C's view: now B does;
9. shearing can't keep c the same for all;
10. Lorentz, Poincaré, Einstein, Minkowski took it on;
11. one speed must be a limit for every observer;
12. at rest, light splits the observer's axes in the middle -- as A's
    line of simultaneity and angles appear;
13. a moving observer needs light in the middle too -- as B's and C's
    appear, unequal;
14. tilt simultaneity as much as the worldline -- as the lines of
    simultaneity tilt;
15. the light cone now bisects B's axes too -- as B's angles become
    equal, C faded since the question;
16. tilting simultaneity is a Galilean shear along time -- as the lines
    of simultaneity pulse;
17. with both shears, neither line crosses the light ray -- as the
    worldlines pulse with them;
18. nothing leans: simultaneity differs between observers;
19. swung again: everyone stays inside the light cone -- as the view
    swings again.

To close, the headline states the way out: simultaneity must tilt with the
observer.
"""

from __future__ import annotations

from pathlib import Path

import light_speed_intro_1 as light

from spacetime_lab import FADE_SECONDS, AnimationRenderer
from discover_spacetime import references
from spacetime_lab.narration import beat
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band, reference_footer

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = light.FRAME_RATE
FRAME_COUNT = light.FRAME_COUNT

CHAPTER = 3
TITLE = "The speed of light"

# Key points the narration explains on their own cues, as the history opens
# and as the view swings on; and those whose animation step must wait, on
# their cue's own time (a beat read without its earliest). Without
# narration, as the animation has them.
MAXWELL_START = beat("maxwell", light.DIAGRAM_START + FADE_SECONDS + 1.0, earliest=light.DIAGRAM_START)
MICHELSON_START = beat("michelson", light.DIAGRAM_START + FADE_SECONDS + 5.0, earliest=MAXWELL_START)
C_VIEW_POINT = beat("c_view", light.C_VIEW_START)
VERDICT_POINT = beat("verdict", light.VERDICT_START)
MEANING_START = beat("meaning", light.BOTH_START + FADE_SECONDS + 5.0, earliest=light.BOTH_START + FADE_SECONDS)
TILTED_POINT = beat("tilted", light.TILTED_START)
ENDING_POINT = beat("ending", light.ENDING_START)

# The headline: light's speed, the same for every observer, from the light
# cone on; and, to close, the way out.
HEADLINE = [
    (light.CONE_START, r"\textbf{Light moves at $c$ for every observer}"),
    (ENDING_POINT, r"\textbf{Simultaneity must tilt with the observer}"),
]

# The key points, each appearing on its beat of the animation's timeline.
POINTS = [
    (MAXWELL_START, r"Maxwell$^{1}$: light moves at one fixed speed, $c$"),
    (MICHELSON_START, r"Michelson--Morley$^{2}$: the same $c$ in every direction"),
    (light.LIGHT_YEAR_START, "A light-year: how far light goes in a year"),
    (light.CT_START, "Time in years: light goes one light-year per year"),
    (light.CONE_START, r"So $c = 1$: light runs at 45°, the light cone"),
    (light.OBSERVERS_START, r"B moves at $0.6c$, C at $-0.6c$"),
    (light.GALILEAN_START, "Shear to B's view: C outruns light"),
    (C_VIEW_POINT, "Shear to C's view: now B does"),
    (VERDICT_POINT, r"Shearing can't keep $c$ the same for all"),
    (light.PHYSICISTS_START, r"Lorentz$^{3}$, Poincaré$^{4}$, Einstein$^{5}$, Minkowski$^{6}$ took it on"),
    (light.QUESTION_START, "One speed must be a limit for every observer"),
    (light.REST_START, "At rest, light splits the observer's axes in the middle"),
    (light.LIMIT_START, "A moving observer needs light in the middle too"),
    (light.TILT_START, "Tilt simultaneity as much as the worldline"),
    (light.BISECT_START, "The light cone now bisects B's axes too"),
    (light.SHEAR_START, "Tilting simultaneity is a Galilean shear along time"),
    (light.BOTH_START, "With both shears, neither line crosses the light ray"),
    (MEANING_START, "Nothing leans: simultaneity differs between observers"),
    (TILTED_POINT, "Swung again: everyone stays inside the light cone"),
]

# The works the narration names, at the slide's bottom, each group with the
# key point that refers to it.
REFERENCES = [
    (MAXWELL_START, [references.MAXWELL_1865]),
    (MICHELSON_START, [references.MICHELSON_MORLEY_1887]),
    (light.PHYSICISTS_START, [references.LORENTZ_1904, references.POINCARE_1905, references.EINSTEIN_1905, references.MINKOWSKI_1909]),
]

# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   [Maxwell], who developed the theory of electromagnetism,
#   derived the speed of light from his equations:
#   three hundred thousand kilometers per second,
#   without saying relative to whom.
#   We denote this speed c.
#   .
#   [Then Michelson] and Morley famously ran
#   a precise experiment, comparing the speed of light
#   in different directions as the Earth moves,
#   and always found the same c.
#   .
#   Let's model the situation in a spacetime diagram.
#   [The space axis] measures distances in light-years:
#   a light-year is how far light travels in one year.
#   .
#   And let's [measure time] in years.
#   .
#   [So c equals] one: light runs at forty-five degrees,
#   to the right and to the left.
#   Together, these rays form the light cone.
#   From now on, we leave c out of our formulas.
#   .
#   [Here come] three observers, crossing the origin:
#   A at rest, in gold;
#   B moving right at six tenths of the speed of light, in purple;
#   and C, in green, moving as fast in the opposite direction.
#   .
#   [First, let's swing] to the point of view of B,
#   with a Galilean shear.
#   B stands upright,
#   but C now moves faster than light: it crosses the light cone.
#   .
#   [Now to the point] of view of C:
#   this time, B outruns light.
#   .
#   [So the Galilean] shear cannot keep
#   the speed of light the same for every observer.
#   .
#   [This puzzle] occupied a generation of physicists:
#   Lorentz, Poincaré, Einstein and Minkowski.
#   .
#   [How can one speed] be a limit for every observer?
#   .
#   [Look at the observer] at rest:
#   the light cone splits the angle
#   between its worldline and its line of simultaneity in the middle,
#   forty-five degrees on each side.
#   Every slower motion lies on the side of the worldline:
#   light marks the limit.
#   .
#   [For a moving observer], light must sit in the middle too,
#   or it would not be the limit in its own view.
#   But the Galilean shear tilts only the worldline:
#   the light cone no longer splits the angle in the middle.
#   .
#   Their answer, [in geometric terms]:
#   tilt the lines of simultaneity too,
#   as much as the worldlines. Said simply:
#   tilt both the t and x axes of B.
#   .
#   [Look at the angles]:
#   the light cone splits the axes of B
#   into two equal angles again.
#   .
#   [Tilting simultaneity] is a Galilean shear too, along the time axis:
#   the shear we know, with time and space swapped.
#   .
#   [Together, the two shears] lean the worldline and the line of simultaneity
#   toward the light ray, by the same amount, one from each side.
#   Neither crosses it, and the light rays stay put.
#   .
#   [Now this] doesn't mean that the floor is tilted,
#   or that the observers are leaning.
#   The floor stays horizontal,
#   and the observers stand upright.
#   This simply means that the same events on the floor
#   may not be simultaneous for every observer.
#   .
#   Let's [swing again]: to the point of view of B, then of C.
#   Everyone stays inside the light cone,
#   and light keeps its speed for every observer.
#   .
#   [So simultaneity] must tilt with the observer,
#   and the natural transformation to try combines the two shears:
#   the double shear.
#   .
#
# The narration's cues: for each of the animation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid the observers' names, such as "B",
# often heard as "p", numbers, which the transcription may write as digits,
# "shear", which it may hear as "sheer", and "light-year", which it may
# split or join.
CUES = {
    "maxwell": "maxwell",
    "michelson": "then michelson",
    "light_year": "the space axis",
    "ct": "measure time",
    "cone": "so c equals",
    "observers": "here come",
    "galilean": "first let's swing",
    "c_view": "now to the point",
    "verdict": "so the galilean",
    "physicists": "this puzzle",
    "question": "how can one speed",
    "rest": "look at the observer",
    "limit": "for a moving observer",
    "tilt": "in geometric terms",
    "bisect": "look at the angles",
    "shear": "tilting simultaneity",
    "both": "together the two",
    "meaning": "now this",
    "tilted": "swing again",
    "ending": "so simultaneity",
}


def main() -> None:
    layout = StandardLayout(HEADLINE, references=REFERENCES)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="The Speed of Light",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        animation.add_diagram(x_range=light.X_RANGE, t_range=light.T_RANGE, pos=layout.diagram_pos, size=(layout.diagram_size,) * 2)
        scene = light.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(
                light.update_scene(scene, seconds),
                slide_labels=band_labels + layout.key_points(POINTS, seconds) + reference_footer(REFERENCES, seconds),
                slide_pictures=layout.headline_pictures(seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
