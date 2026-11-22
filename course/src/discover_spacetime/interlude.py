"""Interludes: short breaks between the course's story arcs, with the cover's music.

About every ten minutes, where one idea is complete and the next has not
started, an interlude gives the audience a few seconds to breathe. Each is
a card, the same for all but its words: the navy band with the title,
"Interlude", and the chapters; what the course has reached so far and what
comes next, each a sentence beside its badge, "So far" and "Next", in gold
on navy; and at the bottom, the course's progress: one bar per chapter, as
long as its narration, the part already seen filled in navy, a gold dot
ringed in navy gliding to where the course stands, under each bar its
chapter's name, the current one in ink. Everything fades in; the dot
glides; the card holds INTERLUDE_SECONDS in all, long enough to read both
lines, then fades out, as the music does (see ``scripts/add_music.py``,
which sets the cover's music to it, a motif the audience learns to read as
"a step is done").

The progress is added up from the recordings' timing files, as the
outline's chapter lengths are, so it follows every new take.

An interlude's slide only gives its words and its place::

    INTERLUDE = Interlude(chapter=3, so_far="...", next_text="...", after_slide="slide_3_05_double_shear_fixed")
    FRAME_COUNT = INTERLUDE.frame_count(FRAME_RATE)
    render_interlude(ANIMATION_NAME, INTERLUDE, FRAME_RATE)
"""

from __future__ import annotations

from PIL import ImageFont

from spacetime_lab.animation import FADE_SECONDS, AnimationRenderer, Keyframes, fade_in, fade_out, frame_count, smoothstep
from spacetime_lab.geometry import Label, Rectangle, blended
from .narration import slide_seconds
from .slides import BAND_HEIGHT, CHAPTERS, GOLD, GRID_COLOR, INK, LABEL_FONT_PATH, MARGIN, MUTED, NAVY, SLIDE_BACKGROUND, SLIDE_WIDTH, chapter_band

TITLE = "Interlude"

# The band's navy, as it looks on white: a small navy shape among white
# looks darker than the wide band, lifted by its faint light-blue grid, so
# the badges, the bars and the dot's ring are lightened a little toward the
# grid's color to match it to the eye.
NAVY_ON_WHITE = blended(NAVY, GRID_COLOR, 0.08)

# The text block, in pixels: each badge, its heading in gold, and its
# sentence beside it, level with it; both badges one width, so the
# sentences line up.
BADGE_LEFT = MARGIN + 180
SO_FAR_TOP = BAND_HEIGHT + 230
NEXT_TOP = SO_FAR_TOP + 190
BADGE_WIDTH = 220
BADGE_HEIGHT = 80
HEADING_SIZE = 40
LINE_SIZE = 56
LINE_LEFT = BADGE_LEFT + BADGE_WIDTH + 45

# The progress bars, in pixels, along the slide's bottom.
BARS_LEFT = MARGIN
BARS_WIDTH = SLIDE_WIDTH - 2 * MARGIN
BARS_TOP = 900
BAR_HEIGHT = 10
BAR_GAP = 16
BAR_BACKGROUND = [225, 228, 235]
DOT_SIZE = 30
# The dot's navy ring, around its gold, in pixels.
DOT_RING = 5
NAME_SIZE = 22
NAME_GAP = 26

# The timeline, in seconds: everything fades in, the dot glides, the card
# holds, long enough to read both lines, and fades out with the music.
INTERLUDE_SECONDS = 8.0
GLIDE_START = FADE_SECONDS
GLIDE_SECONDS = 2.0
OPACITY = fade_in(0.0)
CLOSING = fade_out(INTERLUDE_SECONDS - FADE_SECONDS)
GLIDE = Keyframes(0.0).hold(GLIDE_START).to(1.0, GLIDE_SECONDS, ease=smoothstep)

def course_progress(after_slide: str) -> tuple[list[float], float]:
    """Return each chapter's length and how far the course stands, in seconds, after the slide ``after_slide``."""
    # The chapters' slides only: not the cover, the outline or the back cover.
    lengths = {name: seconds for name, seconds in slide_seconds().items() if name[6] in "1234"}
    chapters = [sum(seconds for name, seconds in lengths.items() if name.startswith(f"slide_{number}_")) for number in range(1, len(CHAPTERS) + 1)]
    done = sum(seconds for name, seconds in lengths.items() if name <= after_slide)
    return chapters, done


def text_width(text: str, size: float) -> float:
    """Return the rough width, in pixels, of ``text`` drawn at ``size``, measured as the references are (see ``discover_spacetime.slides``)."""
    font = ImageFont.truetype(str(LABEL_FONT_PATH), 100)
    ascent, descent = font.getmetrics()
    return font.getlength(text) * size / (ascent + descent)


