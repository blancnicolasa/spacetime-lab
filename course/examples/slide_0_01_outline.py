"""Slide 0.01: the outline, the four chapters of the series, one after another.

After the cover, the outline welcomes the viewer and lays out the journey:
the navy band with the title, "Outline", and the chapters, none current
yet, the introduction next; from the start, one row per chapter, all
dimmed while the narration names the series, each brightening as the
narration reaches it: a navy badge with the chapter's number, the
chapter's name in bold with its length in minutes at the row's right, and
a one-line teaser in grey; above the rows, at the top left, a quotation
from the preface of Einstein's popular book on relativity, the series'
promise, its citation in the footer. The lengths are added up from the recordings, so they follow
every new take; a chapter not yet recorded shows 0 min. To close, as the narration starts the
journey, the later chapters dim and the introduction stays, leading into
slide 1.01.

The teasers state what each chapter looks at, in words the viewer already
has, and leave its concepts to the chapter itself (see the series' rule:
nothing is named ahead of the chapter that introduces it); the chapters'
names are on every slide's band anyway.
"""

from __future__ import annotations

from pathlib import Path

from spacetime_lab import FADE_SECONDS, AnimationRenderer, fade_in, frame_count
from discover_spacetime import references
from discover_spacetime.narration import slide_seconds
from spacetime_lab.animation import DIMMED_OPACITY, Keyframes, smoothstep
from spacetime_lab.geometry import Label, Picture, Rectangle
from spacetime_lab.latex_text import display
from spacetime_lab.narration import beat, ending
from discover_spacetime.slides import BAND_HEIGHT, CHAPTERS, INK, MARGIN, MUTED, NAVY, SLIDE_BACKGROUND, SLIDE_WIDTH, chapter_band, reference_footer

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30

CHAPTER = 0
TITLE = "Outline"

# Each chapter's teaser, in the band's order.
TEASERS = [
    "Velocity on the diagrams we know from school",
    "Newton's space and time, studied with the tools of relativity",
    "Discover special relativity, and why the twin who accelerates comes back younger",
    "Einstein's gravity: why Newton was accelerating in spacetime and the falling apple was not",
]

# The quotation, from the preface of Einstein's popular book, in Lawson's
# translation, and its attribution, numbered for the footer's citation.
QUOTE = (
    r"\textit{``The work presumes a standard of education corresponding to that of a university"
    r" matriculation examination.''}"
)
ATTRIBUTION = r"--- Albert Einstein, on his book on relativity$^{1}$"
QUOTE_SIZE = 30
QUOTE_WIDTH = 1560
QUOTE_TOP = BAND_HEIGHT + 45
ATTRIBUTION_GAP = 56

# The rows, in pixels: a navy badge with the number, the name, and the
# teaser below it, from ROWS_LEFT, ROW_SPACING apart, below the quotation.
ROWS_LEFT = MARGIN + 120
ROWS_TOP = BAND_HEIGHT + 215
ROW_SPACING = 175
BADGE_SIZE = 76
NUMBER_SIZE = 44
NAME_SIZE = 46
TEASER_SIZE = 32
TEXT_LEFT = ROWS_LEFT + BADGE_SIZE + 40
TEASER_GAP = 62
# Where each chapter's length ends, right-aligned, on its name's line.
LENGTH_RIGHT = SLIDE_WIDTH - MARGIN
LENGTH_SIZE = 32

def chapter_minutes(chapter: int) -> int:
    """Return chapter ``chapter``'s length in whole minutes: the narration of each of its slides, each held after the voice, as the narrated videos are (see ``discover_spacetime.narration``); 0 before any recording."""
    seconds = sum(length for slide, length in slide_seconds().items() if slide.startswith(f"slide_{chapter}_"))
    return round(seconds / 60)


# Typeset by LaTeX, the number in math, so the label can align right.
LENGTHS = [f"${chapter_minutes(chapter)}$ min" for chapter in range(1, len(CHAPTERS) + 1)]

# The timeline, in seconds, following the narration: the rows fade in,
# dimmed; the quotation fades in, with its citation; then each chapter's
# row brightens on its cue; then the later chapters dim again, the
# introduction ahead.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the row before it has faded in; and the slide ends a
# moment after the voice.
ROW_PAUSE_SECONDS = 3.0
# The rows show from the start, dimmed, so the outline is there at once.
ROWS_START = 0.5
QUOTE_START = beat("quote", ROWS_START + FADE_SECONDS + 5.0, earliest=ROWS_START + FADE_SECONDS)
ROW_STARTS = [beat("introduction", QUOTE_START + FADE_SECONDS + 5.0, earliest=QUOTE_START + FADE_SECONDS)]
for row_name in ("galilean", "minkowski", "schwarzschild"):
    ROW_STARTS.append(beat(row_name, ROW_STARTS[-1] + FADE_SECONDS + ROW_PAUSE_SECONDS, earliest=ROW_STARTS[-1] + FADE_SECONDS))
