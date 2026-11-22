from __future__ import annotations

import math
from enum import Enum
from pathlib import Path

import dearpygui.dearpygui as dpg

from .geometry import FONT_DIR, LABEL_FONT_PATH, WHITE, with_opacity
from .levels import DEFAULT_LEVEL_COUNT, LevelNodes


class DiagramOrientation(Enum):
    """How the x and t axes are laid out on screen."""

    SPACETIME_X_INC_RIGHT = "spacetime_x_inc_right"
    """x is horizontal and increases rightward; t is vertical and increases upward."""

    SPACETIME_X_INC_LEFT = "spacetime_x_inc_left"
    """x is horizontal and increases leftward; t is vertical and increases upward.

    Used by the Schwarzschild examples, which put the horizon (small x) on
    the right and let the radial coordinate grow away from it to the left.
    """

    TIMESPACE_T_INC_RIGHT = "timespace_t_inc_right"
    """t is horizontal and increases rightward; x is vertical and increases upward."""


class Diagram:
    """Represents a spacetime diagram canvas using DearPyGui.

    ``x_range`` and ``t_range`` give the (min, max) coordinates visible on
    the canvas, e.g. ``x_range=(-5, 5)`` to center the origin horizontally.
    ``orientation`` selects the screen-space layout of the x and t axes (see
    ``DiagramOrientation``, and ``set_range`` for the exact transforms). The
    default, ``SPACETIME_X_INC_RIGHT``, is the usual textbook layout.

    The diagram draws into its own window, ``window_width`` by
    ``window_height`` pixels, placed at ``pos`` in the frame: the whole frame
    for a single animation, or one panel of a slide (see
    ``AnimationRenderer.add_diagram``). Whatever it draws is clipped to that
    window, so nothing escapes onto the rest of the slide.

    A root ``Observer`` passed to ``draw()`` is positioned relative to this
    ``Diagram`` itself, i.e. the ``Diagram`` acts as that observer's implicit
    parent frame; see ``Observer`` for how every other observer's (x, t) is
    interpreted relative to its own parent.

    ``level_count`` is the number of draw levels (see ``Level``): content at
    a lower level is drawn below content at a higher level, whichever
    observer it belongs to. The default covers the ``Level`` names; pass a
    larger count to use extra levels above them.
    """

    def __init__(
        self,
        window_width: int = 800,
        window_height: int = 800,
        pos: tuple[int, int] = (0, 0),
        diagram_margin: int = 10,
        x_range: tuple[float, float] = (0.0, 12.0),
        t_range: tuple[float, float] = (0.0, 12.0),
        orientation: DiagramOrientation = DiagramOrientation.SPACETIME_X_INC_RIGHT,
        background_color=WHITE,
        window_tag: str = "main_window",
        theme=None,
        font_registry=None,
        level_count: int = DEFAULT_LEVEL_COUNT,
        texture_registry: TextureRegistry | None = None,
        border_color=None,
    ):
        self.window_width = window_width
        self.window_height = window_height
        self.pos = pos
        # A thin frame around the window, e.g. to set an inset apart from the
        # diagram it sits on; none by default.
        self.border_color = border_color
        self.diagram_margin = diagram_margin
        self.diagram_width = window_width - diagram_margin
        self.diagram_height = window_height - diagram_margin
        self.background_color = background_color
        self.layer_counter = 0
        self.level_count = level_count
        self.window_tag = window_tag
        self.draw_list_tag = f"{self.window_tag}#diagramDrawList"
        self.theme = theme if theme is not None else self._create_default_theme()
        self.font_registry = font_registry if font_registry is not None else create_font_registry()
        # Created on the first picture drawn, unless shared by the animation.
        self._texture_registry = texture_registry
        self.orientation = orientation
        self.set_range(x_range, t_range)

        with dpg.window(
            # Without an explicit pos, Dear ImGui places a new window at
            # (60, 60), which shifts the whole diagram right and down and
            # leaves a black band along the top and left of every frame.
            pos=pos,
            width=self.window_width,
            height=self.window_height,
            no_title_bar=True,
            no_resize=True,
            no_move=True,
            # Dear ImGui's default minimum window size, about 100 pixels,
            # would spill a smaller diagram's window, e.g. a slide's
            # thumbnail, past its rectangle.
            min_size=(1, 1),
            no_scrollbar=True,
            no_scroll_with_mouse=True,
            tag=self.window_tag,
        ):
            with dpg.drawlist(width=self.window_width, height=self.window_height, tag=self.draw_list_tag):
                if self.theme is not None:
                    dpg.bind_item_theme(self.draw_list_tag, self.theme)
            if self.theme is not None:
                dpg.bind_item_theme(self.window_tag, self.theme)

    def _create_default_theme(self):
        """Create the standard white canvas theme used by animations."""
        with dpg.theme() as default_theme:
            with dpg.theme_component(dpg.mvAll):
                dpg.add_theme_style(dpg.mvStyleVar_WindowPadding, 0, 0)
                dpg.add_theme_style(dpg.mvStyleVar_WindowBorderSize, 0 if self.border_color is None else 1)
                dpg.add_theme_color(dpg.mvThemeCol_WindowBg, self.background_color)
                if self.border_color is not None:
                    dpg.add_theme_color(dpg.mvThemeCol_Border, self.border_color)
        return default_theme

    def frame_pixels(self, x: float, t: float) -> tuple[float, float]:
        """Return where the event (x, t) of this diagram lands in the frame, in pixels from its top-left corner, e.g. to place an inset over it."""
        m = self.transform_matrix
        # DearPyGui's matrices are column-major: element (row i, column j) is m[j * 4 + i].
        local_x = m[0] * x + m[4] * t + m[12]
        local_y = m[1] * x + m[5] * t + m[13]
        return self.pos[0] + local_x, self.pos[1] + local_y

    def set_range(self, x_range: tuple[float, float], t_range: tuple[float, float]):
        """Set the visible coordinate ranges and rebuild the coordinate-to-pixel transform.

        Can be called between frames to pan or zoom. Every branch first
        shifts (x_min, t_min) to the local origin, scales local units to
        pixels, orients the axes, then translates so that (x_min, t_min)
        lands in a corner of the drawable area. Screen pixels grow rightward
        and *downward*, so t (or x, when vertical) must be negated to grow
        upward:

        - ``SPACETIME_X_INC_RIGHT``: negate t only, anchored at the
          bottom-left corner.
        - ``SPACETIME_X_INC_LEFT``: rotate by pi (negating both axes),
          anchored at the bottom-right corner.
        - ``TIMESPACE_T_INC_RIGHT``: rotate by pi/2 anchored at the
          bottom-left corner, with the scale factors swapped (scale_x feeds
          the pixel *height*, scale_t the pixel *width*), so t grows
          rightward and x grows upward.
        """
        (x_min, x_max), (t_min, t_max) = x_range, t_range
        if x_max <= x_min or t_max <= t_min:
            raise ValueError(f"Empty range: x_range={x_range}, t_range={t_range}.")
        self.x_range = x_range
        self.t_range = t_range
        # Width of each visible range, in coordinate units.
        self.scale_x = scale_x = x_max - x_min
        self.scale_t = scale_t = t_max - t_min
        # Half-length of the grid and axes that observers draw around their
        # own origin: enough to cover the whole visible range from anywhere
        # inside it.
        self.x_extent = math.ceil(max(scale_x, abs(x_min), abs(x_max)))
        self.t_extent = math.ceil(max(scale_t, abs(t_min), abs(t_max)))
        if self.orientation is DiagramOrientation.SPACETIME_X_INC_RIGHT:
            self.transform_matrix = (
                dpg.create_translation_matrix([self.diagram_margin, self.window_height - self.diagram_margin, 0])
                * dpg.create_scale_matrix([self.diagram_width / scale_x, -self.diagram_height / scale_t, 1])
            )
        elif self.orientation is DiagramOrientation.TIMESPACE_T_INC_RIGHT:
            self.transform_matrix = (
                dpg.create_translation_matrix([self.diagram_margin, self.window_height - self.diagram_margin, 0])
                * dpg.create_rotation_matrix(math.pi / 2, [0, 0, -1])
                * dpg.create_scale_matrix([self.diagram_height / scale_x, self.diagram_width / scale_t, 1])
            )
        else:
            self.transform_matrix = (
                dpg.create_translation_matrix([self.window_width - self.diagram_margin, self.window_height - self.diagram_margin, 0])
                * dpg.create_rotation_matrix(math.pi, [0, 0, -1])
                * dpg.create_scale_matrix([self.diagram_width / scale_x, self.diagram_height / scale_t, 1])
            )
        self.transform_matrix = self.transform_matrix * dpg.create_translation_matrix([-x_min, -t_min, 0])

    def set_frame(self, pos: tuple[int, int], size: tuple[int, int]) -> None:
        """Move and resize the diagram's window to ``size`` (width, height) pixels at ``pos``, keeping its ranges.

        Can be called between frames, e.g. to lift a slide's panel a little
        when the narration turns to it. What the diagram draws scales with
        it; label text keeps its size.
        """
        self.pos = pos
        self.window_width, self.window_height = size
        self.diagram_width = self.window_width - self.diagram_margin
        self.diagram_height = self.window_height - self.diagram_margin
        dpg.configure_item(self.window_tag, pos=pos, width=self.window_width, height=self.window_height)
        dpg.configure_item(self.draw_list_tag, width=self.window_width, height=self.window_height)
        self.set_range(self.x_range, self.t_range)

    def set_visible(self, visible: bool) -> None:
        """Show or hide the diagram's window, frame and background included."""
        dpg.configure_item(self.window_tag, show=visible)

    def draw(self, observer):
        old_layer_tag = self.current_diagram_layer_tag()
        self.layer_counter += 1

        with dpg.draw_layer(tag=self.current_diagram_layer_tag(), parent=self.draw_list_tag, show=False):
            level_nodes = LevelNodes(self.current_diagram_node_tag(), self.current_diagram_layer_tag(), self.transform_matrix, self.level_count)
            level_nodes.create_all()
            for line in observer.draw_in_parent(level_nodes, self):
                dpg.draw_arrow(
                    [line.x1, line.t1],
                    [line.x0, line.t0],
                    color=with_opacity(line.color, line.opacity),
                    thickness=line.thickness,
                    size=line.arrow_size,
                    parent=level_nodes.get(line.level),
                )
        dpg.delete_item(old_layer_tag)
        dpg.configure_item(self.current_diagram_layer_tag(), show=True)

    @property
    def texture_registry(self) -> TextureRegistry:
        """The textures of the pictures drawn in this diagram."""
        if self._texture_registry is None:
            self._texture_registry = TextureRegistry()
        return self._texture_registry

    def current_diagram_layer_tag(self):
        return f"{self.window_tag}#diagramLayer{self.layer_counter}"

    def current_diagram_node_tag(self):
        return f"{self.window_tag}#diagramNode{self.layer_counter}"


