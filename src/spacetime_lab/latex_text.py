"""Labels with math: text with ``$...$``, typeset in Inter by XeLaTeX and drawn as images.

A label whose text holds ``$`` is LaTeX: its text is set in Inter, the
series' label font, and its math too -- letters, digits and Greek in Inter
(by ``mathspec``), and the operators the series uses mapped onto Inter's own
glyphs -- so that ``"$E_\\tau$ is on the line $t = 1$"`` reads as one line of
the same font as every other label, with real subscripts, vectors and
norms. Labels without ``$`` stay DearPyGui text, drawn instantly; only these
go through LaTeX.

Each text is typeset once, by ``xelatex``, and rasterized by ``pdftocairo``,
into a transparent PNG in TEXT_DIR, named by a hash of everything that
shapes it: its text, color, weight and the preamble. It is typeset at
REFERENCE_SIZE and drawn scaled to its label's size, so a label that grows
as it pulses needs no new image. The images are generated the first time a
label is drawn, and kept for every later render and animation.

Every image spans the font's full height, from INTER_ASCENDER above the
baseline to INTER_DESCENDER below it, plus a margin above and below for
what reaches beyond, such as a vector's arrow or a subscript, so that labels
line up with one another and with DearPyGui's: drawn TOP_MARGIN above the
label's position, its text sits where a DearPyGui label's would.

Needs ``xelatex`` (with the ``fontspec``, ``mathspec`` and ``standalone``
packages) and ``pdftocairo`` on the PATH, as MiKTeX and TeX Live provide.
"""

from __future__ import annotations

import hashlib
import shutil
import subprocess
import tempfile
from functools import lru_cache
from pathlib import Path

from .geometry import BLACK, BLUE, FONT_DIR, GOLD, PURPLE, RED, Picture, picture_size

# Where the labels' images are kept, generated on demand, in the folder the
# animations run from.
TEXT_DIR = Path("text-gen").resolve()

# The size, in pixels, every text is typeset at, before being scaled to its
# label's size: large enough to stay crisp when scaled down.
REFERENCE_SIZE = 48
# Inter's vertical metrics, as fractions of its em, and a DearPyGui label's
# size, in pixels, which spans the font's ascender to its descender.
INTER_ASCENDER = 0.96875
INTER_DESCENDER = 0.2412109375
INTER_HEIGHT = INTER_ASCENDER + INTER_DESCENDER
# Room above and below the font's height, as fractions of its em, for what
# reaches beyond it: a vector's arrow over a capital, a subscript.
TOP_MARGIN = 0.25
BOTTOM_MARGIN = 0.2

