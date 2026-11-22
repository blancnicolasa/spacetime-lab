from __future__ import annotations

import copy
import itertools

import dearpygui.dearpygui as dpg
import numpy as np

from .diagram import DiagramOrientation
from .geometry import (
    BLACK,
    BLUE,
    COORDINATES_TEXT_SIZE,
    DARK_GREY,
    LABEL_TEXT_SIZE,
    LIGHT_GREY,
    LIGHT_CONE_THICKNESS,
    METRIC_SPACE_COLOR,
    METRIC_TIME_COLOR,
    MID_GREY,
    RED,
    ARROW_SIZE,
    MARKER_SIZE,
    VECTOR_THICKNESS,
    WORLDLINE_THICKNESS,
    Label,
    LineSegment,
    ParametricCurve,
    Picture,
    Polygon,
    label_character_width,
    label_width,
    spacelike_hyperbolas,
    timelike_hyperbolas,
    with_opacity,
)
from .animation import smoothstep
from .latex_text import is_latex, scale_for, text_image, top_margin_pixels
from .levels import Level, LevelNodes
from .schwarzschild import reverse_metric_curves, schwarzschild_g00
from .transforms import (
    create_double_shear_transform,
    create_hyperbolic_rotation_transform,
    create_rotation_transform,
    create_schwarzschild_transform,
    create_shear_transform,
)


# Numbers every draw of every observer, so the DearPyGui tags built from it
# stay unique even when several Observer instances share a tag (e.g. a fresh
# per-step observer drawn while an older one with the same tag is still on
# screen from the previous frame).
_draw_counter = itertools.count(1)

# Screen gap between a grid line and the coordinate label that starts beside it.
GRID_COORDINATE_GAP_PX = 5
# How far an observer's grid reaches, as a multiple of the view's extent, in
# its own coordinates (see Observer.draw_grid).
GRID_REACH = 5


