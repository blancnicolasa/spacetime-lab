"""Slide 5.00: the series' back cover, closing on its motto.

After the last chapter, the series closes on the line by Nicolas Boileau
that served as its motto, from L'Art poétique (1674): "Ce que l'on conçoit
bien s'énonce clairement, et les mots pour le dire arrivent aisément" --
what is well understood is clearly said, and the words to say it come with
ease. Then the author's note: the hope that viewers felt it and enjoyed the
series as much as he enjoyed creating it; the idea of the course and its
arc are his, and AI made it possible.

A navy page, like the cover's bands: the quotation in white italics, a
short gold rule, its translation and attribution in grey, then the note,
each fading in on its cue, and the byline at the bottom, with, below it,
where to find the references, further reading and watching: the video's
description.
"""

from __future__ import annotations

from pathlib import Path

from spacetime_lab import FADE_SECONDS, AnimationRenderer, fade_in, frame_count
from spacetime_lab.geometry import Rectangle
from spacetime_lab.latex_text import display, display_size
from spacetime_lab.narration import beat, ending
from discover_spacetime.slides import GOLD, NAVY, SLIDE_BACKGROUND, SLIDE_HEIGHT, SLIDE_WIDTH

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30

WHITE = [255, 255, 255]
PALE = [190, 198, 215]

# The quotation, in Boileau's words, on two lines, as he wrote it in
# alexandrines; its translation; its attribution.
QUOTE_LINES = [
    r"\textit{\guillemotleft\,Ce que l'on con\c{c}oit bien s'\'enonce clairement,}",
    r"\textit{Et les mots pour le dire arrivent ais\'ement.\,\guillemotright}",
]
TRANSLATION = "What is well understood is clearly said, and the words to say it come with ease."
ATTRIBUTION = r"--- Nicolas Boileau, \textit{L'Art po\'etique} (1674)"
# The author's note, on two lines, and the byline.
NOTE_LINES = [
    "I hope you felt it, and enjoyed this series as much as I enjoyed creating it.",
    "The idea of this course and its arc are mine. AI made it possible.",
]
BYLINE = "Nicolas A. Blanc"
# Where viewers find the works the slides cite, and more to read and watch
# (see scripts/generate_references.py).
POINTER = "References, further reading and watching: in the description."

# The layout, in pixels from the slide's top: each line centered.
QUOTE_SIZE = 52
QUOTE_TOP = 250
QUOTE_LINE_GAP = 78
RULE_TOP = 440
RULE_WIDTH = 120
RULE_HEIGHT = 4
TRANSLATION_SIZE = 32
TRANSLATION_TOP = 480
ATTRIBUTION_SIZE = 28
ATTRIBUTION_TOP = 545
NOTE_SIZE = 32
NOTE_TOP = 700
NOTE_LINE_GAP = 56
BYLINE_SIZE = 28
BYLINE_TOP = 940
POINTER_SIZE = 24
POINTER_TOP = 990

# The timeline, in seconds, following the narration: the quotation, with its
# rule, attribution and byline; its translation; the note, line by line.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the one before it has faded in; and the slide ends a
# moment after the voice.
QUOTE_START = beat("quote", 0.5, earliest=0.0)
TRANSLATION_START = beat("translation", QUOTE_START + 8.0, earliest=QUOTE_START + FADE_SECONDS)
NOTE_START = beat("note", TRANSLATION_START + 6.0, earliest=TRANSLATION_START + FADE_SECONDS)
CREDIT_START = beat("credit", NOTE_START + 6.0, earliest=NOTE_START + FADE_SECONDS)
END = ending(CREDIT_START + 8.0, earliest=CREDIT_START + FADE_SECONDS)
FRAME_COUNT = frame_count(END, FRAME_RATE)

# The narration's script, a first draft; each "." marks a pause, and
# [brackets] mark the cues:
#
#   .
#   [Allow me] to close this series with a quote from the French poet and philosopher
#   Nicolas Boileau, who brilliantly captured how science should be explained:
#   .
#   Ce que l'on conçoit bien s'énonce clairement,
#   et les mots pour le dire arrivent aisément.
#   .
#   [What is well understood] is clearly said,
#   and the words to say it come with ease.
#   .
#   [I hope you felt it], and enjoyed this series
#   as much as I enjoyed creating it.
#   .
#   [The idea of this course] and its arc are mine.
#   AI made it possible.
#   .
#   Thank you for watching.
#   .
#
# The narration's cues: for each of the slide's beats, the phrase at whose
# first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``); none falls in the French, which the English
# transcription may garble.
CUES = {
    "quote": "allow me",
    "translation": "what is well understood",
    "note": "i hope you felt it",
    "credit": "the idea of this course",
}


def centered(text: str, top: float, size: float, color, opacity: float):
    """Return ``text`` typeset as a display, centered across the slide, its top at ``top``."""
    width, _ = display_size(text, size, color)
    return display(text, (SLIDE_WIDTH - width) / 2, top, size, color, opacity)


def page(seconds: float) -> tuple[list, list[Rectangle]]:
    """Return the page's pictures and shapes at ``seconds``: the navy page and gold rule, the quotation, its translation, attribution and byline, and the note."""
    quote = fade_in(QUOTE_START).at(seconds)
    translation = fade_in(TRANSLATION_START).at(seconds)
    note = fade_in(NOTE_START).at(seconds)
    credit = fade_in(CREDIT_START).at(seconds)
    pictures = [centered(line, QUOTE_TOP + index * QUOTE_LINE_GAP, QUOTE_SIZE, WHITE, quote) for index, line in enumerate(QUOTE_LINES)]
    pictures += [
        centered(TRANSLATION, TRANSLATION_TOP, TRANSLATION_SIZE, PALE, translation),
        centered(ATTRIBUTION, ATTRIBUTION_TOP, ATTRIBUTION_SIZE, PALE, quote),
        centered(NOTE_LINES[0], NOTE_TOP, NOTE_SIZE, WHITE, note),
        centered(NOTE_LINES[1], NOTE_TOP + NOTE_LINE_GAP, NOTE_SIZE, WHITE, credit),
        centered(BYLINE, BYLINE_TOP, BYLINE_SIZE, GOLD, quote),
        centered(POINTER, POINTER_TOP, POINTER_SIZE, PALE, credit),
    ]
    shapes = [
        Rectangle(0, 0, SLIDE_WIDTH, SLIDE_HEIGHT, fill=NAVY),
        Rectangle((SLIDE_WIDTH - RULE_WIDTH) / 2, RULE_TOP, RULE_WIDTH, RULE_HEIGHT, fill=GOLD, opacity=quote),
    ]
    return pictures, shapes


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        title="Back Cover",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        for frame in range(FRAME_COUNT):
            pictures, shapes = page(frame / FRAME_RATE)
            animation.render(slide_pictures=pictures, slide_shapes=shapes)


if __name__ == "__main__":
    main()
