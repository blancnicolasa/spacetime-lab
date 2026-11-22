"""Helpers for timing animations and rendering them to video."""

from __future__ import annotations

import argparse
import bisect
import os
import subprocess
from collections.abc import Callable, Sequence
from pathlib import Path

import dearpygui.dearpygui as dpg
import numpy as np

from .artifacts import ArtifactPaths
from .diagram import Diagram, DiagramOrientation, TextureRegistry, create_font_registry
from .geometry import MID_GREY, WHITE, Label, Picture, Rectangle, with_opacity
from .latex_text import is_latex, scale_for, text_image, top_margin_pixels
from .levels import DEFAULT_LEVEL_COUNT

Value = float | Sequence[float]
Easing = Callable[[float], float]

# Test hooks used by the reference-frame tests (tests/test_example_frames.py):
# a comma-separated list of video frame indices to save as PNG files (the
# same as the --frames command-line option), and a folder to write artifacts
# to instead of the example's own.
RENDER_FRAMES_ENV = "SPACETIME_LAB_RENDER_FRAMES"
ARTIFACTS_ROOT_ENV = "SPACETIME_LAB_ARTIFACTS_ROOT"

# Videos are quick 10 fps drafts unless the command line asks for more,
# e.g. ``python examples/my_animation.py --fps 30`` for the final video.
DEFAULT_VIDEO_FRAME_RATE = 10
# The thin frame around an inset (see ``AnimationRenderer.add_inset``).
INSET_BORDER_COLOR = MID_GREY


def video_frame_rate(default: int = DEFAULT_VIDEO_FRAME_RATE) -> int:
    """Return the frame rate to encode the video at: ``--fps N`` from the command line, else ``default``."""
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--fps", type=int, default=default)
    fps = parser.parse_known_args()[0].fps
    if fps < 1:
        raise ValueError(f"--fps ({fps}) must be at least 1.")
    return fps


def selected_video_frames() -> set[int] | None:
    """Return the video frames to save as PNG files instead of encoding a video, or None to encode it.

    Taken from ``--frames 0,40,79`` on the command line, else from the
    SPACETIME_LAB_RENDER_FRAMES environment variable the tests set.
    """
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--frames")
    selected = parser.parse_known_args()[0].frames or os.environ.get(RENDER_FRAMES_ENV)
    return None if selected is None else {int(frame) for frame in selected.split(",")}


def video_frame(frame: int, frame_rate: int, video_rate: int) -> int | None:
    """Return the video frame that animation ``frame`` becomes, or None when it is skipped.

    An animation timed at ``frame_rate`` frames per second is encoded at
    ``video_rate`` (at most ``frame_rate``) by keeping, for each video frame,
    the first animation frame that falls within it -- so the video keeps the
    animation's length at any rate.
    """
    index = frame * video_rate // frame_rate
    if frame == 0 or (frame - 1) * video_rate // frame_rate != index:
        return index
    return None


def linear(progress: float) -> float:
    """Constant-speed easing: the default for ``Keyframes.to``."""
    return progress


def smoothstep(progress: float) -> float:
    """Easing that starts and ends at rest, fastest halfway through."""
    return progress * progress * (3.0 - 2.0 * progress)


# The series' standard fade, and the standard flash used to point at an
# element: FLASH_COUNT times on and off, FLASH_SECONDS per flash.
FADE_SECONDS = 0.5
FLASH_COUNT = 3
FLASH_SECONDS = 0.5


def fade_in(start: float, duration: float = FADE_SECONDS) -> Keyframes:
    """Return an opacity track that rises smoothly from 0 to 1 over ``duration``, starting at ``start``."""
    return Keyframes(0.0).hold(start).to(1.0, duration, ease=smoothstep)


def fade_out(start: float, duration: float = FADE_SECONDS) -> Keyframes:
    """Return an opacity track that falls smoothly from 1 to 0 over ``duration``, starting at ``start``."""
    return Keyframes(1.0).hold(start).to(0.0, duration, ease=smoothstep)


# The series' opacity for an element kept in view, faded, once something
# replaces it: an earlier approximation, a previous reading.
DIMMED_OPACITY = 0.3


