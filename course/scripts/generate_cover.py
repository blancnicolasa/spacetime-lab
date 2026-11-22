"""Render the series' cover, a still picture, to picture-gen/cover.png, for slide 0.00 to show.

The cover is composed from one well-chosen frame of each of three
animations, one per chapter of the journey, each rendered by its own
script at its usual 800 pixels, as the frame tests render frames:

- Galilean spacetime: ``galilean_transform_1`` at 60 s, the frame swung,
  the metric riding on the blue time distance;
- Minkowski spacetime: ``minkowski_transform_1`` at 40 s, B upright inside
  the hyperbolas, the red space distance tilted;
- Schwarzschild spacetime: ``schwarzschild_parallel_transport_1`` at 42.75 s,
  the free-falling worldline nearly built, step by step, in its own
  orientation, the horizon on the right.

The frames are laid out like cards on a table, in Pillow: a navy band
across the top with the title and a short gold rule, a navy band across the
bottom with the subtitle and the author's byline, both with the slides'
faint grid; between them, on pale paper, the three frames in white frames,
each captioned with its chapter's name, the middle one largest and upright,
the outer two smaller and turned a few degrees, all with soft shadows. The
text is set in Inter, the series' font, at its final size.

Run it again whenever one of the animations changes::

    python scripts/generate_cover.py
"""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
# The library keeps the formulas' pictures in the folder it runs from: the course's.
os.chdir(PROJECT_ROOT)

from spacetime_lab.animation import ARTIFACTS_ROOT_ENV, RENDER_FRAMES_ENV  # noqa: E402
from spacetime_lab.geometry import DARK_GREY, FORMULA_DIR, LABEL_FONT_PATH, WHITE  # noqa: E402
from discover_spacetime.slides import (  # noqa: E402
    BAND_MUTED,
    BAND_TEXT,
    GOLD,
    GRID_COLOR,
    GRID_OPACITY,
    MARGIN,
    NAVY,
    SLIDE_HEIGHT,
    SLIDE_WIDTH,
)

OUTPUT = FORMULA_DIR / "cover.png"
FONT = LABEL_FONT_PATH
# The draft video's frame rate, which the frame indices count in.
VIDEO_FRAME_RATE = 10

TITLE = "Discover Spacetime in 1+1 Dimensions"
SUBTITLE = "From Galileo to Einstein’s gravity"
BYLINE = "by Nicolas A. Blanc"

# The cards, left to right: the animation, the moment shown, in seconds,
# the chapter's name, the tile's size in pixels, its angle in degrees,
# counterclockwise, and where its center sits.
CARDS = [
    ("galilean_transform_1", 60.0, "Galilean spacetime", 470, 4.0, (400, 600)),
    ("minkowski_transform_1", 40.0, "Minkowski spacetime", 560, 0.0, (960, 585)),
    ("schwarzschild_parallel_transport_1", 42.75, "Schwarzschild spacetime", 470, -4.0, (1520, 600)),
]

# The bands, in pixels: the top one with the title and its gold rule, the
# bottom one with the subtitle and the byline.
TOP_BAND_HEIGHT = 210
BOTTOM_BAND_HEIGHT = 110
TITLE_SIZE = 76
TITLE_Y = 46
RULE_WIDTH = 120
RULE_Y = 152
SUBTITLE_SIZE = 38
BYLINE_SIZE = 24
# The bands' grid: the slides' faint grid, its squares a little larger, as
# the cover's bands are taller than a slide's.
GRID_SPACING = 45
# The paper between the bands, a touch off white, so the white frames stand
# out.
PAPER = (247, 248, 251)
# A card: its white frame, wider below for the caption; its shadow.
FRAME_BORDER = 14
CAPTION_SIZE = 26
SHADOW_OFFSET = (8, 14)
SHADOW_BLUR = 14
SHADOW_OPACITY = 0.30


def font(size: int, weight: str = "Regular") -> ImageFont.FreeTypeFont:
    """Return Inter at ``size`` pixels, in ``weight``."""
    face = ImageFont.truetype(str(FONT), size)
    face.set_variation_by_name(weight)
    return face


def render_frame(animation: str, seconds: float, directory: Path) -> Image.Image:
    """Render ``animation``'s frame at ``seconds`` by its own script, as the frame tests do, and return it."""
    frame = round(seconds * VIDEO_FRAME_RATE)
    environment = dict(os.environ, **{RENDER_FRAMES_ENV: str(frame), ARTIFACTS_ROOT_ENV: str(directory)})
    subprocess.run([sys.executable, str(PROJECT_ROOT / "examples" / f"{animation}.py")], env=environment, check=True, capture_output=True)
    return Image.open(directory / animation / "frames" / f"frame_{frame:04d}.png").convert("RGB")


