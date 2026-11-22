"""The series' slide style: a navy chapter band and numbered key points, on a white slide.

Every slide of the video shares one frame. A navy band across the top holds
the slide's title on the left and the video's four chapters, written in
full, on the right, each over a hairline: the current chapter in gold, the
next one in white with a mark, the others muted. The band is textured with
a faint light-blue grid, the chapter's signature: the square grid of the
timespace diagrams for the introduction.

Below the band, a slide shows its diagram and its key points: short phrases,
bulleted, that appear one by one as the narration reaches them, the newest
in bold dark, the earlier ones grey. Gold marks the current chapter only.

The standard layout (see ``StandardLayout``) puts the diagram on the left
and, on the right, a text column in two tiers: at its top the headline, the
message to remember -- a formula or a statement -- which changes rarely,
at the narration's turning points, each message replacing the last in
place; and below it the key points, which follow the animation beat by
beat, scrolling once they fill the column.

``chapter_band``, ``key_points`` and ``StandardLayout``'s methods return the
labels, pictures and rectangles to pass to ``AnimationRenderer.render``.
"""

from __future__ import annotations

from functools import lru_cache

from PIL import ImageFont

from spacetime_lab.animation import FADE_SECONDS, fade_in, smoothstep
from spacetime_lab.geometry import LABEL_FONT_PATH, WHITE, Label, Picture, Rectangle
from spacetime_lab.latex_text import DISPLAY_SIZE, display, display_size

SLIDE_WIDTH = 1920
SLIDE_HEIGHT = 1080
SLIDE_BACKGROUND = WHITE
# The margin around the slide's content, and the band's height, in pixels.
MARGIN = 80
BAND_HEIGHT = 120

NAVY = [18, 38, 78]
GOLD = [245, 180, 0]
BAND_TEXT = [235, 239, 247]
BAND_MUTED = [120, 138, 170]
INK = [30, 30, 30]
MUTED = [150, 150, 150]
FADED = [130, 130, 130]

# The band's texture: a faint light-blue grid, GRID_SPACING pixels apart.
GRID_COLOR = [140, 185, 245]
GRID_OPACITY = 0.16
GRID_SPACING = 30

TITLE_SIZE = 48
CHAPTER_SIZE = 19
POINT_SIZE = 34
POINT_BULLET_SIZE = 34
POINT_SPACING = 95

# The video's chapters, in order; slides name theirs by number, from 1.
CHAPTERS = ["Introduction", "Galilean spacetime", "Minkowski spacetime", "Schwarzschild spacetime"]
# Where the chapter row sits in the band, right of the title.
CHAPTER_ROW_X = 700
CHAPTER_ROW_WIDTH = SLIDE_WIDTH - MARGIN - CHAPTER_ROW_X


# A panel in focus is lifted: LIFT_GROWTH larger, around its center, over a
# soft shadow, SHADOW_LAYERS rounded rectangles, each SHADOW_SPREAD pixels
# wider than the next and faint, so they deepen toward the panel's edge,
# cast SHADOW_OFFSET pixels down and to the right.
LIFT_GROWTH = 0.04
SHADOW_LAYERS = 10
SHADOW_SPREAD = 2.0
SHADOW_OPACITY = 0.03
SHADOW_OFFSET = (6.0, 10.0)
SHADOW_COLOR = [0, 0, 0]


