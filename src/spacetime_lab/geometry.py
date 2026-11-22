from __future__ import annotations

import math
import struct
from collections.abc import Callable
from pathlib import Path

from .levels import Level

BLACK = [0, 0, 0]
BLUE = [0, 0, 255]
# Royal green, #136207: deep and warm, dark enough to read as a worldline beside
# the series' blue and red.
GREEN = [19, 98, 7]
RED = [255, 0, 0]
WHITE = [255, 255, 255]
LIGHT_GREY = [183, 183, 183]
MID_GREY = [130, 130, 130]
DARK_GREY = [61, 61, 61]
# The series' identity colors, for observers and paths that must be told
# apart, leaving blue and red to time and space; purple is also rapidity.
# New examples use green, gold and purple; gold replaces orange, and is
# darker than the slides' chapter gold, to read as a thin line on white.
ORANGE = [230, 140, 30]
GOLD = [200, 150, 0]
PURPLE = [150, 60, 170]


def tinted(color, amount: float) -> list[int]:
    """Return ``color`` mixed ``amount`` (0..1) of the way to white, opaque."""
    return [round(c + (255 - c) * amount) for c in color[:3]]


def blended(color, other, amount: float) -> list[int]:
    """Return ``color`` mixed ``amount`` (0..1) of the way to ``other``, opaque: e.g. toward grey, for what is out of focus."""
    return [round(c + (o - c) * amount) for c, o in zip(color[:3], other[:3])]


# The metric's colors: the series' blue for time and red for space, lighter,
# so its hyperbolas read as a grid, a ruler behind the worldlines, vectors
# and segments drawn over them in full color.
METRIC_TINT = 0.45
METRIC_TIME_COLOR = tinted(BLUE, METRIC_TINT)
METRIC_SPACE_COLOR = tinted(RED, METRIC_TINT)

# Series-wide sizes, in pixels, so every animation looks the same: examples
# rely on these defaults rather than passing their own sizes.
HYPERBOLA_THICKNESS = 2  # also the default for any ParametricCurve
WORLDLINE_THICKNESS = 3  # worldlines, axes and line segments
VECTOR_THICKNESS = 3  # proper-time and proper-distance vectors
LIGHT_CONE_THICKNESS = 2  # light cones, light grey, behind everything they frame
MARKER_SIZE = 5  # event and position markers, axis ticks
ARROW_SIZE = 0.1  # arrowheads of vectors and axes, in coordinate units
LABEL_TEXT_SIZE = 20
COORDINATES_TEXT_SIZE = 14
ANGLE_MARK_THICKNESS = 2  # angle marks' arcs and ticks
# An angle mark's equal-angle ticks: their length across the arc, and the gap
# between two of them along it, in coordinate units.
ANGLE_TICK_LENGTH = 0.3
ANGLE_TICK_GAP = 0.1


def with_opacity(color, opacity: float) -> list[float]:
    """Return ``color`` as RGBA with its alpha scaled by ``opacity`` (0..1).

    ``color`` is RGB or RGBA with components 0..255; an RGB color is taken
    as fully opaque.
    """
    alpha = color[3] if len(color) > 3 else 255
    return [color[0], color[1], color[2], alpha * opacity]


