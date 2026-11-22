"""Slide 3.04: the Lorentz factor gamma(v), the scale that makes the double shear reversible, derived step by step.

Slides 3.02 and 3.03 found the double shear's two problems: it scales, and
it is not reversible. This slide fixes both at once, searching for a scale
factor gamma(v), called the Lorentz factor. Rescale the double shear T(v) by
gamma(v); B sees A move at -v, so the way back is the same rule at -v; and
the transformation must be reversible, the round trip changing nothing:

    gamma(-v) T(-v) gamma(v) T(v) = I.

Gathering the scale factors, and multiplying out T(-v) T(v) = (1 - v^2) I,
gives gamma(v) gamma(-v) (1 - v^2) = 1. With no preferred direction,
gamma(-v) = gamma(v), so gamma(v)^2 = 1 / (1 - v^2), and
gamma(v) = sqrt(1 / (1 - v^2)).

Chapter 3, slide 4 of the video, after the prototype's slide 26. It shows
no diagram: the series' standard layout (see
``discover_spacetime.slides.StandardLayout``) puts the derivation in the
diagram's place, built step by step, and keeps the key points in their
column on the right: first what is sought, and its name; then one
commenting each step as it appears, naming its equations' numbers. The navy
band holds the title, "The Lorentz factor", and the chapters, Minkowski
spacetime current.

The derivation runs in two parts, so its eleven steps fit the slide's
height: setting up -- the double shear, B's rule, the way back, there and
back, which must be the identity; then, the setting up faded, solving --
from that identity down to gamma(v). All its math is time first, as in the
rest of the chapter, with c = 1.
"""

from __future__ import annotations

from pathlib import Path

from spacetime_lab import FADE_SECONDS, AnimationRenderer, Keyframes, frame_count, smoothstep
from discover_spacetime import references
from spacetime_lab.narration import beat, ending
from discover_spacetime.slides import GOLD, NAVY, SLIDE_BACKGROUND, StandardLayout, chapter_band, reference_footer

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30

CHAPTER = 3
TITLE = "The Lorentz factor"

# The pieces of the derivation's math, time first.
# A's and B's coordinates of an event, as vectors, named once, on the first
# line, then written short.
A_COORDINATES = r"\begin{bmatrix} t_A \\ x_A \end{bmatrix}"
B_COORDINATES = r"\begin{bmatrix} t_B \\ x_B \end{bmatrix}"
A = r"\vec{a}"
B = r"\vec{b}"
T_PLUS = r"\begin{bmatrix} 1 & -v \\ -v & 1 \end{bmatrix}"
T_MINUS = r"\begin{bmatrix} 1 & v \\ v & 1 \end{bmatrix}"
ROUND_TRIP = r"\gamma(-v)\,T(-v)\;\gamma(v)\,T(v)"
# The slot for an equation's number, on its left, so the equations line up.
NUMBER_WIDTH = "2.6em"

# The timeline, in seconds, following the narration: two key points say what
# is sought, and its name; then each step of the setting up appears on its
# beat, its key point with it, and is followed by a pause for it. After the
# setting up, its steps fade while the solving starts, in their place, from
# the identity reversibility gives. The calculation, (6) to (8), appears in a
# quick cascade, to be read at leisure, (7) waiting for the narration's word
# on it; then the symmetry, the square and the factor each on their beat.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the slide ends a moment
# after the voice.
SEARCH_START = beat("search", 0.5, earliest=0.0)
NAME_START = beat("name", SEARCH_START + FADE_SECONDS + 4.0, earliest=SEARCH_START + FADE_SECONDS)
DOUBLE_SHEAR_START = beat("double_shear", NAME_START + FADE_SECONDS + 4.0, earliest=NAME_START + FADE_SECONDS)
RESCALE_START = beat("rescale", DOUBLE_SHEAR_START + FADE_SECONDS + 6.0, earliest=DOUBLE_SHEAR_START + FADE_SECONDS)
WAY_BACK_START = beat("way_back", RESCALE_START + FADE_SECONDS + 7.0, earliest=RESCALE_START + FADE_SECONDS)
REVERSIBLE_START = beat("reversible", WAY_BACK_START + FADE_SECONDS + 7.0, earliest=WAY_BACK_START + FADE_SECONDS)
IDENTITY_START = beat("identity", REVERSIBLE_START + FADE_SECONDS + 4.0, earliest=REVERSIBLE_START + FADE_SECONDS)
SOLVING_START = beat("calculation", IDENTITY_START + FADE_SECONDS + 5.0, earliest=IDENTITY_START + FADE_SECONDS)
GATHER_START = SOLVING_START + FADE_SECONDS + 2.0
PRODUCT_START = beat("product", GATHER_START + FADE_SECONDS + 2.0, earliest=GATHER_START + FADE_SECONDS)
COMBINED_START = PRODUCT_START + FADE_SECONDS + 3.0
SYMMETRY_START = beat("symmetry", COMBINED_START + FADE_SECONDS + 5.0, earliest=COMBINED_START + FADE_SECONDS)
SQUARE_START = beat("square", SYMMETRY_START + FADE_SECONDS + 6.0, earliest=SYMMETRY_START + FADE_SECONDS)
FACTOR_START = beat("factor", SQUARE_START + FADE_SECONDS + 4.0, earliest=SQUARE_START + FADE_SECONDS)
END = ending(FACTOR_START + FADE_SECONDS + 8.0, earliest=FACTOR_START + FADE_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)