def lifted_panel(pos: tuple[int, int], size: tuple[int, int], lift: float) -> tuple[tuple[int, int], tuple[int, int], list[Rectangle]]:
    """Return a panel's position and size, lifted by ``lift`` (0 at rest, 1 in focus), and its shadow, to draw behind it.

    The panel grows around its center, so its neighbours keep their place;
    pass the position and size to ``Diagram.set_frame`` and the shadow to
    the slide's shapes, which are drawn below the diagrams.
    """
    width, height = (round(side * (1.0 + LIFT_GROWTH * lift)) for side in size)
    x = round(pos[0] + (size[0] - width) / 2)
    y = round(pos[1] + (size[1] - height) / 2)
    shadow = []
    if lift > 0.0:
        offset_x, offset_y = (offset * lift for offset in SHADOW_OFFSET)
        for layer in range(SHADOW_LAYERS, 0, -1):
            spread = layer * SHADOW_SPREAD
            shadow.append(Rectangle(
                x + offset_x - spread, y + offset_y - spread, width + 2 * spread, height + 2 * spread,
                fill=SHADOW_COLOR, rounding=spread, opacity=SHADOW_OPACITY * lift,
            ))
    return (x, y), (width, height), shadow


def focus_lift(intervals: list[tuple[float, float]], seconds: float) -> float:
    """Return how lifted a panel is at ``seconds``, from 0 to 1: in focus over each (start, end) interval, rising and settling over FADE_SECONDS.

    For ``lifted_panel``, e.g. a panel lifted each time the narration turns
    to it; the intervals may be in any order, even overlap.
    """
    lift = 0.0
    for start, end in intervals:
        rise = smoothstep(min(max((seconds - start) / FADE_SECONDS, 0.0), 1.0))
        settle = smoothstep(min(max((seconds - end) / FADE_SECONDS, 0.0), 1.0))
        lift = max(lift, rise * (1.0 - settle))
    return lift


def band_texture(chapter: int) -> list[Rectangle]:
    """Return the band's faint grid for ``chapter``: the square grid of timespace diagrams.

    The later chapters will get their own textures -- the grid sheared, then
    hyperbolas, then curved -- and use the square grid until then.
    """
    lines = [Rectangle(x, 0, 1, BAND_HEIGHT, fill=GRID_COLOR, opacity=GRID_OPACITY) for x in range(0, SLIDE_WIDTH + 1, GRID_SPACING)]
    lines += [Rectangle(0, y, SLIDE_WIDTH, 1, fill=GRID_COLOR, opacity=GRID_OPACITY) for y in range(0, BAND_HEIGHT + 1, GRID_SPACING)]
    return lines


def chapter_band(title: str, chapter: int) -> tuple[list[Label], list[Rectangle]]:
    """Return the band's labels and rectangles: the slide's ``title`` and the chapters, ``chapter`` (from 1) current."""
    shapes = [Rectangle(0, 0, SLIDE_WIDTH, BAND_HEIGHT, fill=NAVY), *band_texture(chapter)]
    labels = [Label(MARGIN, 33, title, text_size=TITLE_SIZE, color=WHITE)]
    step = CHAPTER_ROW_WIDTH / len(CHAPTERS)
    for index, name in enumerate(CHAPTERS):
        number = index + 1
        current, upcoming = number == chapter, number == chapter + 1
        x = CHAPTER_ROW_X + index * step
        shapes.append(Rectangle(x, 44, step - 16, 4 if current else 1.5, fill=GOLD if current else BAND_MUTED))
        color = GOLD if current else BAND_TEXT if upcoming else BAND_MUTED
        labels.append(Label(x, 54, f"{number}  {name}" + ("  ›" if upcoming else ""), text_size=CHAPTER_SIZE, color=color))
    return labels, shapes


# A slide's references, the works its narration names: small grey text at
# the slide's bottom, like a footnote, readable when paused but not drawing
# the eye; the full references go in the video's description. The last row
# starts at the margin, just below a standard slide's diagram; a slide
# citing more than one row holds raises the rows above it, its diagram
# shrinking to make room (see ``StandardLayout``).
REFERENCE_SIZE = 18
REFERENCE_COLOR = MUTED
REFERENCE_Y = SLIDE_HEIGHT - 32
REFERENCE_ROW_HEIGHT = 24
# Between citations, a wide space: their superscript numbers set them
# apart, and a space hides the few pixels by which a measured width may
# miss the drawn one, where a punctuation mark would show them.
REFERENCE_SEPARATOR = "      "
# The width a row may fill, a little short of the margins, as the rows are
# measured with Pillow, which may round a little differently from the slide.
REFERENCE_WIDTH = (SLIDE_WIDTH - 2 * MARGIN) * 0.98