class ParametricCurve:
    """A curve defined by a parameter callback (x, t) = f(p).

    The curve is drawn through ``steps + 1`` evenly spaced parameter values,
    from ``p_min`` to ``p_max`` inclusive. ``level`` is the draw level (see
    ``Level``) the curve is drawn at, and ``opacity`` (0..1) scales its
    color's alpha.

    ``fade_start`` and ``fade_end`` fade the curve out toward its ends, so it
    reads as continuing rather than cut off: each is the fraction (0..1) of
    the curve's length, measured along it, over which the opacity falls
    smoothly to 0 at that end. ``fade_end=0.2`` fades the last 20%.
    """

    def __init__(
        self,
        callback: Callable[[float], tuple[float, float]],
        p_min: float,
        p_max: float,
        steps: int = 100,
        color=BLACK,
        thickness: int = HYPERBOLA_THICKNESS,
        level: int = Level.PARAMETRIC_CURVES,
        opacity: float = 1.0,
        fade_start: float = 0.0,
        fade_end: float = 0.0,
    ):
        if p_min > p_max:
            raise ValueError(f"p_min ({p_min}) must be <= p_max ({p_max}).")
        if steps < 1:
            raise ValueError(f"steps ({steps}) must be at least 1.")
        if not (0.0 <= fade_start <= 1.0 and 0.0 <= fade_end <= 1.0 and fade_start + fade_end <= 1.0):
            raise ValueError(f"fade_start ({fade_start}) and fade_end ({fade_end}) must be in 0..1 and add up to at most 1.")
        self.callback = callback
        self.p_min = p_min
        self.p_max = p_max
        self.steps = steps
        self.color = color
        self.thickness = thickness
        self.level = level
        self.opacity = opacity
        self.fade_start = fade_start
        self.fade_end = fade_end

    def evaluate(self, p: float) -> tuple[float, float]:
        return self.callback(p)

    def points(self) -> list[list[float]]:
        """Return the sampled points, both ends included; empty when p_min == p_max."""
        if self.p_min == self.p_max:
            return []
        step = (self.p_max - self.p_min) / self.steps
        # The last value is p_max itself rather than p_min + steps * step, so
        # rounding can't leave the curve short of its end.
        params = [self.p_min + i * step for i in range(self.steps)] + [self.p_max]
        return [list(self.evaluate(p)) for p in params]

    def fade_factors(self, points: list[list[float]]) -> list[float]:
        """Return the opacity factor (0..1) at each of ``points``, as returned by ``points()``.

        1 everywhere unless ``fade_start``/``fade_end`` are set; within a
        fading end, the factor follows a smoothstep from 0 at the tip up to 1.
        """
        lengths = [0.0]
        for (x0, t0), (x1, t1) in zip(points, points[1:]):
            lengths.append(lengths[-1] + math.hypot(x1 - x0, t1 - t0))
        total = lengths[-1]
        factors = []
        for length in lengths:
            s = length / total if total > 0.0 else 0.0
            factor = 1.0
            if self.fade_start > 0.0 and s < self.fade_start:
                factor = min(factor, _smoothstep(s / self.fade_start))
            if self.fade_end > 0.0 and 1.0 - s < self.fade_end:
                factor = min(factor, _smoothstep((1.0 - s) / self.fade_end))
            factors.append(factor)
        return factors


def _smoothstep(progress: float) -> float:
    # The same curve as animation.smoothstep, which can't be imported here
    # without an import cycle (animation -> diagram -> geometry).
    return progress * progress * (3.0 - 2.0 * progress)


class LineSegment:
    """A line segment with optional arrow head, drawn at draw level ``level`` (see ``Level``).

    ``opacity`` (0..1) scales its color's alpha.
    """

    def __init__(
        self,
        x0: float,
        t0: float,
        x1: float,
        t1: float,
        color=BLACK,
        thickness=WORLDLINE_THICKNESS,
        arrow_size=0.0,
        level: int = Level.LINE_SEGMENTS,
        opacity: float = 1.0,
    ):
        self.x0 = x0
        self.t0 = t0
        self.x1 = x1
        self.t1 = t1
        self.color = color
        self.thickness = thickness
        self.arrow_size = arrow_size
        self.level = level
        self.opacity = opacity


class Polygon:
    """A filled convex polygon, through ``points`` in the observer frame, drawn at draw level ``level`` (see ``Level``), without outline.

    ``fill`` is its color, RGB or RGBA; ``opacity`` (0..1) scales its
    alpha. Convex only, as the renderer fills it: draw a concave region as
    several, e.g. a fan of triangles from a point that sees all of it (see
    ``triangle_fan``).
    """

    def __init__(self, points, fill, opacity: float = 1.0, level: int = Level.GRID):
        self.points = [tuple(point) for point in points]
        self.fill = fill
        self.opacity = opacity
        self.level = level


def triangle_fan(center, points, fill, opacity: float = 1.0, level: int = Level.GRID) -> list[Polygon]:
    """Return the region swept from ``center`` to the polyline ``points``, as triangles, each from ``center`` to two consecutive points."""
    return [Polygon([center, a, b], fill, opacity, level) for a, b in zip(points, points[1:])]


