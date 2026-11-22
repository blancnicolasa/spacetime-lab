from __future__ import annotations

from enum import IntEnum

import dearpygui.dearpygui as dpg


class Level(IntEnum):
    """Default draw levels, from bottom (drawn first) to top (drawn last).

    A level is just an int: anything in ``range(diagram.level_count)`` is
    accepted, so these names are only the defaults each kind of content is
    drawn at. Everything at a lower level is drawn below everything at a
    higher level, across all observers of the diagram; within one level,
    content is drawn in the order it is drawn in (parent observers before
    their sub-observers).

    The default order follows the fixed per-observer order used before
    levels existed, except that light cones are drawn below axes.
    """

    GRID = 0
    GRID_COORDINATES = 1
    LIGHT_CONE = 2
    AXES = 3
    POSITION_MARK = 4
    PARAMETRIC_CURVES = 5
    LABELS = 6
    LINE_SEGMENTS = 7
    VECTORS = 8


DEFAULT_LEVEL_COUNT = len(Level)


class LevelNodes:
    """The draw nodes of one frame (the diagram or an observer), one per level.

    Each node is a child of the parent frame's node at the same level and
    carries only this frame's local ``transform``; DearPyGui composes it with
    the parents' transforms. Nodes are created on first use, so an observer
    only adds nodes to the levels it actually draws in -- except when
    ``parent`` is a DearPyGui container tag (the diagram's own frame), where
    ``create_all`` should be called right away so the sibling order of the
    level nodes, which is what sets the depth order, is the level order.
    """

    def __init__(self, tag_prefix: str, parent: LevelNodes | str, transform, level_count: int):
        self.tag_prefix = tag_prefix
        self.parent = parent
        self.transform = transform
        self.level_count = level_count
        self._tags: dict[int, str] = {}

    def matrix(self):
        """Return this frame's full transform: its own, composed with all its parents', down to the diagram's pixels."""
        if isinstance(self.parent, str):
            return self.transform
        return self.parent.matrix() * self.transform

    def create_all(self):
        for level in range(self.level_count):
            self.get(level)

    def get(self, level: int) -> str:
        """Return the tag of this frame's node at ``level``, creating it if needed."""
        level = int(level)
        if not 0 <= level < self.level_count:
            raise ValueError(f"Level {level} is out of range; the diagram has levels 0 to {self.level_count - 1}.")
        tag = self._tags.get(level)
        if tag is None:
            parent_tag = self.parent if isinstance(self.parent, str) else self.parent.get(level)
            tag = f"{self.tag_prefix}#level{level}"
            dpg.add_draw_node(tag=tag, parent=parent_tag)
            dpg.apply_transform(tag, self.transform)
            self._tags[level] = tag
        return tag