class Interlude:
    """An interlude's card: in chapter ``chapter`` (from 1), after the slide ``after_slide``, saying ``so_far`` and ``next_text``."""

    def __init__(self, chapter: int, so_far: str, next_text: str, after_slide: str):
        self.chapter = chapter
        self.so_far = so_far
        self.next_text = next_text
        self.chapter_seconds, self.done_seconds = course_progress(after_slide)

    def frame_count(self, frame_rate: int) -> int:
        """Return the card's number of frames at ``frame_rate``."""
        return frame_count(INTERLUDE_SECONDS, frame_rate)

    def badges(self, opacity: float) -> list[Rectangle]:
        """Return the headings' navy badges."""
        return [
            Rectangle(BADGE_LEFT, top, BADGE_WIDTH, BADGE_HEIGHT, fill=NAVY_ON_WHITE, rounding=BADGE_HEIGHT / 2, opacity=opacity)
            for top in (SO_FAR_TOP, NEXT_TOP)
        ]

    def text_labels(self, opacity: float) -> list[Label]:
        """Return what the course has reached and what comes next, each heading centered in its badge, each sentence beside it."""
        labels = []
        for top, heading, line in ((SO_FAR_TOP, "So far", self.so_far), (NEXT_TOP, "Next", self.next_text)):
            # Bold runs a little wider than the regular font measured.
            heading_x = BADGE_LEFT + (BADGE_WIDTH - 1.05 * text_width(heading, HEADING_SIZE)) / 2
            labels += [
                Label(heading_x, top + (BADGE_HEIGHT - HEADING_SIZE) / 2, heading, text_size=HEADING_SIZE, color=GOLD, bold=True, opacity=opacity),
                Label(LINE_LEFT, top + (BADGE_HEIGHT - LINE_SIZE) / 2, line, text_size=LINE_SIZE, color=INK, opacity=opacity),
            ]
        return labels

    def progress_bars(self, opacity: float, glide: float) -> tuple[list[Rectangle], list[Label]]:
        """Return the chapters' bars, the part seen filled up to where the dot has glided, the dot, and the chapters' names."""
        total = sum(self.chapter_seconds)
        usable = BARS_WIDTH - BAR_GAP * (len(CHAPTERS) - 1)
        position = glide * self.done_seconds
        shapes, labels = [], []
        left, start = BARS_LEFT, 0.0
        dot_x = None
        for index, (name, seconds) in enumerate(zip(CHAPTERS, self.chapter_seconds)):
            width = usable * seconds / total
            filled = min(max(position - start, 0.0), seconds) / seconds if seconds else 0.0
            shapes.append(Rectangle(left, BARS_TOP, width, BAR_HEIGHT, fill=BAR_BACKGROUND, rounding=BAR_HEIGHT / 2, opacity=opacity))
            if filled > 0.0:
                shapes.append(Rectangle(left, BARS_TOP, width * filled, BAR_HEIGHT, fill=NAVY_ON_WHITE, rounding=BAR_HEIGHT / 2, opacity=opacity))
            # At a chapter's end, the dot stays on its bar, not the next one's.
            if dot_x is None and start <= position <= start + seconds:
                dot_x = left + width * filled
            current = index + 1 == self.chapter
            labels.append(Label(left, BARS_TOP + NAME_GAP, f"{index + 1}  {name}", text_size=NAME_SIZE, color=INK if current else MUTED, bold=current, opacity=opacity))
            left += width + BAR_GAP
            start += seconds
        dot_x = BARS_LEFT if dot_x is None else dot_x
        shapes.append(Rectangle(
            dot_x - DOT_SIZE / 2, BARS_TOP + BAR_HEIGHT / 2 - DOT_SIZE / 2, DOT_SIZE, DOT_SIZE,
            fill=NAVY_ON_WHITE, rounding=DOT_SIZE / 2, opacity=opacity,
        ))
        inner = DOT_SIZE - 2 * DOT_RING
        shapes.append(Rectangle(
            dot_x - inner / 2, BARS_TOP + BAR_HEIGHT / 2 - inner / 2, inner, inner,
            fill=GOLD, rounding=inner / 2, opacity=opacity,
        ))
        return shapes, labels

    def frame(self, seconds: float) -> tuple[list[Label], list[Rectangle]]:
        """Return the card's labels and shapes at ``seconds``, band included."""
        band_labels, band_shapes = chapter_band(TITLE, self.chapter)
        opacity = OPACITY.at(seconds) * CLOSING.at(seconds)
        bar_shapes, bar_labels = self.progress_bars(opacity, GLIDE.at(seconds))
        return band_labels + self.text_labels(opacity) + bar_labels, band_shapes + self.badges(opacity) + bar_shapes


def render_interlude(name: str, interlude: Interlude, frame_rate: int) -> None:
    """Render ``interlude`` as the slide ``name``, at ``frame_rate``."""
    with AnimationRenderer(name, title=TITLE, frame_rate=frame_rate, background_color=SLIDE_BACKGROUND) as animation:
        for frame in range(interlude.frame_count(frame_rate)):
            labels, shapes = interlude.frame(frame / frame_rate)
            animation.render(slide_labels=labels, slide_shapes=shapes)