class Observer:
    """Represents an observer in a spacetime diagram: a local frame that can be nested.

    Coordinates and parent frames: an observer's ``x``/``t`` are a position
    relative to its *parent's* frame, not absolute screen or "world"
    coordinates. For a top-level observer passed to ``Diagram.draw()``, the
    implicit parent is the ``Diagram`` itself (see its class docstring for
    the screen-space convention that ultimately applies). For a sub-observer
    (added to another observer's ``sub_observers``), the parent is that
    other observer, and nesting composes: a chain of translations and boosts
    is applied on the way out to the root.

    Local content: anything you attach directly to an observer --
    ``parametric_curves``, ``line_segments``, the tips of the proper-time /
    proper-distance vectors (fixed at local (0, 1) and (1, 0)) -- must be
    expressed in *that observer's own local frame*, not pre-translated into
    its parent's coordinates. The single combined transform
    (``translation_matrix * boost_matrix``) is applied once, uniformly, to
    everything attached to the observer. Baking a parent-frame position into
    locally-attached content double-applies that position once the
    observer's own translation is composed on top of it.

    ``boost_matrix`` is a general 4x4 local-to-parent transform, not only a
    Lorentz boost -- despite the name and the ``set_*_transform`` method
    names below, it can be assigned any matrix (see
    ``set_schwarzschild_transform`` for another built-in example, or assign
    ``boost_matrix`` directly for a custom one).

    Redrawing: an ``Observer`` is meant to be mutated and redrawn every
    frame of an animation (change its attributes, e.g. ``boost`` or
    ``show_parametric_curves``, then call ``draw_in_parent`` again, directly
    or via ``Diagram.draw``) -- it is not a build-once, draw-once object.
    Note that any container attribute you rebuild each frame (most commonly
    ``sub_observers`` or ``labels``) must include everything you still want
    visible: nothing here remembers what was in that list last frame, so
    leaving an observer out silently removes it rather than leaving it as it
    was.

    Draw order: every element is drawn at a draw level (see ``Level``),
    and levels apply across the whole diagram: everything at a lower level
    is drawn below everything at a higher level, whichever observer it
    belongs to. The ``*_level`` arguments set the level of this observer's
    own elements (grid, axes, light cone, ...); parametric curves, labels,
    pictures and line segments each carry their own ``level``. Within one level, an
    observer's content is drawn before its sub-observers' content.

    Proper-time and proper-distance vectors are not drawn in the observer's
    frame: they are transformed out to the diagram's frame (so shears and
    boosts don't distort their arrow heads) and drawn by the ``Diagram`` at
    their level, with arrowheads of ``vector_arrow_size``, in coordinate
    units: an animation zooming its view scales it with the view, to keep
    the arrowheads one size on screen.

    Opacity: ``opacity`` (0..1) fades the observer as a whole, and it
    multiplies down the tree, so fading an observer fades its sub-observers
    too. It is combined with the opacity of each element: the
    ``proper_*_vector_opacity`` arguments, and the ``opacity`` carried by
    parametric curves, labels, pictures and line segments. Fading uses true alpha:
    whatever is drawn below a half-faded element shows through it. An
    element whose combined opacity is 0 is not drawn at all.
    """

    def __init__(
        self,
        tag,
        x: float = 0.0,
        t: float = 0.0,
        boost: float = 0.0,
        show_observer_position_mark: bool = False,
        observer_position_mark_color=BLACK,
        observer_position_mark_size=MARKER_SIZE,
        show_grid: bool = False,
        show_grid_coordinates: bool = False,
        show_time_grid_coordinates: bool = True,
        show_spatial_grid_coordinates: bool = True,
        coordinates_text_size: int = COORDINATES_TEXT_SIZE,
        grid_coordinates_color=MID_GREY,
        x_coordinates_below_axis: bool = False,
        grid_color=LIGHT_GREY,
        grid_thickness: int = 1,
        show_axis_names: bool = False,
        time_axis_name: str = "t",
        spatial_axis_name: str = "x",
        axis_names_color=BLACK,
        show_time_axis: bool = False,
        show_time_axis_ticks: bool = False,
        time_axis_color=DARK_GREY,
        time_axis_thickness: int = WORLDLINE_THICKNESS,
        time_axis_tick_mark_size: int = MARKER_SIZE,
        time_axis_tick_color=None,
        show_spatial_axis: bool = False,
        show_spatial_axis_ticks: bool = False,
        spatial_axis_color=DARK_GREY,
        spatial_axis_thickness: int = WORLDLINE_THICKNESS,
        spatial_axis_tick_mark_size: int = MARKER_SIZE,
        spatial_axis_tick_color=None,
        show_proper_time_vector: bool = False,
        proper_time_vector_color=BLUE,
        proper_time_vector_thickness: int = VECTOR_THICKNESS,
        show_proper_distance_vector: bool = False,
        proper_distance_vector_color=BLUE,
        proper_distance_vector_thickness: int = VECTOR_THICKNESS,
        sub_observers=None,
        parametric_curves: list[ParametricCurve] | None = None,
        show_parametric_curves: bool = True,
        labels: list[Label] | None = None,
        show_labels: bool = True,
        pictures: list[Picture] | None = None,
        show_pictures: bool = True,
        line_segments=None,
        show_line_segments: bool = False,
        polygons: list[Polygon] | None = None,
        show_light_cone: bool = False,
        light_cone_color=LIGHT_GREY,
        light_cone_thickness: int = LIGHT_CONE_THICKNESS,
        grid_level: int = Level.GRID,
        grid_coordinates_level: int = Level.GRID_COORDINATES,
        spatial_axis_level: int = Level.AXES,
        time_axis_level: int = Level.AXES,
        light_cone_level: int = Level.LIGHT_CONE,
        observer_position_mark_level: int = Level.POSITION_MARK,
        proper_time_vector_level: int = Level.VECTORS,
        proper_distance_vector_level: int = Level.VECTORS,
        opacity: float = 1.0,
        proper_time_vector_opacity: float = 1.0,
        proper_distance_vector_opacity: float = 1.0,
        vector_arrow_size: float = ARROW_SIZE,
    ):
        self.tag = tag
        self.boost = boost
        self.show_observer_position_mark = show_observer_position_mark
        self.observer_position_mark_color = observer_position_mark_color
        self.observer_position_mark_size = observer_position_mark_size
        self.show_grid = show_grid
        self.grid_color = grid_color
        self.show_grid_coordinates = show_grid_coordinates
        self.show_time_grid_coordinates = show_time_grid_coordinates
        self.show_spatial_grid_coordinates = show_spatial_grid_coordinates
        self.coordinates_text_size = coordinates_text_size
        self.grid_coordinates_color = grid_coordinates_color
        self.x_coordinates_below_axis = x_coordinates_below_axis
        self.grid_thickness = grid_thickness
        self.show_axis_names = show_axis_names
        self.time_axis_name = time_axis_name
        self.spatial_axis_name = spatial_axis_name
        self.axis_names_color = axis_names_color
        self.show_time_axis = show_time_axis
        self.show_time_axis_ticks = show_time_axis_ticks
        self.time_axis_color = time_axis_color
        self.time_axis_thickness = time_axis_thickness
        self.time_axis_tick_mark_size = time_axis_tick_mark_size
        self.time_axis_tick_color = time_axis_tick_color
        self.show_spatial_axis = show_spatial_axis
        self.show_spatial_axis_ticks = show_spatial_axis_ticks
        self.spatial_axis_color = spatial_axis_color
        self.spatial_axis_thickness = spatial_axis_thickness
        self.spatial_axis_tick_mark_size = spatial_axis_tick_mark_size
        self.spatial_axis_tick_color = spatial_axis_tick_color
        self.show_proper_time_vector = show_proper_time_vector
        self.proper_time_vector_color = proper_time_vector_color
        self.proper_time_vector_thickness = proper_time_vector_thickness
        self.show_proper_distance_vector = show_proper_distance_vector
        self.proper_distance_vector_color = proper_distance_vector_color
        self.proper_distance_vector_thickness = proper_distance_vector_thickness
        self.sub_observers = [] if sub_observers is None else sub_observers
        self.parametric_curves = [] if parametric_curves is None else parametric_curves
        self.show_parametric_curves = show_parametric_curves
        self.labels = [] if labels is None else labels
        self.show_labels = show_labels
        self.pictures = [] if pictures is None else pictures
        self.show_pictures = show_pictures
        self.line_segments = [] if line_segments is None else line_segments
        self.show_line_segments = show_line_segments
        self.polygons = [] if polygons is None else polygons
        self.show_light_cone = show_light_cone
        self.light_cone_color = light_cone_color
        self.light_cone_thickness = light_cone_thickness
        self.grid_level = grid_level
        self.grid_coordinates_level = grid_coordinates_level
        self.spatial_axis_level = spatial_axis_level
        self.time_axis_level = time_axis_level
        self.light_cone_level = light_cone_level
        self.observer_position_mark_level = observer_position_mark_level
        self.proper_time_vector_level = proper_time_vector_level
        self.proper_distance_vector_level = proper_distance_vector_level
        self.opacity = opacity
        self.proper_time_vector_opacity = proper_time_vector_opacity
        self.proper_distance_vector_opacity = proper_distance_vector_opacity
        self.vector_arrow_size = vector_arrow_size
        self.layer_counter = 0
        self.set_pos(x, t)
        self.set_shear_transform(boost)

    def set_pos(self, x, t):
        self.x = x
        self.t = t
        self.translation_matrix = dpg.create_translation_matrix([self.x, self.t, 0, 1])

    def set_shear_transform(self, boost: float):
        self.boost = boost
        self.boost_matrix = create_shear_transform(boost)

    def set_double_shear_transform(self, boost: float, scale: float = 1.0):
        self.boost = boost
        self.boost_matrix = create_double_shear_transform(boost, scale)

    def set_hyperbolic_transform(self, boost: float):
        self.boost = boost
        self.boost_matrix = create_hyperbolic_rotation_transform(boost)

    def set_rotation_transform(self, angle: float):
        self.boost = angle
        self.boost_matrix = create_rotation_transform(angle)

    def set_schwarzschild_transform(self, boost: float, x0: float, horizon_x: float = 1.0):
        """Boost this observer within its local tetrad at Schwarzschild-like coordinate x0.

        x0 is this observer's own coordinate (not necessarily its parent's
        local x -- pass whatever coordinate the metric should be evaluated
        at), used only to look up the local metric scale; it does not change
        ``self.x``. See ``spacetime_lab.schwarzschild`` for the metric.
        """
        self.boost = boost
        g00 = schwarzschild_g00(x0, horizon_x)
        self.boost_matrix = create_schwarzschild_transform(boost, g00)

    def transform_point(self, x: float, t: float) -> tuple[float, float]:
        """Transform a point from this observer's frame to its parent frame."""
        transform = self.translation_matrix * self.boost_matrix
        transform_matrix = np.array(self._to_matrix(transform), dtype=float)
        point = np.matmul(transform_matrix, [[x], [t], [0.0], [1.0]])
        return point[0, 0], point[1, 0]

    def current_root_node_tag(self):
        return f"{self.tag}#draw{self.layer_counter}"

    def draw_in_parent(self, parent_nodes: LevelNodes, diagram, parent_opacity: float = 1.0):
        """Draw this observer and its sub-observers into ``parent_nodes``, the parent frame's level nodes.

        ``parent_opacity`` is the combined opacity of the parent observers.
        Returns the proper-time / proper-distance vectors of this observer
        and its sub-observers, transformed into the parent's frame, for the
        caller to draw.
        """
        self.diagram = diagram
        self.drawn_opacity = parent_opacity * self.opacity
        if self.drawn_opacity <= 0.0:
            return []
        self.layer_counter = next(_draw_counter)
        transform = self.translation_matrix * self.boost_matrix
        nodes = LevelNodes(self.current_root_node_tag(), parent_nodes, transform, parent_nodes.level_count)
        vectors = []

        if self.show_grid:
            with dpg.draw_node(parent=nodes.get(self.grid_level)):
                self.draw_grid()
        if self.show_grid_coordinates:
            with dpg.draw_node(parent=nodes.get(self.grid_coordinates_level)):
                self.draw_grid_coordinates()
        if self.show_spatial_axis:
            with dpg.draw_node(parent=nodes.get(self.spatial_axis_level)):
                self.draw_spatial_axis()
        if self.show_time_axis:
            with dpg.draw_node(parent=nodes.get(self.time_axis_level)):
                self.draw_time_axis()
        if self.show_light_cone:
            with dpg.draw_node(parent=nodes.get(self.light_cone_level)):
                self.draw_light_cone()
        if self.show_observer_position_mark:
            mark_color = self._faded(self.observer_position_mark_color)
            dpg.draw_circle(
                [0, 0],
                radius=self.observer_position_mark_size,
                color=mark_color,
                fill=mark_color,
                parent=nodes.get(self.observer_position_mark_level),
            )
        if self.polygons:
            self.draw_polygons(nodes)
        if self.show_parametric_curves:
            self.draw_parametric_curves(nodes)
        if self.show_labels:
            self.draw_labels(nodes)
        if self.show_axis_names:
            self.draw_labels(nodes, self.axis_names())
        if self.show_pictures:
            self.draw_pictures(nodes)
        if self.show_line_segments:
            self.draw_line_segments(nodes)

        transform_matrix = np.array(self._to_matrix(transform), dtype=float)
        if self.show_proper_time_vector and self.proper_time_vector_opacity > 0.0:
            vectors.append(
                self._transformed_vector(
                    transform_matrix,
                    0.0,
                    1.0,
                    self.proper_time_vector_color,
                    self.proper_time_vector_thickness,
                    self.proper_time_vector_level,
                    self.drawn_opacity * self.proper_time_vector_opacity,
                    self.vector_arrow_size,
                )
            )
        if self.show_proper_distance_vector and self.proper_distance_vector_opacity > 0.0:
            vectors.append(
                self._transformed_vector(
                    transform_matrix,
                    1.0,
                    0.0,
                    self.proper_distance_vector_color,
                    self.proper_distance_vector_thickness,
                    self.proper_distance_vector_level,
                    self.drawn_opacity * self.proper_distance_vector_opacity,
                    self.vector_arrow_size,
                )
            )

        for sub_observer in self.sub_observers:
            if sub_observer is self:
                raise ValueError("An observer cannot be its own sub-observer.")
            for line in sub_observer.draw_in_parent(nodes, diagram, self.drawn_opacity):
                line_copy = copy.copy(line)
                p0 = np.matmul(transform_matrix, [[line_copy.x0], [line_copy.t0], [0], [1]])
                line_copy.x0 = p0[0, 0]
                line_copy.t0 = p0[1, 0]
                p1 = np.matmul(transform_matrix, [[line_copy.x1], [line_copy.t1], [0], [1]])
                line_copy.x1 = p1[0, 0]
                line_copy.t1 = p1[1, 0]
                vectors.append(line_copy)

        return vectors

    @staticmethod
    def _transformed_vector(transform_matrix, x1, t1, color, thickness, level, opacity, arrow_size):
        p0 = np.matmul(transform_matrix, [[0.0], [0.0], [0.0], [1.0]])
        p1 = np.matmul(transform_matrix, [[x1], [t1], [0.0], [1.0]])
        return LineSegment(
            x0=p0[0, 0],
            t0=p0[1, 0],
            x1=p1[0, 0],
            t1=p1[1, 0],
            color=color,
            thickness=thickness,
            arrow_size=arrow_size,
            level=level,
            opacity=opacity,
        )

    def _faded(self, color, opacity: float = 1.0):
        """Return ``color`` faded by this draw's combined opacity times ``opacity``."""
        return with_opacity(color, self.drawn_opacity * opacity)

    @staticmethod
    def _to_matrix(transform):
        out = []
        for i in range(4):
            row = []
            for j in range(4):
                row.append(transform[j * 4 + i])
            out.append(row)
        return out

    def draw_time_axis(self):
        tick_color = self._faded(self.time_axis_tick_color if self.time_axis_tick_color is not None else self.time_axis_color)
        points = []
        for t in range(-self.diagram.t_extent - 1, self.diagram.t_extent + 1):
            points.append([0, t])
            if self.show_time_axis_ticks:
                dpg.draw_circle([0, t], radius=self.time_axis_tick_mark_size, color=tick_color, fill=tick_color)
        dpg.draw_polyline(points, color=self._faded(self.time_axis_color), thickness=self.time_axis_thickness)

    def draw_spatial_axis(self):
        tick_color = self._faded(self.spatial_axis_tick_color if self.spatial_axis_tick_color is not None else self.spatial_axis_color)
        points = []
        for x in range(-self.diagram.x_extent - 1, self.diagram.x_extent + 1):
            points.append([x, 0])
            if self.show_spatial_axis_ticks:
                dpg.draw_circle([x, 0], radius=self.spatial_axis_tick_mark_size, color=tick_color, fill=tick_color)
        dpg.draw_polyline(points, color=self._faded(self.spatial_axis_color), thickness=self.spatial_axis_thickness)

    def draw_grid(self):
        """Draw the observer's grid, one line per unit of its own coordinates.

        The grid reaches GRID_REACH times the view's extent, so that it still
        fills the view when a transformation compresses the observer's
        coordinates, as a double shear does along a light ray; the diagram
        clips what falls outside the view.
        """
        x_reach, t_reach = GRID_REACH * self.diagram.x_extent, GRID_REACH * self.diagram.t_extent
        for i in range(-x_reach - 1, x_reach + 1):
            vertical = [[i, j] for j in range(-t_reach - 1, t_reach + 1)]
            dpg.draw_polyline(vertical, color=self._faded(self.grid_color), thickness=self.grid_thickness)
        for i in range(-t_reach - 1, t_reach + 1):
            horizontal = [[j, i] for j in range(-x_reach - 1, x_reach + 1)]
            dpg.draw_polyline(horizontal, color=self._faded(self.grid_color), thickness=self.grid_thickness)

    def draw_grid_coordinates(self):
        """Draw an integer coordinate label along each axis: x along t=0, t along x=0.

        The t labels sit just beside the time axis (x=+0.3) and the x labels
        just above the spatial axis (t=+0.3).

        A label's position is the top-left corner of its text, so the labels
        along the horizontal axis would start right on their vertical grid
        line; they are nudged ``GRID_COORDINATE_GAP_PX`` pixels rightward on
        screen, whichever local direction that is in the diagram's
        orientation.

        ``x_coordinates_below_axis`` hangs the x labels just below the
        spatial axis (t < 0) instead of above it. ``show_time_grid_coordinates``
        and ``show_spatial_grid_coordinates`` turn off the t or x labels, e.g.
        to show each axis's labels from separate observers, fading in at
        different times.
        """
        offset = 0.3
        pixels_per_unit_x = self.diagram.diagram_width / self.diagram.scale_x
        pixels_per_unit_t = self.diagram.diagram_width / self.diagram.scale_t
        x_label_t = -GRID_COORDINATE_GAP_PX * self.diagram.scale_t / self.diagram.diagram_height if self.x_coordinates_below_axis else offset
        x_gap = t_gap = 0.0
        if self.diagram.orientation is DiagramOrientation.SPACETIME_X_INC_RIGHT:
            x_gap = GRID_COORDINATE_GAP_PX / pixels_per_unit_x
        elif self.diagram.orientation is DiagramOrientation.SPACETIME_X_INC_LEFT:
            x_gap = -GRID_COORDINATE_GAP_PX / pixels_per_unit_x
        else:
            t_gap = GRID_COORDINATE_GAP_PX / pixels_per_unit_t
        if self.show_spatial_grid_coordinates:
            for x in range(-self.diagram.x_extent - 1, self.diagram.x_extent + 1):
                self._draw_grid_coordinate_text([x + x_gap, x_label_t], str(x))
        if self.show_time_grid_coordinates:
            for t in range(-self.diagram.t_extent - 1, self.diagram.t_extent + 1):
                self._draw_grid_coordinate_text([offset, t + t_gap], str(t))

    def _draw_grid_coordinate_text(self, pos, text):
        text_id = dpg.draw_text(pos=pos, size=self.coordinates_text_size, text=text, color=self._faded(self.grid_coordinates_color))
        if self.diagram.font_registry is not None:
            dpg.bind_item_font(text_id, self.diagram.font_registry.label_font)

    def draw_light_cone(self):
        m = max(self.diagram.x_extent, self.diagram.t_extent)
        ray_pairs = [
            [[i, i] for i in range(0, m)],
            [[-i, -i] for i in range(0, m)],
            [[i, -i] for i in range(0, m)],
            [[-i, i] for i in range(0, m)],
        ]
        for ray in ray_pairs:
            dpg.draw_polyline(ray, color=self._faded(self.light_cone_color), thickness=self.light_cone_thickness)

    def draw_parametric_curves(self, nodes: LevelNodes):
        for curve in self.parametric_curves:
            points = curve.points()
            if not points or curve.opacity <= 0.0:
                continue
            parent = nodes.get(curve.level)
            factors = curve.fade_factors(points)
            opaque = [i for i, factor in enumerate(factors) if factor >= 1.0]
            # The fully opaque middle is one polyline; each fading end is
            # drawn segment by segment, as a polyline has a single color.
            # The segments are two-point polylines rather than lines:
            # DearPyGui shifts lines by half a pixel but not polylines, which
            # would leave a visible step where the fade begins.
            first, last = (opaque[0], opaque[-1]) if opaque else (len(points) - 1, len(points) - 1)
            if last > first:
                color = self._faded(curve.color, curve.opacity)
                dpg.draw_polyline(points[first : last + 1], color=color, thickness=curve.thickness, parent=parent)
            for i in [*range(first), *range(last, len(points) - 1)]:
                segment_opacity = curve.opacity * (factors[i] + factors[i + 1]) / 2
                if segment_opacity > 0.0:
                    color = self._faded(curve.color, segment_opacity)
                    dpg.draw_polyline([points[i], points[i + 1]], color=color, thickness=curve.thickness, parent=parent)

    def axis_names(self) -> list[Label]:
        """Return the axes' names, with their units, e.g. ``t [yr]`` and ``x [ly]``: time's just left of the time axis at its top, space's just below the space axis at its right end.

        They are placed for the series' standard orientation, x to the right
        and t up, in the view's coordinates, so they suit a root observer.
        When the x values hang below the space axis
        (``x_coordinates_below_axis``), space's name hangs below them.
        """
        (_, x_max), (_, t_max) = self.diagram.x_range, self.diagram.t_range
        character_width = label_character_width(self.diagram.x_range)
        gap = 0.15
        space_name_t = -gap
        if self.show_grid_coordinates and self.show_spatial_grid_coordinates and self.x_coordinates_below_axis:
            space_name_t -= self.coordinates_text_size * self.diagram.scale_t / self.diagram.diagram_height
        return [
            Label(-gap - label_width(self.time_axis_name, character_width), t_max - gap, self.time_axis_name, color=self.axis_names_color),
            Label(x_max - gap - label_width(self.spatial_axis_name, character_width), space_name_t, self.spatial_axis_name, color=self.axis_names_color),
        ]

    def draw_labels(self, nodes: LevelNodes, labels: list[Label] | None = None):
        """Draw this observer's labels, or ``labels``: as DearPyGui text, or, for text with ``$`` math, as its LaTeX image (see ``latex_text``)."""
        for label in self.labels if labels is None else labels:
            if label.opacity <= 0.0:
                continue
            if is_latex(label.text):
                # Its image, drawn like a picture, its text where DearPyGui's
                # would be, its color's own alpha fading it too.
                alpha = (label.color[3] / 255) if len(label.color) > 3 else 1.0
                self._draw_image(
                    nodes,
                    text_image(label.text, tuple(label.color[:3]), label.bold),
                    label.x,
                    label.t,
                    scale=scale_for(label.text_size),
                    opacity=label.opacity * alpha,
                    level=label.level,
                    align_right=label.align_right,
                    lift=top_margin_pixels(label.text_size),
                )
                continue
            label_id = dpg.draw_text(
                pos=[label.x, label.t],
                size=label.text_size,
                text=label.text,
                color=self._faded(label.color, label.opacity),
                parent=nodes.get(label.level),
            )
            if self.diagram.font_registry is not None:
                dpg.bind_item_font(label_id, self.diagram.font_registry.font_for(label))
            elif label.font is not None:
                dpg.bind_item_font(label_id, label.font)

    def draw_pictures(self, nodes: LevelNodes):
        """Draw this observer's pictures, each anchored at its (x, t) in this frame, upright and at its own size in pixels.

        DearPyGui transforms a picture's two corners like any points, which
        would stretch, shear or flip it with the frame. So the anchor is
        taken to the diagram's pixels through the frame's full transform,
        the corners are laid out there, and then taken back into the frame,
        for the transform to bring them exactly where they belong.
        """
        for picture in self.pictures:
            if picture.opacity <= 0.0:
                continue
            self._draw_image(
                nodes, picture.path, picture.x, picture.y,
                scale=picture.scale, opacity=picture.opacity, level=picture.level, align_right=picture.align_right,
            )

    def _draw_image(
        self, nodes: LevelNodes, path, x: float, t: float, scale: float, opacity: float, level: int, align_right: bool = False, lift: float = 0.0,
    ):
        """Draw the image at ``path`` anchored at (x, t) in this frame, upright, ``scale`` times its size in pixels, ``lift`` pixels higher.

        See ``draw_pictures``: the anchor is taken to the diagram's pixels,
        the corners laid out there and taken back into the frame.
        """
        to_pixels = np.array(self._to_matrix(nodes.matrix()), dtype=float)
        to_frame = np.linalg.inv(to_pixels)
        texture, width, height = self.diagram.texture_registry.texture(path)
        left, top = (to_pixels @ [x, t, 0.0, 1.0])[:2]
        top -= lift
        if align_right:
            left -= width * scale
        corners = [
            to_frame @ [left, top, 0.0, 1.0],
            to_frame @ [left + width * scale, top + height * scale, 0.0, 1.0],
        ]
        dpg.draw_image(
            texture,
            list(corners[0][:2]),
            list(corners[1][:2]),
            # The opacity fades the image through its tint's alpha.
            color=self._faded([255, 255, 255], opacity),
            parent=nodes.get(level),
        )

    def draw_polygons(self, nodes: LevelNodes):
        """Draw ``polygons``, filled, without outline, each at its level."""
        for polygon in self.polygons:
            if polygon.opacity <= 0.0:
                continue
            fill = self._faded(polygon.fill, polygon.opacity)
            points = [list(point) for point in polygon.points]
            dpg.draw_polygon(points + [points[0]], color=[0, 0, 0, 0], fill=fill, thickness=0, parent=nodes.get(polygon.level))

    def draw_line_segments(self, nodes: LevelNodes):
        for line in self.line_segments:
            if line.opacity <= 0.0:
                continue
            parent = nodes.get(line.level)
            color = self._faded(line.color, line.opacity)
            if line.arrow_size > 0.0:
                dpg.draw_arrow([line.x1, line.t1], [line.x0, line.t0], color=color, thickness=line.thickness, size=line.arrow_size, parent=parent)
            else:
                dpg.draw_line([line.x1, line.t1], [line.x0, line.t0], color=color, thickness=line.thickness, parent=parent)