def dim(start: float, opacity: float = DIMMED_OPACITY, duration: float = FADE_SECONDS) -> Keyframes:
    """Return an opacity track that falls smoothly from 1 to ``opacity`` over ``duration``, starting at ``start``, and stays there."""
    return Keyframes(1.0).hold(start).to(opacity, duration, ease=smoothstep)


def frame_count(end: float, frame_rate: int) -> int:
    """Return the number of frames for an animation of ``end`` seconds at ``frame_rate``.

    One frame more than the duration spans, so the last frame lands exactly
    on the end.
    """
    return round(end * frame_rate) + 1


def flash(start: float, count: int = FLASH_COUNT, flash_seconds: float = FLASH_SECONDS) -> Keyframes:
    """Return an opacity track that flashes ``count`` times from ``start``, each flash on then off, then stays at 1."""
    track = Keyframes(0.0).hold(start)
    for index in range(count):
        track.to(1.0, flash_seconds / 2, ease=smoothstep)
        if index < count - 1:
            track.to(0.0, flash_seconds / 2, ease=smoothstep)
    return track


# The series' standard pulse, to draw attention to an element: PULSE_COUNT
# smooth swells over PULSE_SECONDS in all. A pulse reads as emphasis, where
# a flash's blinking can look like a rendering glitch.
PULSE_COUNT = 2
PULSE_SECONDS = 2.0


def pulse(start: float, count: int = PULSE_COUNT, duration: float = PULSE_SECONDS) -> Keyframes:
    """Return an emphasis track: 0, then ``count`` smooth rises to 1 and falls back to 0 over ``duration`` from ``start``.

    Apply it to whatever shows the emphasis, e.g. a label's size or color:
    ``size * (1 + 0.3 * track.at(seconds))``.
    """
    track = Keyframes(0.0).hold(start)
    half = duration / (2 * count)
    for _ in range(count):
        track.to(1.0, half, ease=smoothstep).to(0.0, half, ease=smoothstep)
    return track


def ease_in_out(power: float) -> Easing:
    """Return an easing that starts and ends at rest, lingering longer at both ends as ``power`` grows.

    ``power`` 1 is linear, 2 is a little stronger than ``smoothstep``, and
    each step up lingers longer at the ends and moves faster in the middle
    (where the speed is ``power`` times the average).
    """
    if power < 1.0:
        raise ValueError(f"power ({power}) must be at least 1.")

    def ease(progress: float) -> float:
        start = progress**power
        return start / (start + (1.0 - progress) ** power)

    return ease


class Keyframes:
    """An animation curve, built by chaining holds and moves.

    Start from a value, then chain ``hold(duration)`` to keep it and
    ``to(value, duration)`` to move to a new one::

        alpha = Keyframes(0.0).hold(1.0).to(78.0, 6.0).hold(2.0)
        alpha.at(4.0)  # 39.0

    A move is linear unless given an easing, a function mapping the move's
    progress from 0..1 to 0..1, e.g. ``to(78.0, 6.0, ease=smoothstep)``.

    Durations are in whatever unit the caller evaluates ``at`` in -- seconds
    or frames. Values are numbers or equal-length tuples of numbers (e.g. an
    (x, t) position), interpolated component-wise. ``at`` clamps: before the
    start it returns the first value, after the end the last one.
    """

    def __init__(self, value: Value):
        self._times = [0.0]
        self._values = [value]
        self._eases: list[Easing] = []

    @property
    def duration(self) -> float:
        """Time of the last keyframe."""
        return self._times[-1]

    def hold(self, duration: float) -> Keyframes:
        """Keep the current value for ``duration``."""
        return self.to(self._values[-1], duration)

    def to(self, value: Value, duration: float, ease: Easing = linear) -> Keyframes:
        """Move from the current value to ``value`` over ``duration``, paced by ``ease``."""
        if duration < 0:
            raise ValueError(f"duration ({duration}) must be >= 0.")
        self._times.append(self._times[-1] + duration)
        self._values.append(value)
        self._eases.append(ease)
        return self

    def at(self, time: float) -> Value:
        """Return the interpolated value at ``time``.

        At a zero-duration move (a jump) the new value applies from the jump's
        own time onward.
        """
        # The last keyframe at or before ``time`` starts the segment to interpolate.
        index = bisect.bisect_right(self._times, time)
        if index == 0:
            return self._values[0]
        if index == len(self._times):
            return self._values[-1]
        start_time, end_time = self._times[index - 1], self._times[index]
        start, end = self._values[index - 1], self._values[index]
        progress = self._eases[index - 1]((time - start_time) / (end_time - start_time))
        if isinstance(start, (int, float)):
            return start + (end - start) * progress
        return tuple(a + (b - a) * progress for a, b in zip(start, end))