class Label:
    """A text label placed in the observer frame.

    (x, t) is the position of the text's top-left corner on screen, in the
    frame of the observer the label is attached to, so the text hangs down
    and to the right of that point. Only this anchor follows the observer's
    transforms: the text itself is always drawn upright and unscaled, even
    under a boost, shear or mirrored diagram orientation. Any coordinates
    work, negative ones included.

    ``level`` is the draw level (see ``Level``) the label is drawn at, and
    ``opacity`` (0..1) scales its color's alpha. ``bold`` draws it in the
    bold label font, unless it is given its own ``font``.

    Text with math between ``$`` signs, such as ``"$E_\\tau$ is on the line
    $t = 1$"``, is typeset by LaTeX, in the same font (see ``latex_text``),
    and drawn as an image; ``font`` does not apply to it. Such a label can
    also be ``align_right``: (x, t) is then its top-right corner, so it ends
    there whatever its width.
    """

    def __init__(
        self,
        x: float,
        t: float,
        text: str,
        text_size: int = LABEL_TEXT_SIZE,
        font=None,
        color=BLACK,
        level: int = Level.LABELS,
        opacity: float = 1.0,
        bold: bool = False,
        align_right: bool = False,
    ):
        if align_right and "$" not in text:
            raise ValueError(f"Only labels with math, typeset by LaTeX, can align right: {text!r}.")
        self.x = x
        self.t = t
        self.text = text
        self.text_size = text_size
        self.font = font
        self.bold = bold
        self.color = color
        self.level = level
        self.opacity = opacity
        self.align_right = align_right


class Rectangle:
    """A rectangle on a slide, such as a panel, a frame around a diagram or a highlight.

    (x, y) is its top-left corner and (width, height) its size, in pixels
    from the slide's top-left corner. ``fill`` colors its inside and
    ``color`` its outline, each left out when None; ``thickness`` is the
    outline's width and ``rounding`` the radius of its corners, in pixels.
    ``opacity`` (0..1) fades it.
    """

    def __init__(
        self,
        x: float,
        y: float,
        width: float,
        height: float,
        fill=None,
        color=None,
        thickness: float = 1.0,
        rounding: float = 0.0,
        opacity: float = 1.0,
    ):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.fill = fill
        self.color = color
        self.thickness = thickness
        self.rounding = rounding
        self.opacity = opacity


class Picture:
    """A picture: a PNG file, such as a rendered formula, on a slide or in a diagram.

    (x, y) is the position of its top-left corner, like a label's. On a
    slide, it is in pixels from the slide's top-left corner. In a diagram,
    among an observer's ``pictures``, it is (x, t) in that observer's frame:
    as with a label, only this anchor follows the observer's transforms,
    and the picture itself is drawn upright, at its own size in pixels, so
    a formula reads the same under any boost or diagram orientation.

    ``scale`` resizes it, ``opacity`` (0..1) fades it, so it can fade in and
    out like everything else, and ``level`` is the draw level (see
    ``Level``) it is drawn at in a diagram. ``align_right`` makes (x, y) its
    top-right corner instead, so it ends there whatever its width, e.g. an
    axis's name left of the axis, or at the view's right edge.
    """

    def __init__(
        self,
        path: str | Path,
        x: float,
        y: float,
        opacity: float = 1.0,
        scale: float = 1.0,
        level: int = Level.LABELS,
        align_right: bool = False,
    ):
        self.path = Path(path)
        self.x = x
        self.y = y
        self.opacity = opacity
        self.scale = scale
        self.level = level
        self.align_right = align_right


# The fonts shipped with the package: Inter, under the SIL Open Font License
# (see fonts/OFL.txt).
FONT_DIR = Path(__file__).resolve().parent / "fonts"
# Inter's variable font, which labels are drawn and measured with.
LABEL_FONT_PATH = FONT_DIR / "Inter-VariableFont_opsz,wght.ttf"

# Where the formulas' pictures are kept, in the folder the animations run
# from, as the course's scripts/generate_formulas.py renders them from formulas.txt.
FORMULA_DIR = Path("picture-gen").resolve()


def formula(
    name: str, x: float, y: float, opacity: float = 1.0, scale: float = 1.0, level: int = Level.LABELS, align_right: bool = False,
) -> Picture:
    """Return the picture of formula ``name`` from formulas.txt, its top-left corner at (x, y), or its top-right one if ``align_right``, on a slide or in a diagram (see ``Picture``)."""
    return Picture(FORMULA_DIR / f"{name}.png", x, y, opacity, scale, level, align_right)


def picture_size(path: str | Path) -> tuple[int, int]:
    """Return a PNG file's (width, height) in pixels, read from its header, e.g. to lay pictures out on a slide."""
    with open(path, "rb") as file:
        header = file.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path} is not a PNG file.")
    return struct.unpack(">II", header[16:24])


# Rough size of a LABEL_TEXT_SIZE label's text in coordinate units: the
# width of one character, about a hundredth of the diagram's 790-pixel
# width, so 0.14 for a view 14 units across (see label_character_width for
# any view), and the height of a line.
LABEL_CHARACTER_WIDTH = 0.14
LABEL_HEIGHT = 0.3
# How many label characters fit across the diagram, whatever its range.
LABEL_CHARACTERS_ACROSS = 100