def event_marker(
    tag,
    x: float,
    t: float,
    label: str | None = None,
    color=BLACK,
    label_x: float = 0.6,
    label_t: float = 0.2,
    text_size: int = LABEL_TEXT_SIZE,
    mark_size: int = MARKER_SIZE,
    mark_level: int = Level.VECTORS,
) -> Observer:
    """Return an observer that marks the event (x, t) with a dot and an optional label.

    ``label_x``/``label_t`` place the label's top-left corner relative to the
    event; the label shares the dot's color. ``mark_level`` is the draw level
    of the dot (see ``Level``): by default the top one, so the dot sits on
    top of the worldlines, curves and vectors through its event.
    """
    return Observer(
        tag=tag,
        x=x,
        t=t,
        show_observer_position_mark=True,
        observer_position_mark_color=color,
        observer_position_mark_size=mark_size,
        observer_position_mark_level=mark_level,
        labels=[] if label is None else [Label(label_x, label_t, label, text_size=text_size, color=color)],
    )


def rest_frame_observer(**kwargs) -> Observer:
    """Return a root observer tagged "rest_frame" showing the grid and both axes, with their values and names.

    The series always shows the axes' values and names (with their units);
    an animation passes its own, e.g. ``time_axis_name="t [yr]"``, and only
    turns them off (``show_grid_coordinates=False``, ``show_axis_names=False``)
    where it draws its own, e.g. to fade or pulse them.

    Any keyword argument is passed on to ``Observer`` and overrides these
    defaults.
    """
    options = {
        "tag": "rest_frame",
        "show_grid": True,
        "show_grid_coordinates": True,
        "show_time_axis": True,
        "show_spatial_axis": True,
        "show_axis_names": True,
    }
    options.update(kwargs)
    return Observer(**options)