def band(image: Image.Image, top: int, height: int) -> None:
    """Draw a navy band with the faint grid across ``image``, from ``top``."""
    draw = ImageDraw.Draw(image)
    draw.rectangle([0, top, SLIDE_WIDTH, top + height], fill=tuple(NAVY))
    grid = Image.new("RGBA", image.size, (0, 0, 0, 0))
    lines = ImageDraw.Draw(grid)
    color = tuple(GRID_COLOR) + (round(255 * GRID_OPACITY),)
    for x in range(0, SLIDE_WIDTH + 1, GRID_SPACING):
        lines.line([(x, top), (x, top + height)], fill=color)
    for y in range(top, top + height + 1, GRID_SPACING):
        lines.line([(0, y), (SLIDE_WIDTH, y)], fill=color)
    image.alpha_composite(grid)


def centered_text(draw: ImageDraw.ImageDraw, text: str, center_x: float, y: float, face: ImageFont.FreeTypeFont, fill) -> None:
    """Draw ``text`` centered on ``center_x``, its top at ``y``."""
    draw.text((center_x - draw.textlength(text, font=face) / 2, y), text, font=face, fill=tuple(fill))


def card(frame: Image.Image, size: int, caption: str, angle: float) -> Image.Image:
    """Return ``frame`` as a card: scaled to ``size`` pixels, in a white frame with ``caption`` below, turned by ``angle``, on a soft shadow."""
    caption_height = round(size * 0.11)
    width, height = size + 2 * FRAME_BORDER, size + 2 * FRAME_BORDER + caption_height
    face = Image.new("RGBA", (width, height), tuple(WHITE) + (255,))
    face.paste(frame.resize((size, size), Image.LANCZOS), (FRAME_BORDER, FRAME_BORDER))
    centered_text(ImageDraw.Draw(face), caption, width / 2, size + FRAME_BORDER + caption_height * 0.15, font(CAPTION_SIZE), DARK_GREY)
    face = face.rotate(angle, resample=Image.BICUBIC, expand=True)
    pad = 3 * SHADOW_BLUR + max(SHADOW_OFFSET)
    result = Image.new("RGBA", (face.width + 2 * pad, face.height + 2 * pad), (0, 0, 0, 0))
    shadow = Image.new("RGBA", result.size, (0, 0, 0, 0))
    shadow.paste((0, 0, 0, round(255 * SHADOW_OPACITY)), (pad + SHADOW_OFFSET[0], pad + SHADOW_OFFSET[1]), face.split()[3])
    result.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(SHADOW_BLUR)))
    result.alpha_composite(face, (pad, pad))
    return result


def main() -> None:
    with tempfile.TemporaryDirectory() as directory:
        frames = [render_frame(animation, seconds, Path(directory)) for animation, seconds, *_ in CARDS]

    cover = Image.new("RGBA", (SLIDE_WIDTH, SLIDE_HEIGHT), PAPER + (255,))
    band(cover, 0, TOP_BAND_HEIGHT)
    band(cover, SLIDE_HEIGHT - BOTTOM_BAND_HEIGHT, BOTTOM_BAND_HEIGHT)
    draw = ImageDraw.Draw(cover)
    centered_text(draw, TITLE, SLIDE_WIDTH / 2, TITLE_Y, font(TITLE_SIZE, "Bold"), WHITE)
    draw.rectangle([(SLIDE_WIDTH - RULE_WIDTH) / 2, RULE_Y, (SLIDE_WIDTH + RULE_WIDTH) / 2, RULE_Y + 5], fill=tuple(GOLD))
    bottom_center = SLIDE_HEIGHT - BOTTOM_BAND_HEIGHT / 2
    centered_text(draw, SUBTITLE, SLIDE_WIDTH / 2, bottom_center - SUBTITLE_SIZE * 0.62, font(SUBTITLE_SIZE), BAND_TEXT)
    byline_face = font(BYLINE_SIZE)
    draw.text((SLIDE_WIDTH - MARGIN - draw.textlength(BYLINE, font=byline_face), bottom_center - BYLINE_SIZE * 0.45), BYLINE, font=byline_face, fill=tuple(BAND_MUTED))

    # The outer cards first, so the middle one lies on top of their shadows.
    order = [0, 2, 1]
    for index in order:
        _, _, caption, size, angle, (center_x, center_y) = CARDS[index]
        picture = card(frames[index], size, caption, angle)
        cover.alpha_composite(picture, (round(center_x - picture.width / 2), round(center_y - picture.height / 2)))

    OUTPUT.parent.mkdir(exist_ok=True)
    cover.convert("RGB").save(OUTPUT)
    print(f"Cover saved to {OUTPUT}")


if __name__ == "__main__":
    main()