def create_font_registry():
    """Load the bundled label fonts when the project font assets are present; return them, or None for DearPyGui's default font.

    The regular font is Inter's variable font at its default weight; the bold
    one, Inter-Bold.ttf, a static instance of it at weight 700 (made with
    fontTools' instancer), as DearPyGui cannot choose a variable font's
    weight. Load them once per animation and share them between its
    diagrams.

    DearPyGui loads each character a label needs, Greek letters and arrows
    as well as Latin letters, so labels and key points can write, say,
    "Δt = 1" or "→".
    """
    font_path = LABEL_FONT_PATH
    bold_path = FONT_DIR / "Inter-Bold.ttf"
    if not font_path.exists():
        print(f"Warning: bundled label font not found at {font_path}; using DearPyGui's default font.")
        return None
    print(f"Loaded bundled label font: {font_path}")
    with dpg.font_registry():
        label_font = _add_font(font_path)
        # Without the bold font, bold labels fall back on the regular one.
        bold_font = _add_font(bold_path) if bold_path.exists() else label_font
        return _FontRegistry(label_font=label_font, bold_font=bold_font)


def _add_font(path: Path):
    """Load the font at ``path`` into the current font registry; return it."""
    return dpg.add_font(str(path), 30)


class _FontRegistry:
    def __init__(self, label_font, bold_font):
        self.label_font = label_font
        self.bold_font = bold_font

    def font_for(self, label):
        """Return the font to draw ``label`` in: its own, else the bold or regular label font."""
        if label.font is not None:
            return label.font
        return self.bold_font if label.bold else self.label_font


class TextureRegistry:
    """The textures of the pictures an animation draws, each loaded from its file the first time it is drawn.

    Create it once per animation, after DearPyGui's context, and share it
    between the slide and its diagrams.
    """

    def __init__(self):
        self.registry = dpg.add_texture_registry()
        self.textures: dict[Path, tuple[int | str, int, int]] = {}

    def texture(self, path: Path) -> tuple[int | str, int, int]:
        """Return the texture of the picture at ``path``, with its width and height in pixels, loading it the first time."""
        if path not in self.textures:
            if not path.exists():
                hint = " Run course/scripts/generate_formulas.py (or your own) to render the formulas." if path.parent.name == "picture-gen" else ""
                raise FileNotFoundError(f"Picture not found: {path}.{hint}")
            width, height, _channels, data = dpg.load_image(str(path))
            texture = dpg.add_static_texture(width, height, data, parent=self.registry)
            self.textures[path] = (texture, width, height)
        return self.textures[path]