def center_cross(color=BLACK, size: float = 0.15) -> list[LineSegment]:
    """Return the cross marking a metric's center: two short diagonals of half-width ``size``, in coordinate units, at the observer's origin.

    A cross rather than a dot, to stand out from the events; give it to the
    observer drawing the metric, as its ``line_segments``, so it follows the
    metric wherever it is centered.
    """
    return [LineSegment(-size, sign * -size, size, sign * size, color=color, level=Level.POSITION_MARK) for sign in (1, -1)]


def reverse_center_cross(color=BLACK, size: float = 0.15, gap: float = 0.03, thickness: float = 2) -> list[LineSegment]:
    """Return the mark of a reverse metric's center: a square of half-width ``size`` cut along its diagonals into four triangles, outlined, each pointing in.

    Toward its event, as the reverse metric measures: from other events to
    this one. Each triangle stands ``gap`` apart from the center, in
    coordinate units, so the gaps between them draw ``center_cross``'s
    diagonals, the metric's mark.
    """
    segments = []
    for ax, at in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        # The triangle on this side: its apex near the center, its base the
        # square's side, both moved out by the gap.
        apex = (ax * gap, at * gap)
        side = (ax * (size + gap), at * (size + gap))
        corner_a = (side[0] - at * size, side[1] - ax * size)
        corner_b = (side[0] + at * size, side[1] + ax * size)
        for start, end in ((apex, corner_a), (corner_a, corner_b), (corner_b, apex)):
            segments.append(LineSegment(*start, *end, color=color, thickness=thickness, level=Level.POSITION_MARK))
    return segments