# The fonts are the static instances of Inter's variable font in FONT_DIR:
# Inter-Regular, -Italic, -Bold and -BoldItalic.
_FONT_OPTIONS = (
    f"Path={FONT_DIR.as_posix()}/, Extension=.ttf, "
    "UprightFont=*-Regular, ItalicFont=*-Italic, BoldFont=*-Bold, BoldItalicFont=*-BoldItalic"
)
PREAMBLE = rf"""\usepackage{{amsmath}}
\usepackage{{xcolor}}
% The series' colors, with the diagrams' values: time, space and rapidity,
% and the observers' identity colors.
\definecolor{{time}}{{RGB}}{{{BLUE[0]},{BLUE[1]},{BLUE[2]}}}
\definecolor{{space}}{{RGB}}{{{RED[0]},{RED[1]},{RED[2]}}}
\definecolor{{rapidity}}{{RGB}}{{{PURPLE[0]},{PURPLE[1]},{PURPLE[2]}}}
\definecolor{{gold}}{{RGB}}{{{GOLD[0]},{GOLD[1]},{GOLD[2]}}}
\definecolor{{purple}}{{RGB}}{{{PURPLE[0]},{PURPLE[1]},{PURPLE[2]}}}
\usepackage{{mathspec}}
\setmainfont{{Inter}}[{_FONT_OPTIONS}]
\setmathsfont(Digits,Latin,Greek)[{_FONT_OPTIONS}]{{Inter}}
% mathspec sets the math letters and digits in the regular weight only; in
% bold too, so that \boldmath, in a bold label, makes them bold.
\makeatletter
\SetSymbolFont{{Digits:m:n}}{{bold}}{{\eu@enc}}{{\eu@Digitsmathsfont}}{{b}}{{n}}
\SetSymbolFont{{Latin:m:n}}{{bold}}{{\eu@enc}}{{\eu@Latinmathsfont}}{{b}}{{n}}
\SetSymbolFont{{Latin:m:it}}{{bold}}{{\eu@enc}}{{\eu@Latinmathsfont}}{{b}}{{it}}
\SetSymbolFont{{Greek:m:n}}{{bold}}{{\eu@enc}}{{\eu@Greekmathsfont}}{{b}}{{n}}
\SetSymbolFont{{Greek:m:it}}{{bold}}{{\eu@enc}}{{\eu@Greekmathsfont}}{{b}}{{it}}
\makeatother
% Upright math, such as operator names like \tan, in Inter too; mathspec's
% \setmathrm takes its options before the font.
\setmathrm[{_FONT_OPTIONS}]{{Inter}}
% The operators the series uses, in Inter rather than in LaTeX's own math
% font: =, +, the minus sign, the centered dot, parentheses, the comma, the
% decimal point and the norm's double bar.
\DeclareSymbolFont{{intertext}}{{TU}}{{\rmdefault}}{{m}}{{n}}
\SetSymbolFont{{intertext}}{{bold}}{{TU}}{{\rmdefault}}{{b}}{{n}}
\DeclareMathSymbol{{=}}{{\mathrel}}{{intertext}}{{"3D}}
\DeclareMathSymbol{{+}}{{\mathbin}}{{intertext}}{{"2B}}
\Umathcode`\-="2 \symintertext "2212
\DeclareMathSymbol{{\intercdot}}{{\mathbin}}{{intertext}}{{"B7}}
\let\cdot\intercdot
\DeclareMathSymbol{{(}}{{\mathopen}}{{intertext}}{{"28}}
\DeclareMathSymbol{{)}}{{\mathclose}}{{intertext}}{{"29}}
\DeclareMathSymbol{{,}}{{\mathpunct}}{{intertext}}{{"2C}}
\DeclareMathSymbol{{.}}{{\mathord}}{{intertext}}{{"2E}}
\Umathchardef\internorm="0 \symintertext "2016
\let\|\internorm
% And the absolute value's bar, plus or minus, times, and the arrows,
% approximation, inequality and comparison signs, as relations.
\DeclareMathSymbol{{|}}{{\mathord}}{{intertext}}{{"7C}}
\DeclareMathSymbol{{\interpm}}{{\mathbin}}{{intertext}}{{"B1}}
\let\pm\interpm
\DeclareMathSymbol{{\intertimes}}{{\mathbin}}{{intertext}}{{"D7}}
\let\times\intertimes
\Umathchardef\interimplies="3 \symintertext "21D2
\let\Rightarrow\interimplies
\Umathchardef\interto="3 \symintertext "2192
\let\to\interto
\let\rightarrow\interto
\Umathchardef\interapprox="3 \symintertext "2248
\let\approx\interapprox
\Umathchardef\interneq="3 \symintertext "2260
\let\neq\interneq
\let\ne\interneq
\DeclareMathSymbol{{<}}{{\mathrel}}{{intertext}}{{"3C}}
\DeclareMathSymbol{{>}}{{\mathrel}}{{intertext}}{{"3E}}
"""


def is_latex(text: str) -> bool:
    """Return whether ``text`` is a LaTeX label: one holding math, between ``$`` signs."""
    return "$" in text


def scale_for(size: float) -> float:
    """Return the scale to draw a text's image at, for a label of ``size`` pixels."""
    return size / REFERENCE_SIZE


def top_margin_pixels(size: float) -> float:
    """Return how far above its label's position a text's image starts, at ``size`` pixels, so its text sits where DearPyGui's would."""
    return TOP_MARGIN * size / INTER_HEIGHT