START_START = beat("start", ROW_STARTS[-1] + FADE_SECONDS + ROW_PAUSE_SECONDS, earliest=ROW_STARTS[-1] + FADE_SECONDS)
END = ending(START_START + FADE_SECONDS + 3.0, earliest=START_START + FADE_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)

ROWS_OPACITY = fade_in(ROWS_START)
QUOTE_OPACITY = fade_in(QUOTE_START)
# Each row's brightness: dimmed, full on its cue; the later chapters dim
# again as the journey starts, the introduction stays.
ROW_BRIGHTNESS = [
    Keyframes(DIMMED_OPACITY).hold(start).to(1.0, FADE_SECONDS, ease=smoothstep)
    for start in ROW_STARTS[:1]
] + [
    Keyframes(DIMMED_OPACITY).hold(start).to(1.0, FADE_SECONDS, ease=smoothstep)
    .hold(START_START - start - FADE_SECONDS).to(DIMMED_OPACITY, FADE_SECONDS, ease=smoothstep)
    for start in ROW_STARTS[1:]
]
# The quotation's citation, at the slide's bottom, with it.
REFERENCES = [(QUOTE_START, [references.EINSTEIN_1917])]
# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#   .
#   Discover Spacetime in one plus one dimensions:
#   one dimension of space, and one of time.
#   Accurate, animated diagrams reveal its profound concepts.
#   .
#   [This series] presumes no more than an education level of a university
#   matriculation examination.
#   The focus is on seeing the concepts accurately, and on the physics,
#   not on the algebra. The math is there, as geometry.
#   And we build spacetime first on Newton's physics,
#   where it is easier to see.
#   .
#   The course has four chapters.
#   .
#   [We start with] an introduction:
#   velocity, on the diagrams we know from school.
#   .
#   [Then Galilean] spacetime:
#   Newton's space and time, studied with the tools of relativity.
#   .
#   [Then Minkowski] spacetime:
#   discover special relativity,
#   and why the twin who accelerates comes back younger.
#   .
#   [And finally], Schwarzschild spacetime:
#   Einstein's gravity, and why Newton, sitting under his tree,
#   was accelerating in spacetime, and the falling apple was not.
#   .
#   [Let's start] with the introduction.
#   .
#
# The narration's cues: for each of the slide's beats, the phrase at whose
# first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``).
CUES = {
    "quote": "this series",
    "introduction": "we start with",
    "galilean": "then galilean",
    "minkowski": "then minkowski",
    "schwarzschild": "and finally",
    "start": "let's start",
}


def quotation(seconds: float) -> list[Picture]:
    """Return the quotation and its attribution at ``seconds``, at the top left, faded in on their beat."""
    opacity = QUOTE_OPACITY.at(seconds)
    if opacity <= 0.0:
        return []
    return [
        display(QUOTE, ROWS_LEFT, QUOTE_TOP, QUOTE_SIZE, INK, opacity, width=QUOTE_WIDTH),
        display(ATTRIBUTION, ROWS_LEFT, QUOTE_TOP + ATTRIBUTION_GAP, QUOTE_SIZE - 4, MUTED, opacity),
    ]


def rows(seconds: float) -> tuple[list[Label], list[Rectangle]]:
    """Return the chapters' rows at ``seconds``: each one's badge, number, name, length and teaser, shown dimmed from the start, full on its beat, the later ones dimmed again at the end."""
    labels, shapes = [], []
    for index, (name, teaser, length) in enumerate(zip(CHAPTERS, TEASERS, LENGTHS)):
        opacity = ROWS_OPACITY.at(seconds) * ROW_BRIGHTNESS[index].at(seconds)
        if opacity <= 0.0:
            continue
        top = ROWS_TOP + index * ROW_SPACING
        shapes.append(Rectangle(ROWS_LEFT, top, BADGE_SIZE, BADGE_SIZE, fill=NAVY, rounding=8, opacity=opacity))
        labels += [
            Label(ROWS_LEFT + BADGE_SIZE / 2 - NUMBER_SIZE * 0.29, top + (BADGE_SIZE - NUMBER_SIZE) / 2 - 3, str(index + 1), text_size=NUMBER_SIZE, color=[255, 255, 255], bold=True, opacity=opacity),
            Label(TEXT_LEFT, top - 4, name, text_size=NAME_SIZE, color=INK, bold=True, opacity=opacity),
            Label(TEXT_LEFT, top + TEASER_GAP - 4, teaser, text_size=TEASER_SIZE, color=MUTED, opacity=opacity),
            Label(LENGTH_RIGHT, top + 6, length, text_size=LENGTH_SIZE, color=MUTED, opacity=opacity, align_right=True),
        ]
    return labels, shapes


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        title="Outline",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            row_labels, row_shapes = rows(seconds)
            animation.render(
                slide_labels=band_labels + row_labels + reference_footer(REFERENCES, seconds),
                slide_pictures=quotation(seconds),
                slide_shapes=band_shapes + row_shapes,
            )


if __name__ == "__main__":
    main()