SUPERSCRIPT_DIGITS = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


@lru_cache(maxsize=None)
def _reference_width(text: str) -> float:
    """Return the width, in pixels, of ``text`` set as a reference.

    A label's size, as DearPyGui draws it, is the font's height from its
    ascent to its descent, while Pillow sizes a font by its em: the text is
    measured at a large size and scaled to the label's.
    """
    font = ImageFont.truetype(str(LABEL_FONT_PATH), 100)
    ascent, descent = font.getmetrics()
    return font.getlength(text) * REFERENCE_SIZE / (ascent + descent)


def reference_rows(groups: list[tuple[float, list[str]]]) -> list[list[tuple[float, float, str]]]:
    """Return the slide's citations laid out in rows, each a list of (start, x, text): numbered, separated, wrapped between citations to fit the slide's width.

    ``groups`` are (start, citations) pairs, as for ``reference_footer``.
    """
    rows: list[list[tuple[float, float, str]]] = [[]]
    x = 0.0
    number = 1
    for start, texts in groups:
        for text in texts:
            numbered = str(number).translate(SUPERSCRIPT_DIGITS) + " " + text
            number += 1
            if rows[-1] and x + _reference_width(REFERENCE_SEPARATOR + numbered) > REFERENCE_WIDTH:
                rows.append([])
                x = 0.0
            if rows[-1]:
                numbered = REFERENCE_SEPARATOR + numbered
            rows[-1].append((start, MARGIN + x, numbered))
            x += _reference_width(numbered)
    return rows


def reference_footer(groups: list[tuple[float, list[str]]], seconds: float) -> list[Label]:
    """Return the slide's references shown at ``seconds``, at the slide's bottom: every citation of a key point shown, each staying once in.

    ``groups`` are (start, citations) pairs, in order, each group the
    citations its key point refers to (see ``discover_spacetime.references``).
    The citations are numbered with superscripts through the slide, 1 first,
    for the key points to refer to, e.g. ``r"Muons$^{1,2}$"``. Each fades in
    at its start, with its key point, in its place on the rows the slide's
    citations fill (see ``reference_rows``), and stays, as its key point's
    number does: the rows end at the bottom, and each citation's place is
    fixed from the start, so nothing moves as more come in.
    """
    rows = reference_rows(groups)
    labels = []
    for index, row in enumerate(rows):
        y = REFERENCE_Y - (len(rows) - 1 - index) * REFERENCE_ROW_HEIGHT
        for start, x, text in row:
            opacity = fade_in(start).at(seconds)
            if opacity > 0.0:
                labels.append(Label(x, y, text, text_size=REFERENCE_SIZE, color=REFERENCE_COLOR, opacity=opacity))
    return labels