def badge(number: int) -> str:
    """Return a step's number as a badge: a white bold digit on the band's navy, unmistakable for math, in the derivation and in the key points alike; every badge as wide, two digits included, with room around its digits."""
    navy = ",".join(str(component) for component in NAVY)
    # The digits at 85% of the text's size, relative to it, as the slide sets
    # its own; the box just around them.
    smaller = r"\fontsize{\dimexpr 0.85\fontdimen6\font\relax}{0pt}\selectfont"
    digits = rf"\rule[-0.15em]{{0pt}}{{0.95em}}{smaller}$\color{{white}}\mathbf{{{number}}}$"
    return rf"{{\setlength{{\fboxsep}}{{1pt}}\colorbox[RGB]{{{navy}}}{{\makebox[1.25em][c]{{{digits}}}}}}}"


def numbered(number: int | None, text: str) -> str:
    """Return ``text``, a step of the derivation, with its number's badge on its left, in a slot of NUMBER_WIDTH, or the slot empty for a step's second line."""
    label = badge(number) if number is not None else ""
    return rf"\makebox[{NUMBER_WIDTH}][l]{{{label}}}" + text


def highlighted(math: str) -> str:
    """Return ``math``, the derivation's result, in navy on the band's gold, the current chapter's, with room around it and no frame."""
    navy = ",".join(str(component) for component in NAVY)
    gold = ",".join(str(component) for component in GOLD)
    return rf"{{\setlength{{\fboxsep}}{{6pt}}\colorbox[RGB]{{{gold}}}{{$\color[RGB]{{{navy}}}{math}$}}}}"


# Setting up: the double shear, B's rule, the way back, the round trip, and
# the identity reversibility makes it; each step set apart from the one before (see
# ``Stack``), the product's second line kept with its first.
SETTING_UP = [
    (DOUBLE_SHEAR_START, numbered(1, r"$T(v) = " + T_PLUS + r",\quad \vec{a} = " + A_COORDINATES + r",\quad \vec{b} = " + B_COORDINATES + "$")),
    (RESCALE_START, numbered(2, "$" + B + r" = \gamma(v)\,T(v)\," + A + "$"), True),
    (WAY_BACK_START, numbered(3, "$" + A + r" = \gamma(-v)\,T(-v)\," + B + "$"), True),
    (REVERSIBLE_START, numbered(4, "$" + A + " = " + ROUND_TRIP + r"\," + A + "$"), True),
    (IDENTITY_START, numbered(5, "$" + ROUND_TRIP + " = I$"), True),
]
# The setting up fades as the solving starts.
SETTING_UP_OPACITY = Keyframes(1.0).hold(SOLVING_START).to(0.0, FADE_SECONDS, ease=smoothstep)

# Solving: from the identity, (5) again, in the setting up's place, down to
# gamma(v).
SOLVING = [
    (SOLVING_START, numbered(5, "$" + ROUND_TRIP + " = I$")),
    (GATHER_START, numbered(6, r"$\gamma(v)\,\gamma(-v)\;T(-v)\,T(v) = I$"), True),
    (PRODUCT_START, numbered(7, r"$T(-v)\,T(v) = " + T_MINUS + T_PLUS + "$"), True),
    (PRODUCT_START, numbered(None, r"$\phantom{T(-v)\,T(v)} = \begin{bmatrix} 1 - v^2 & 0 \\ 0 & 1 - v^2 \end{bmatrix} = (1 - v^2)\,I$")),
    (COMBINED_START, numbered(8, r"$\gamma(v)\,\gamma(-v)\,(1 - v^2)\,I = I$"), True),
    (SYMMETRY_START, numbered(9, r"Impose $\gamma(v) = \gamma(-v)$"), True),
    (SQUARE_START, numbered(10, r"$\gamma(v)^2 = \dfrac{1}{1 - v^2}$"), True),
    (FACTOR_START, numbered(11, highlighted(r"\gamma(v) = \sqrt{\dfrac{1}{1 - v^2}}")), True),
]



# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   On the last slide, the double shear was only one scaling factor off.
#   [So we search] for that factor: we call it gamma of v.
#   .
#   [It is known as] the Lorentz factor.
#   .
#   [Here is the double] shear again, T of v.
#   The vector a holds the coordinates of an event for A,
#   and the vector b, the coordinates of the same event for B.
#   .
#   [Now we rescale] it by gamma of v:
#   this is the rule that turns a into b.
#   .
#   [Seen from] the point of view of B, A moves at minus v:
#   so the way back is the same rule, at minus v.
#   .
#   And the transformation [must be reversible]:
#   going to the point of view of B and back must change nothing.
#   .
#   In other words, the product of the two rules
#   [must be the identity].
#   .
#   [Here is the calculation].
#   You don't need to follow every detail:
#   you can read it later, at your own pace.
#   .
#   [Notice one thing]: applied both ways,
#   the double shear shrinks everything by one minus v squared.
#   That is the shrinking we saw on the last two slides.
#   .
#   [Now comes the key] step.
#   We assume that gamma of minus v equals gamma of v:
#   moving left or right at the same speed scales the same way.
#   There is no preferred direction.
#   This fits the experiment of Michelson and Morley:
#   light showed no preferred direction either.
#   .
#   [If we accept] this assumption,
#   gamma of v squared is one over one minus v squared,
#   .
#   and we immediately get [the Lorentz factor]:
#   gamma of v is the square root of one over one minus v squared.
#   It is the correct solution:
#   the scale that makes the double shear reversible.
#   .
#   Let's retry the double shear, rescaled by gamma.
#   .
#
# The narration's cues: for each of the derivation's beats, the phrase at
# whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid the observers' names, such as "B",
# often heard as "p", "gamma", which the transcription may spell
# differently, and "shear", which it may hear as "sheer".
CUES = {
    "search": "so we search",
    "name": "it is known as",
    "double_shear": "here is the double",
    "rescale": "now we rescale",
    "way_back": "seen from",
    "reversible": "must be reversible",
    "identity": "must be the identity",
    "calculation": "here is the calculation",
    "product": "notice one thing",
    "symmetry": "now comes the key",
    "square": "if we accept",
    "factor": "the lorentz factor",
}

# The key points, in their column, each commenting its step as it appears,
# and naming its equations' numbers, which stay on screen after the point
# turns grey or scrolls away; the calculation, (6) to (8), has one, to be
# read at leisure.
POINTS = [
    (SEARCH_START, r"We search for a scale factor $\gamma(v)$"),
    (NAME_START, r"It is called the Lorentz factor$^{1}$"),
    (DOUBLE_SHEAR_START, badge(1) + r" The double shear, $T(v)$"),
    (RESCALE_START, badge(2) + r" Rescale it by $\gamma(v)$"),
    (WAY_BACK_START, badge(3) + r" B sees A at $-v$, by the same rule"),
    (REVERSIBLE_START, badge(4) + " It must be reversible: substitute " + badge(2) + " into " + badge(3)),
    (IDENTITY_START, badge(5) + " The round trip is the identity"),
    (SOLVING_START, badge(6) + r"\,–\," + badge(8) + r" The calculation: $T(-v)\,T(v) = (1 - v^2)\,I$"),
    (SYMMETRY_START, badge(9) + r" No preferred direction$^{2}$: $\gamma(-v) = \gamma(v)$"),
    (FACTOR_START, badge(10) + r"\," + badge(11) + " The Lorentz factor: the correct scale"),
]

# The works the narration names, at the slide's bottom, each group with the
# key point that refers to it.
REFERENCES = [
    (NAME_START, [references.LORENTZ_1904]),
    (SYMMETRY_START, [references.MICHELSON_MORLEY_1887]),
]


def main() -> None:
    layout = StandardLayout()
    setting_up = layout.diagram_stack(SETTING_UP)
    solving = layout.diagram_stack(SOLVING)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="The Lorentz Factor",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            animation.render(
                slide_labels=band_labels + layout.key_points(POINTS, seconds) + reference_footer(REFERENCES, seconds),
                slide_pictures=setting_up.pictures(seconds, SETTING_UP_OPACITY.at(seconds)) + solving.pictures(seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