def schwarzschild_reverse_metric_observer(
    tag: str,
    x0: float,
    t0: float,
    distances,
    extent: float,
    horizon_x: float = 1.0,
    show_center: bool = True,
    center_size: float = 0.15,
    center_gap: float = 0.03,
    **curve_style,
) -> Observer:
    """Return the reverse metric of the event (x0, t0), in Schwarzschild spacetime, as a layer centered on it.

    Its curves, one time pair and one space pair per distance in
    ``distances``, the events from which (x0, t0) lies that far, each
    measured with its own metric (see ``reverse_metric_curves``, which
    ``curve_style`` is passed on to), and its center, the cross with its
    triangles pointing in. Unlike the metric, it changes with x0: build one
    per event.
    """
    curves = reverse_metric_curves(x0, distances, extent, horizon_x, **curve_style)
    return Observer(
        tag=tag,
        x=x0,
        t=t0,
        show_parametric_curves=True,
        parametric_curves=curves,
        line_segments=reverse_center_cross(size=center_size, gap=center_gap) if show_center else [],
        show_line_segments=show_center,
    )


def galilean_metric_observer(
    tag: str,
    view_extent: float,
    reach: float | None = None,
    fade: float = 0.0,
    time_color=METRIC_TIME_COLOR,
    space_color=METRIC_SPACE_COLOR,
    center_color=BLACK,
    cross_size: float = 0.15,
) -> Observer:
    """Return the Galilean metric as a layer centered on its observer's position: the counterpart of the Minkowski metric's hyperbolas.

    Blue lines, one unit of time apart, the events that far in time from the
    center; and red dots, one unit of space apart on the center's own line
    of simultaneity, the only events at a space distance from it; the center
    is marked with a cross, to stand out from the events. Move the layer with
    ``set_pos`` to measure distances from any event: Galilean spacetime is
    the same everywhere.

    Lines and dots span ``reach`` either side of the center, by default the
    half-width ``view_extent`` of the square view, which they fill when the
    layer sits at the origin; a layer that moves passes a larger ``reach``,
    so they still run to the view's border, the diagram clipping the rest.
    With ``fade``, they fade out over that fraction of their span at both
    ends, a look the series keeps for chapter 4, where a metric holds only
    locally.
    """
    reach = view_extent if reach is None else reach
    extent = int(reach)
    fade_length = fade * 2 * reach
    lines = [
        ParametricCurve(
            callback=lambda x, time=time: (x, time),
            p_min=-reach,
            p_max=reach,
            color=time_color,
            fade_start=fade,
            fade_end=fade,
        )
        for time in range(-extent, extent + 1)
        if time != 0
    ]
    dots = []
    for space in range(-extent, extent + 1):
        if space == 0:
            continue
        dot = event_marker(f"{tag}_dot_{space}", space, 0.0, color=space_color)
        # The same fade as the lines' ends, if any: fully shown near the
        # center, gone at the span's end.
        if fade > 0.0:
            dot.opacity = smoothstep(min(1.0, (reach - abs(space)) / fade_length))
        dots.append(dot)
    return Observer(
        tag=tag,
        parametric_curves=lines,
        show_parametric_curves=True,
        line_segments=center_cross(center_color, cross_size),
        show_line_segments=True,
        sub_observers=dots,
    )