def key_points(
    points: list[tuple[float, str]], seconds: float, x: float, y: float, opacity: float = 1.0, window: int | None = None,
) -> list[Label]:
    """Return the key points shown at ``seconds``, bulleted, from (x, y) down.

    ``points`` are (start, text) pairs: each point fades in at its start, in
    seconds. The newest one shown is bold and dark, bullet and text; the
    earlier ones are grey. A point's text can hold math between ``$`` signs
    (see ``Label``). ``opacity`` (0..1) fades the whole list, e.g. to clear
    it for another list, in its place, as a slide moves on.

    ``window`` shows at most that many points, for a list longer than its
    column: as each point beyond it fades in, the list scrolls up one row,
    and the top point fades out as it leaves.
    """
    shown = [(start, text) for start, text in points if seconds >= start]
    # How many rows the list has scrolled up, as a point beyond the window
    # fades in: smoothly, with its fade.
    scrolled = sum(fade_in(start).at(seconds) for start, _ in shown[window:]) if window is not None else 0.0
    labels = []
    for index, (start, text) in enumerate(shown):
        row = index - scrolled
        if row <= -1.0:
            continue
        newest = index == len(shown) - 1
        # A point leaving the top fades out as it rises out of the window.
        point_opacity = opacity * fade_in(start).at(seconds) * min(1.0, 1.0 + row)
        top = y + row * POINT_SPACING
        labels.append(Label(x, top, "•", text_size=POINT_BULLET_SIZE, color=INK if newest else MUTED, opacity=point_opacity, bold=newest))
        labels.append(Label(x + 40, top, text, text_size=POINT_SIZE, color=INK if newest else FADED, opacity=point_opacity, bold=newest))
    return labels


# The standard layout's measures, in pixels: the gap between the diagram
# and the text column; how far the headline is indented, level with the key
# points' text; and the gap between the headline and the key points.
COLUMN_GAP = 90
HEADLINE_INDENT = 40
HEADLINE_GAP = 50
HEADLINE_SIZE = DISPLAY_SIZE


class Headline:
    """The message to remember, at the top of a slide's text column: a formula or a statement, changing at the narration's turning points.

    ``messages`` are (start, text) pairs, each text typeset as a display
    (see ``latex_text.display``), wrapped at ``width`` pixels: each message
    fades in at its start, in seconds, in place of the one before, which
    fades out as it does. ``height`` is the tallest message's, for what goes
    below to keep clear of all of them.
    """

    def __init__(self, messages: list[tuple[float, str]], width: float, size: float = HEADLINE_SIZE):
        self.messages = list(messages)
        self.width = width
        self.size = size
        self.height = max((display_size(text, size, INK, width)[1] for _, text in self.messages), default=0.0)

    def pictures(self, seconds: float, x: float, y: float, scale: float = 1.0) -> list[Picture]:
        """Return the messages shown at ``seconds``, from (x, y), the outgoing one fading as the next fades in, drawn ``scale`` times their size, e.g. to pulse them."""
        pictures = []
        for index, (start, text) in enumerate(self.messages):
            opacity = fade_in(start).at(seconds)
            if index + 1 < len(self.messages):
                opacity *= 1.0 - fade_in(self.messages[index + 1][0]).at(seconds)
            if opacity > 0.0:
                picture = display(text, x, y, self.size, INK, opacity, self.width)
                picture.scale *= scale
                pictures.append(picture)
        return pictures


# The gap, in pixels, between the items of a stack, and before an item that
# opens a group of them.
STACK_GAP = 12
STACK_GROUP_GAP = 40


class Stack:
    """Displays stacked down a slide's column, such as the steps of a derivation, each appearing on its beat and staying.

    ``items`` are (start, text) pairs, or (start, text, True) for an item
    that opens a new group, set further apart; each text is typeset as a
    display (see ``latex_text.display``), wrapped at ``width`` pixels, and
    fades in at its start, in seconds. Every item has its place from the
    start, each below the one before by that one's height, so nothing moves
    as items appear. ``bottom`` is where the stack ends, for what goes below
    it.
    """

    def __init__(self, items: list[tuple], x: float, y: float, width: float, size: float = DISPLAY_SIZE):
        self.items = []
        self.width = width
        self.size = size
        top = y
        for index, (start, text, *group) in enumerate(items):
            if index > 0:
                top += STACK_GROUP_GAP if group and group[0] else STACK_GAP
            self.items.append((start, text, x, top))
            top += display_size(text, size, INK, width)[1]
        self.bottom = top

    def pictures(self, seconds: float, opacity: float = 1.0) -> list[Picture]:
        """Return the items shown at ``seconds``, each faded in on its beat, all faded by ``opacity`` (0..1), e.g. to clear the stack."""
        pictures = []
        for start, text, x, top in self.items:
            item_opacity = opacity * fade_in(start).at(seconds)
            if item_opacity > 0.0:
                pictures.append(display(text, x, top, self.size, INK, item_opacity, self.width))
        return pictures