class AnimationRenderer:
    """Render an animation's frames with DearPyGui and encode them into a video.

    Use it as a context manager. Observers need the DearPyGui context, so
    build the scene inside the ``with`` block, then call ``render`` once per
    frame, at ``frame_rate`` frames per second of animation::

        with AnimationRenderer("my_animation", x_range=(-5, 5), t_range=(-5, 5)) as animation:
            scene = build_scene()
            for frame in range(FRAME_COUNT):
                update_scene(scene, frame)
                animation.render(scene)

    Given ``x_range`` and ``t_range``, the animation is one diagram filling
    the frame, ``width`` by ``height`` pixels (800 by 800 by default).
    Without them it is a slide, 1920 by 1080 by default, on a
    ``background_color`` background: place diagrams on it with
    ``add_diagram``, each with its own ranges, position and size, and each
    clipped to its own rectangle; ``render`` then takes one scene per
    diagram, in the order they were added, and optionally the slide's own
    ``Label``s, such as a title, ``Picture``s, such as the formulas of
    formulas.txt (see ``formula``), and ``Rectangle``s, such as panels and
    highlights, all positioned in pixels::

        with AnimationRenderer("my_slide") as animation:
            left = animation.add_diagram(x_range=(-5, 5), t_range=(-5, 5), pos=(60, 160), size=(860, 860))
            right = animation.add_diagram(x_range=(-5, 5), t_range=(-5, 5), pos=(1000, 160), size=(860, 860))
            ...
            animation.render(left_scene, right_scene, slide_labels=[Label(60, 40, "Title")])

    Frames go to ``<artifacts_root>/<name>/frames`` (cleared first, so a
    shorter re-render never picks up stale frames) and the video to
    ``<artifacts_root>/<name>/video/<name>.mp4``, encoded with ffmpeg when
    the block exits without an error. ``animation.diagram`` is the
    ``Diagram`` being drawn on, e.g. for ``set_range`` between frames, or
    None for a slide, whose diagrams are ``animation.diagrams``.
    ``level_count`` is passed on to it: raise it to draw at levels above the
    ``Level`` names.

    The video is a quick 10 fps draft unless the command line passes
    ``--fps N`` (e.g. ``--fps 30`` for the final video, at most
    ``frame_rate``): only the frames that fall on the video's frame rate are
    drawn, so the video keeps the animation's length.

    Frames are streamed straight into ffmpeg as they are drawn, so no image
    files are written, however long the animation. To look at a few frames
    instead, pass ``--frames 0,40,79`` (video frame indices): only those are
    drawn, saved as PNG files, and no video is encoded. The
    ``SPACETIME_LAB_RENDER_FRAMES`` environment variable does the same, and
    ``SPACETIME_LAB_ARTIFACTS_ROOT`` overrides ``artifacts_root``; the
    reference-frame tests use both.
    """

    def __init__(
        self,
        name: str,
        *,
        x_range: tuple[float, float] | None = None,
        t_range: tuple[float, float] | None = None,
        orientation: DiagramOrientation = DiagramOrientation.SPACETIME_X_INC_RIGHT,
        title: str | None = None,
        frame_rate: int = 30,
        width: int | None = None,
        height: int | None = None,
        background_color=WHITE,
        artifacts_root: str | Path = "artifacts",
        level_count: int = DEFAULT_LEVEL_COUNT,
    ):
        if (x_range is None) != (t_range is None):
            raise ValueError("Give both x_range and t_range for a single diagram, or neither for a slide.")
        self.is_slide = x_range is None
        if width is None:
            width = 1920 if self.is_slide else 800
        if height is None:
            height = 1080 if self.is_slide else 800
        self.name = name
        self.level_count = level_count
        self.x_range = x_range
        self.t_range = t_range
        self.orientation = orientation
        self.title = title if title is not None else name
        self.frame_rate = frame_rate
        self.video_frame_rate = min(video_frame_rate(), frame_rate)
        self.width = width
        self.height = height
        self.background_color = background_color
        artifacts_root = os.environ.get(ARTIFACTS_ROOT_ENV, artifacts_root)
        self.selected_frames = selected_video_frames()
        output_dirs = ArtifactPaths(artifacts_root).ensure_all(name)
        self.frame_dir = output_dirs["frames"]
        self.video_path = output_dirs["video"] / f"{name}.mp4"
        self.frame_count = 0
        self.diagram: Diagram | None = None
        self.diagrams: list[Diagram] = []
        self.font_registry = None
        # The slide's own drawing surface and its current layer, for a slide,
        # and the textures of the pictures drawn on it and in its diagrams,
        # loaded once each.
        self.slide_drawlist: int | str | None = None
        self.slide_layer: int | str | None = None
        self.texture_registry: TextureRegistry | None = None
        # The ffmpeg process frames are streamed into, started with the first
        # frame, once its size is known.
        self.encoder: subprocess.Popen | None = None

    def __enter__(self) -> AnimationRenderer:
        for stale_frame in self.frame_dir.glob("frame_*.png"):
            stale_frame.unlink()
        dpg.create_context()
        # Callbacks, such as the one that receives a frame's pixels, then run
        # when render() asks for them rather than on another thread.
        dpg.configure_app(manual_callback_management=True)
        dpg.create_viewport(title=self.title, width=self.width, height=self.height, decorated=False)
        self.font_registry = create_font_registry()
        self.texture_registry = TextureRegistry()
        if self.is_slide:
            self._create_slide()
        else:
            self.diagram = Diagram(
                window_width=self.width,
                window_height=self.height,
                x_range=self.x_range,
                t_range=self.t_range,
                orientation=self.orientation,
                window_tag=f"{self.name}_diagram",
                font_registry=self.font_registry,
                level_count=self.level_count,
                texture_registry=self.texture_registry,
            )
            self.diagrams = [self.diagram]
        dpg.setup_dearpygui()
        dpg.show_viewport()
        return self

    def _create_slide(self) -> None:
        """Create the slide: a window filling the frame, behind the diagrams, with a surface for the slide's own labels."""
        with dpg.theme() as theme:
            with dpg.theme_component(dpg.mvAll):
                dpg.add_theme_style(dpg.mvStyleVar_WindowPadding, 0, 0)
                dpg.add_theme_style(dpg.mvStyleVar_WindowBorderSize, 0)
                dpg.add_theme_color(dpg.mvThemeCol_WindowBg, self.background_color)
        # Created before the diagrams' windows, and never brought to the
        # front, so it stays behind them.
        with dpg.window(
            pos=(0, 0),
            width=self.width,
            height=self.height,
            no_title_bar=True,
            no_resize=True,
            no_move=True,
            no_scrollbar=True,
            no_scroll_with_mouse=True,
            no_bring_to_front_on_focus=True,
        ) as window:
            self.slide_drawlist = dpg.add_drawlist(width=self.width, height=self.height)
        dpg.bind_item_theme(window, theme)

    def add_diagram(
        self,
        *,
        x_range: tuple[float, float],
        t_range: tuple[float, float],
        pos: tuple[int, int],
        size: tuple[int, int],
        orientation: DiagramOrientation = DiagramOrientation.SPACETIME_X_INC_RIGHT,
        level_count: int = DEFAULT_LEVEL_COUNT,
        border_color=None,
    ) -> Diagram:
        """Place a diagram on the slide, ``size`` (width, height) pixels at ``pos`` (from the top-left corner), showing ``x_range`` by ``t_range``; return it.

        Keep the ranges in the same proportion as the size for a square grid.
        ``border_color`` frames it with a thin border, e.g. to set apart
        diagrams stacked on one slide; none by default.
        """
        if not self.is_slide:
            raise ValueError("add_diagram is for slides: create the AnimationRenderer without x_range and t_range.")
        diagram = Diagram(
            window_width=size[0],
            window_height=size[1],
            pos=pos,
            x_range=x_range,
            t_range=t_range,
            orientation=orientation,
            window_tag=f"{self.name}_diagram_{len(self.diagrams)}",
            font_registry=self.font_registry,
            level_count=level_count,
            texture_registry=self.texture_registry,
            border_color=border_color,
        )
        self.diagrams.append(diagram)
        return diagram

    def add_inset(
        self,
        host: Diagram,
        *,
        x_box: tuple[float, float],
        t_box: tuple[float, float],
        x_range: tuple[float, float],
        t_range: tuple[float, float],
        orientation: DiagramOrientation = DiagramOrientation.SPACETIME_X_INC_RIGHT,
        border_color=INSET_BORDER_COLOR,
        level_count: int = DEFAULT_LEVEL_COUNT,
    ) -> Diagram:
        """Place a diagram over ``host``, filling the box ``x_box`` by ``t_box`` of the host's coordinates, showing ``x_range`` by ``t_range``; return it.

        For a small diagram drawn on top of a larger one, such as a plot of
        two clocks against each other in an empty corner of a spacetime
        diagram. It works for a single animation and for a slide alike: the
        box is given in the host's coordinates, so the inset follows the
        host wherever it is placed. It is drawn after, so over, the diagrams
        added before it, and framed with a thin border, ``border_color``, to
        set it apart from the host; ``None`` for none. Its scene is passed
        to ``render`` after the host's, in the order the diagrams were added.
        """
        # The box's corners, sorted, so that a host whose x grows leftward
        # places it as well as one whose x grows rightward.
        corner_x, corner_y = host.frame_pixels(x_box[0], t_box[1])
        other_x, other_y = host.frame_pixels(x_box[1], t_box[0])
        left, right = sorted((corner_x, other_x))
        top, bottom = sorted((corner_y, other_y))
        diagram = Diagram(
            window_width=round(right - left),
            window_height=round(bottom - top),
            pos=(round(left), round(top)),
            x_range=x_range,
            t_range=t_range,
            orientation=orientation,
            background_color=WHITE,
            window_tag=f"{self.name}_diagram_{len(self.diagrams)}",
            font_registry=self.font_registry,
            level_count=level_count,
            texture_registry=self.texture_registry,
            border_color=border_color,
        )
        self.diagrams.append(diagram)
        return diagram

    def _draw_slide(self, labels: list[Label], pictures: list[Picture], shapes: list[Rectangle]) -> None:
        """Draw the slide's own shapes, then pictures, then labels, in pixels from its top-left corner, replacing the previous frame's."""
        old_layer = self.slide_layer
        self.slide_layer = dpg.add_draw_layer(parent=self.slide_drawlist)
        for shape in shapes:
            if shape.opacity <= 0.0:
                continue
            transparent = [0, 0, 0, 0]
            dpg.draw_rectangle(
                [shape.x, shape.y],
                [shape.x + shape.width, shape.y + shape.height],
                color=with_opacity(shape.color, shape.opacity) if shape.color is not None else transparent,
                fill=with_opacity(shape.fill, shape.opacity) if shape.fill is not None else transparent,
                thickness=shape.thickness,
                rounding=shape.rounding,
                parent=self.slide_layer,
            )
        for picture in pictures:
            if picture.opacity <= 0.0:
                continue
            texture, width, height = self.texture_registry.texture(picture.path)
            left = picture.x - width * picture.scale if picture.align_right else picture.x
            dpg.draw_image(
                texture,
                [left, picture.y],
                [left + width * picture.scale, picture.y + height * picture.scale],
                # The opacity fades the picture through its tint's alpha.
                color=[255, 255, 255, round(255 * min(picture.opacity, 1.0))],
                parent=self.slide_layer,
            )
        for label in labels:
            if label.opacity <= 0.0:
                continue
            if is_latex(label.text):
                # Its LaTeX image, its text where DearPyGui's would be, its
                # color's own alpha fading it too.
                alpha = (label.color[3] / 255) if len(label.color) > 3 else 1.0
                texture, width, height = self.texture_registry.texture(text_image(label.text, tuple(label.color[:3]), label.bold))
                scale = scale_for(label.text_size)
                top = label.t - top_margin_pixels(label.text_size)
                left = label.x - width * scale if label.align_right else label.x
                dpg.draw_image(
                    texture,
                    [left, top],
                    [left + width * scale, top + height * scale],
                    color=[255, 255, 255, round(255 * min(label.opacity * alpha, 1.0))],
                    parent=self.slide_layer,
                )
                continue
            text = dpg.draw_text(
                [label.x, label.t],
                label.text,
                size=label.text_size,
                color=with_opacity(label.color, label.opacity),
                parent=self.slide_layer,
            )
            font = self.font_registry.font_for(label) if self.font_registry is not None else label.font
            if font is not None:
                dpg.bind_item_font(text, font)
        if old_layer is not None:
            dpg.delete_item(old_layer)

    def render(
        self,
        *observers,
        slide_labels: list[Label] | None = None,
        slide_pictures: list[Picture] | None = None,
        slide_shapes: list[Rectangle] | None = None,
    ) -> None:
        """Take the next animation frame -- one root observer per diagram, in order, or None to hide that diagram, and for a slide its own labels, pictures and shapes -- and draw and save it if it lands on a video frame."""
        if len(observers) != len(self.diagrams):
            raise ValueError(f"render got {len(observers)} scene(s) for {len(self.diagrams)} diagram(s).")
        if (slide_labels or slide_pictures or slide_shapes) and not self.is_slide:
            raise ValueError("slide_labels, slide_pictures and slide_shapes are for slides: create the AnimationRenderer without x_range and t_range.")
        frame = video_frame(self.frame_count, self.frame_rate, self.video_frame_rate)
        self.frame_count += 1
        if frame is None or (self.selected_frames is not None and frame not in self.selected_frames):
            return
        # A diagram whose scene is None is hidden for the frame, e.g. an
        # inset before it is introduced.
        for diagram, observer in zip(self.diagrams, observers):
            diagram.set_visible(observer is not None)
            if observer is not None:
                diagram.draw(observer)
        if self.is_slide:
            self._draw_slide(slide_labels or [], slide_pictures or [], slide_shapes or [])
        dpg.render_dearpygui_frame()
        if self.selected_frames is not None:
            dpg.output_frame_buffer(str(self.frame_dir / f"frame_{frame:04d}.png"))
        else:
            dpg.output_frame_buffer(callback=self._stream_frame)
        # output_frame_buffer only captures a requested frame once the next
        # frame renders, so render again now rather than after the next draw.
        dpg.render_dearpygui_frame()
        dpg.run_callbacks(dpg.get_callback_queue())

    def _stream_frame(self, sender, buffer) -> None:
        """Send one captured frame's pixels to ffmpeg, starting it on the first frame."""
        width, height = buffer.get_width(), buffer.get_height()
        # The buffer holds RGBA floats in 0..1, top row first. It misreports
        # its own shape, so read exactly width * height * 4 values.
        pixels = np.frombuffer(buffer, dtype=np.float32, count=width * height * 4).reshape(height, width, 4)
        if self.encoder is None:
            self.encoder = self._start_encoder(width, height)
        self.encoder.stdin.write((pixels[:, :, :3] * 255.0 + 0.5).astype(np.uint8).tobytes())

    def _start_encoder(self, width: int, height: int) -> subprocess.Popen:
        return subprocess.Popen(
            [
                "ffmpeg",
                "-y",
                "-loglevel",
                "error",
                "-f",
                "rawvideo",
                "-pix_fmt",
                "rgb24",
                "-s",
                f"{width}x{height}",
                "-framerate",
                str(self.video_frame_rate),
                "-i",
                "-",
                "-c:v",
                "libx264",
                "-pix_fmt",
                "yuv420p",
                str(self.video_path),
            ],
            stdin=subprocess.PIPE,
        )

    def __exit__(self, exc_type, exc, traceback) -> None:
        dpg.destroy_context()
        if self.encoder is None:
            return
        if exc_type is not None:
            # Don't leave a half-written video behind a failed render.
            self.encoder.kill()
            self.encoder.wait()
            return
        self.encoder.stdin.close()
        if self.encoder.wait() != 0:
            raise RuntimeError(f"ffmpeg failed to encode {self.video_path}")
        print(f"Video saved to: {self.video_path}")