def _document(text: str, color, bold: bool, width: float | None) -> str:
    """Return the LaTeX document typesetting ``text`` in ``color``, bold if ``bold``: one line, or, given a ``width`` in pixels at REFERENCE_SIZE, a display, wrapped to it."""
    em = REFERENCE_SIZE / INTER_HEIGHT
    weight = r"\bfseries\boldmath" if bold else ""
    red, green, blue = (round(component) for component in color[:3])
    style = rf"\fontsize{{{em:.4f}pt}}{{{em * 1.25:.4f}pt}}\selectfont{weight}\color[RGB]{{{red},{green},{blue}}}"
    if width is None:
        # A strut spanning the font's height and the margins, so every image
        # has the same height and baseline, whatever its text.
        height = (INTER_ASCENDER + TOP_MARGIN) * em
        depth = (INTER_DESCENDER + BOTTOM_MARGIN) * em
        document_class = r"\documentclass[border=0pt]{standalone}"
        body = rf"{style}\rule[-{depth:.4f}pt]{{0pt}}{{{height + depth:.4f}pt}}{text}"
    else:
        # A display: its math in display style, such as cases and matrices,
        # its text wrapped, ragged right, at the width.
        document_class = rf"\documentclass[border=1pt,varwidth={width:.1f}pt]{{standalone}}"
        body = rf"{style}\raggedright\everymath{{\displaystyle}}{text}"
    return document_class + "\n" + PREAMBLE + r"\begin{document}" + body + "\n" + r"\end{document}" + "\n"


@lru_cache(maxsize=None)
def text_image(text: str, color: tuple, bold: bool, width: float | None = None) -> Path:
    """Return the image of ``text``, in ``color`` (an RGB tuple), bold if ``bold``, one line or, given a ``width``, a display (see ``_document``), typesetting it first if it is not in TEXT_DIR yet."""
    document = _document(text, color, bold, width)
    name = hashlib.sha256(document.encode("utf-8")).hexdigest()[:20]
    path = TEXT_DIR / f"{name}.png"
    if path.exists():
        return path
    for tool in ("xelatex", "pdftocairo"):
        if shutil.which(tool) is None:
            raise RuntimeError(f"Typesetting the label {text!r} needs {tool} on the PATH.")
    TEXT_DIR.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as work:
        work_dir = Path(work)
        (work_dir / "label.tex").write_text(document, encoding="utf-8")
        compiled = subprocess.run(
            ["xelatex", "-interaction=nonstopmode", "-halt-on-error", "label.tex"],
            cwd=work_dir,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if compiled.returncode != 0:
            errors = [line for line in compiled.stdout.splitlines() if line.startswith("!")] or compiled.stdout.splitlines()[-10:]
            raise RuntimeError(f"Typesetting the label {text!r} failed:\n" + "\n".join(errors))
        # One PDF point per pixel: the document's sizes are in pixels.
        subprocess.run(
            ["pdftocairo", "-png", "-transp", "-r", "72", "-singlefile", "label.pdf", "label"],
            cwd=work_dir,
            check=True,
            capture_output=True,
        )
        shutil.move(work_dir / "label.png", path)
    return path


# The size, in pixels, of displays: a little larger than the key points.
DISPLAY_SIZE = 40


def display(
    text: str, x: float, y: float, size: float = DISPLAY_SIZE, color=BLACK, opacity: float = 1.0, width: float | None = None, bold: bool = False,
) -> Picture:
    """Return ``text`` typeset as a display, a picture to place like a formula's (see ``Picture``): text with math, or math alone, in display style.

    Like a label's, its text and math are set in the labels' font, here at
    ``size`` pixels; unlike a label's, it can span several lines, such as a
    system of equations or a matrix, and wraps, ragged right, at ``width``
    pixels, by default a whole slide's width. (x, y) is its top-left corner,
    on a slide or in a diagram.
    """
    scale = size / REFERENCE_SIZE
    reference_width = (width if width is not None else 1920.0) / scale
    path = text_image(text, tuple(color[:3]), bold, reference_width)
    return Picture(path, x, y, opacity=opacity, scale=scale)


def display_size(text: str, size: float = DISPLAY_SIZE, color=BLACK, width: float | None = None, bold: bool = False) -> tuple[float, float]:
    """Return the (width, height), in pixels, that ``display`` would draw ``text`` at, typesetting it first if needed."""
    picture = display(text, 0.0, 0.0, size, color, width=width, bold=bold)
    image_width, image_height = picture_size(picture.path)
    return image_width * picture.scale, image_height * picture.scale