def label_character_width(x_range: tuple[float, float]) -> float:
    """Return the rough width of one label character, in coordinate units, for a view spanning ``x_range``.

    It is an average measured on labels made mostly of digits, such as
    ``τ = 5.000``; labels with many letters run wider, so an example placing
    those right up against a line passes a larger width of its own.
    """
    return (x_range[1] - x_range[0]) / LABEL_CHARACTERS_ACROSS


def label_width(text: str, character_width: float = LABEL_CHARACTER_WIDTH) -> float:
    """Return the rough width of ``text`` as a label, in coordinate units."""
    return character_width * len(text)


def label_position(
    x: float,
    t: float,
    away_x: float,
    away_t: float,
    text: str,
    offset: float,
    character_width: float = LABEL_CHARACTER_WIDTH,
    height: float = LABEL_HEIGHT,
    x_range: tuple[float, float] | None = None,
    t_range: tuple[float, float] | None = None,
) -> tuple[float, float]:
    """Return where to anchor a label so its text sits ``offset`` away from (x, t), in the direction (away_x, away_t).

    A label's position is its text's top-left corner, so a label placed to
    the left is shifted by its width, and one placed above by its height,
    for the text itself to sit on that side. With the view's ``x_range``
    and ``t_range`` ((min, max) each), the whole label is kept inside the
    view.
    """
    norm = math.hypot(away_x, away_t) or 1.0
    away_x, away_t = away_x / norm, away_t / norm
    width = label_width(text, character_width)
    label_x = x + offset * away_x
    label_t = t + offset * away_t
    if away_x < 0:
        label_x -= width
    if away_t > 0:
        label_t += height
    if x_range is not None:
        label_x = min(max(label_x, x_range[0] + 0.05), x_range[1] - width)
    if t_range is not None:
        label_t = min(max(label_t, t_range[0] + height), t_range[1] - 0.05)
    return label_x, label_t


def growing_polyline(
    points: list[tuple[float, float]],
    progress: float,
    color=BLACK,
    opacity: float = 1.0,
    thickness: int = WORLDLINE_THICKNESS,
) -> tuple[list[LineSegment], tuple[float, float], int]:
    """Return the segments of the polyline through ``points``, drawn from its start up to ``progress`` (0..1), its tip, and how many segments are complete.

    ``progress`` runs evenly over the segments, so for points equally spaced
    in proper time it is the fraction of the proper time drawn. The segment
    being drawn grows from its start.
    """
    count = len(points) - 1
    drawn = progress * count
    segments = []
    tip = points[0]
    for index in range(count):
        fraction = min(drawn - index, 1.0)
        if fraction <= 0.0:
            break
        (x0, t0), (x1, t1) = points[index], points[index + 1]
        tip = (x0 + fraction * (x1 - x0), t0 + fraction * (t1 - t0))
        segments.append(LineSegment(x0, t0, *tip, color=color, thickness=thickness, opacity=opacity))
    # A hair of tolerance, so a segment completed at the frame is counted.
    return segments, tip, min(math.floor(drawn + 1e-9), count)


def view_border_parameter(distance: float, view_extent: float) -> float:
    """Return the parameter at which a hyperbola at ``distance`` reaches the border of a square view spanning -view_extent..view_extent.

    That is where a*cosh(p), its larger coordinate, equals ``view_extent``.
    """
    return math.acosh(view_extent / distance)


def timelike_hyperbola(a: float, color=METRIC_TIME_COLOR, thickness=HYPERBOLA_THICKNESS, p_min: float = -2.0, p_max: float = 2.0, steps: int = 100, level: int = Level.PARAMETRIC_CURVES, fade_start: float = 0.0, fade_end: float = 0.0) -> ParametricCurve:
    return ParametricCurve(
        callback=lambda s: (a * math.sinh(s), a * math.cosh(s)),
        p_min=p_min,
        p_max=p_max,
        steps=steps,
        color=color,
        thickness=thickness,
        level=level,
        fade_start=fade_start,
        fade_end=fade_end,
    )