class StandardLayout:
    """The standard slide: the diagram on the left, filling the height below the band; on the right, the headline, and the key points below it.

    ``headline`` is the headline's messages, (start, text) pairs (see
    ``Headline``), or None for a slide without one, its key points then at
    the column's top. The key points scroll once they fill the column, as
    many shown as fit above the diagram's bottom. ``diagram_pos`` and
    ``diagram_size`` place the diagram (see ``AnimationRenderer.add_diagram``).
    ``references``, the slide's reference groups (see ``reference_footer``),
    is only needed when they fill more than one row: the diagram then
    shrinks by a row for each extra one, making room for them.

    The column's body, below the headline, can also hold stacks of displays
    (see ``stack``), such as a derivation, the key points then starting below
    one of them. A slide without a diagram can put a stack in its place
    instead (see ``diagram_stack``), keeping its key points in their column.
    """

    def __init__(self, headline: list[tuple[float, str]] | None = None, references: list[tuple[float, list[str]]] | None = None):
        top = BAND_HEIGHT + 50
        extra_rows = len(reference_rows(references)) - 1 if references else 0
        self.diagram_size = SLIDE_HEIGHT - top - 40 - extra_rows * REFERENCE_ROW_HEIGHT
        self.diagram_pos = (MARGIN, top)
        column_x = MARGIN + self.diagram_size + COLUMN_GAP
        self.headline_pos = (column_x + HEADLINE_INDENT, top)
        self.headline = Headline(headline or [], SLIDE_WIDTH - MARGIN - self.headline_pos[0])
        # Where the column's body starts, below the headline.
        self.body_top = top + (self.headline.height + HEADLINE_GAP if headline else 0.0)
        self.points_pos = (column_x, self.body_top)
        self.bottom = top + self.diagram_size
        self.points_window = self._window(self.body_top)

    def _window(self, top: float) -> int:
        """Return how many key points fit from ``top`` down, the last one's text ending above the diagram's bottom."""
        return int((self.bottom - top - POINT_SIZE * 1.2) // POINT_SPACING) + 1

    def stack(self, items: list[tuple], top: float | None = None) -> Stack:
        """Return a stack of displays (see ``Stack``) in the column's body, from its top, or from ``top``, level with the headline's text."""
        return Stack(items, self.headline_pos[0], self.body_top if top is None else top, self.headline.width)

    def diagram_stack(self, items: list[tuple], top: float | None = None) -> Stack:
        """Return a stack of displays (see ``Stack``) in the diagram's place, from its top, or from ``top``, as wide as the diagram: for a slide without a diagram, such as a derivation's, the key points still in their column."""
        return Stack(items, self.diagram_pos[0], self.diagram_pos[1] if top is None else top, self.diagram_size)

    def key_points(self, points: list[tuple[float, str]], seconds: float, opacity: float = 1.0, top: float | None = None) -> list[Label]:
        """Return the key points shown at ``seconds``, below the headline, or from ``top``, such as a stack's bottom, scrolling once they fill the column (see ``key_points``)."""
        if top is None:
            return key_points(points, seconds, *self.points_pos, opacity=opacity, window=self.points_window)
        return key_points(points, seconds, self.points_pos[0], top, opacity=opacity, window=self._window(top))

    def headline_pictures(self, seconds: float, scale: float = 1.0) -> list[Picture]:
        """Return the headline's message, or messages as one replaces another, at ``seconds``, drawn ``scale`` times their size, e.g. ``1 + growth * pulse(...).at(seconds)`` to pulse them as the narration points at them."""
        return self.headline.pictures(seconds, *self.headline_pos, scale)