def minkowski_metric_observer(
    tag: str,
    distances,
    view_extent: float,
    show_light_cone: bool = True,
    show_center: bool = True,
    show_values: bool = False,
    time_color=METRIC_TIME_COLOR,
    space_color=METRIC_SPACE_COLOR,
    values_text_size: int = COORDINATES_TEXT_SIZE,
    time_values_color=BLUE,
    space_values_color=RED,
    steps: int = 200,
    level: int = Level.GRID,
) -> Observer:
    """Return the Minkowski metric as a layer centered on its observer's position: the counterpart of ``galilean_metric_observer``.

    Its light cone, its blue time hyperbolas and red space hyperbolas, one
    per distance in ``distances``, behind everything, running past the
    border of a square view of half-width ``view_extent`` -- larger for a
    layer that moves off the origin -- and a cross at its center. Move the
    layer with ``set_pos`` to measure distances from any event: Minkowski
    spacetime is the same everywhere.

    With ``show_values``, each hyperbola carries its distance, small, in the
    full series' colors, where the grid's coordinates would sit: the time
    distances beside the time axis, just below each vertex, and the space
    distances above the space axis, just right of each vertex. They belong
    to the metric, which measures, rather than to the grid, which only
    labels events; so a diagram showing them can drop the axes' values.
    """
    style = {"steps": steps, "level": level, "view_extent": view_extent}
    curves = spacelike_hyperbolas(distances, color=space_color, **style) + timelike_hyperbolas(distances, color=time_color, **style)
    labels = []
    if show_values:
        # Where the grid writes its coordinates: 0.3 beside the time axis,
        # 0.3 above the space axis, a hair right of each vertex.
        offset, gap = 0.3, 0.05
        for distance in distances:
            text = f"{distance:g}"
            for sign in (1, -1):
                labels.append(Label(offset, sign * distance, text, text_size=values_text_size, color=time_values_color, level=level))
                labels.append(Label(sign * distance + gap, offset, text, text_size=values_text_size, color=space_values_color, level=level))
    return Observer(
        tag=tag,
        show_light_cone=show_light_cone,
        show_parametric_curves=True,
        parametric_curves=curves,
        line_segments=center_cross() if show_center else [],
        show_line_segments=show_center,
        labels=labels,
    )