def spacelike_hyperbola(a: float, color=METRIC_SPACE_COLOR, thickness=HYPERBOLA_THICKNESS, p_min: float = -2.0, p_max: float = 2.0, steps: int = 100, level: int = Level.PARAMETRIC_CURVES, fade_start: float = 0.0, fade_end: float = 0.0) -> ParametricCurve:
    return ParametricCurve(
        callback=lambda s: (a * math.cosh(s), a * math.sinh(s)),
        p_min=p_min,
        p_max=p_max,
        steps=steps,
        color=color,
        thickness=thickness,
        level=level,
        fade_start=fade_start,
        fade_end=fade_end,
    )


def timelike_hyperbolas(distances, color=METRIC_TIME_COLOR, thickness=HYPERBOLA_THICKNESS, p_min: float = -2.0, p_max: float = 2.0, steps: int = 100, level: int = Level.PARAMETRIC_CURVES, fade_start: float = 0.0, fade_end: float = 0.0, view_extent: float | None = None) -> list[ParametricCurve]:
    """Return both branches (future and past) of the timelike hyperbola at each distance.

    With ``view_extent``, each hyperbola runs exactly to the border of the
    square view spanning -view_extent..view_extent, instead of over
    ``p_min``..``p_max``.
    """
    curves = []
    for distance in distances:
        if view_extent is not None:
            p_max = view_border_parameter(distance, view_extent)
            p_min = -p_max
        curves += [timelike_hyperbola(a, color, thickness, p_min, p_max, steps, level, fade_start, fade_end) for a in (distance, -distance)]
    return curves


def spacelike_hyperbolas(distances, color=METRIC_SPACE_COLOR, thickness=HYPERBOLA_THICKNESS, p_min: float = -2.0, p_max: float = 2.0, steps: int = 100, level: int = Level.PARAMETRIC_CURVES, fade_start: float = 0.0, fade_end: float = 0.0, view_extent: float | None = None) -> list[ParametricCurve]:
    """Return both branches (+x and -x) of the spacelike hyperbola at each distance.

    With ``view_extent``, each hyperbola runs exactly to the border of the
    square view spanning -view_extent..view_extent, instead of over
    ``p_min``..``p_max``.
    """
    curves = []
    for distance in distances:
        if view_extent is not None:
            p_max = view_border_parameter(distance, view_extent)
            p_min = -p_max
        curves += [spacelike_hyperbola(a, color, thickness, p_min, p_max, steps, level, fade_start, fade_end) for a in (distance, -distance)]
    return curves


def angle_mark(
    from_direction: tuple[float, float],
    to_direction: tuple[float, float],
    radius: float,
    vertex: tuple[float, float] = (0.0, 0.0),
    ticks: int = 0,
    color=BLACK,
    thickness: float = ANGLE_MARK_THICKNESS,
    opacity: float = 1.0,
    level: int = Level.PARAMETRIC_CURVES,
) -> tuple[ParametricCurve, list[LineSegment]]:
    """Return the mark of the angle at ``vertex`` between two directions: its arc, and its equal-angle ticks.

    The directions are (x, t) vectors, of any length, such as a worldline's
    or a light ray's; the arc, of ``radius`` in coordinate units, always
    turns the short way round from one to the other, whichever comes first,
    so it is never more than half a turn. ``ticks`` (0 to 3) short strokes
    across the arc's middle mark it as equal to another angle with as many,
    the geometry convention.

    The arc is a circle in coordinate units, so it looks round only in a
    diagram whose two axes have the same scale, as the series' all do.
    """
    start = math.atan2(from_direction[1], from_direction[0])
    # The turn to the second direction, the short way: wrapped to (-pi, pi].
    turn = math.pi - (math.pi - (math.atan2(to_direction[1], to_direction[0]) - start)) % (2 * math.pi)
    end = start + turn
    x0, t0 = vertex
    arc = ParametricCurve(
        callback=lambda angle: (x0 + radius * math.cos(angle), t0 + radius * math.sin(angle)),
        p_min=min(start, end),
        p_max=max(start, end),
        steps=40,
        color=color,
        thickness=thickness,
        level=level,
        opacity=opacity,
    )
    marks = []
    middle, gap = start + turn / 2, ANGLE_TICK_GAP / radius
    inner, outer = radius - ANGLE_TICK_LENGTH / 2, radius + ANGLE_TICK_LENGTH / 2
    for index in range(ticks):
        angle = middle + (index - (ticks - 1) / 2) * gap
        cos, sin = math.cos(angle), math.sin(angle)
        marks.append(
            LineSegment(x0 + inner * cos, t0 + inner * sin, x0 + outer * cos, t0 + outer * sin, color=color, thickness=thickness, opacity=opacity)
        )
    return arc, marks
