"""Render every formula in formulas.txt to a transparent PNG in picture-gen/.

Each non-comment line of formulas.txt is ``name: LaTeX``, the LaTeX in math
mode. Every formula is compiled with ``latex``, in MATH_FONT, into a page of its own and
cropped to its ink by ``dvipng``, onto a transparent background, at
FORMULA_DPI, so its text matches the slides' labels. The series' colors are
defined for the formulas to use, with the same values as the diagrams': time,
space and rapidity, and the observers' identity colors, gold and purple.

Only formulas that changed since the last run are rendered again: a hash of
each formula, with the preamble and resolution it was rendered with, is kept
in picture-gen/hashes.json. Pictures of formulas no longer in the file are
removed.

Needs a LaTeX distribution with ``latex`` and ``dvipng`` on the PATH, such
as MiKTeX or TeX Live. Run it from anywhere::

    python scripts/generate_formulas.py
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from spacetime_lab.geometry import BLUE, GOLD, PURPLE, RED  # noqa: E402

FORMULAS_FILE = PROJECT_ROOT / "formulas.txt"
OUTPUT_DIR = PROJECT_ROOT / "picture-gen"
HASHES_FILE = OUTPUT_DIR / "hashes.json"

# The math font: CM Bright, a light sans-serif that sits well beside the
# slides' Inter labels. "computer_modern" is LaTeX's classic serif font;
# "arev" is closer to Inter's shapes but heavier and about a quarter larger.
MATH_FONT = "cmbright"
MATH_FONT_PACKAGES = {
    "computer_modern": "",
    "cmbright": r"\usepackage{cmbright}",
    "arev": r"\usepackage{arev}",
}

# The resolution formulas are rendered at: LaTeX's 10 pt text comes out about
# as tall as the slides' 30-pixel labels.
FORMULA_DPI = 300

PREAMBLE = rf"""\documentclass[10pt]{{article}}
\usepackage{{amsmath}}
\usepackage{{xcolor}}
\definecolor{{time}}{{RGB}}{{{BLUE[0]},{BLUE[1]},{BLUE[2]}}}
\definecolor{{space}}{{RGB}}{{{RED[0]},{RED[1]},{RED[2]}}}
\definecolor{{rapidity}}{{RGB}}{{{PURPLE[0]},{PURPLE[1]},{PURPLE[2]}}}
\definecolor{{gold}}{{RGB}}{{{GOLD[0]},{GOLD[1]},{GOLD[2]}}}
\definecolor{{purple}}{{RGB}}{{{PURPLE[0]},{PURPLE[1]},{PURPLE[2]}}}
{MATH_FONT_PACKAGES[MATH_FONT]}
\pagestyle{{empty}}
"""

NAME = re.compile(r"[A-Za-z][A-Za-z0-9_]*")


def read_formulas(path: Path) -> dict[str, str]:
    """Return the formulas in ``path``, by name, in file order."""
    formulas = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        name, separator, latex = line.partition(":")
        name, latex = name.strip(), latex.strip()
        if not separator or not NAME.fullmatch(name) or not latex:
            raise ValueError(f"{path.name}, line {number}: expected 'name: LaTeX', got {line!r}")
        if name in formulas:
            raise ValueError(f"{path.name}, line {number}: formula {name!r} is defined twice")
        formulas[name] = latex
    return formulas


def formula_hash(latex: str) -> str:
    """Return a hash of everything a formula's picture depends on."""
    return hashlib.sha256(f"{PREAMBLE}\n{FORMULA_DPI}\n{latex}".encode("utf-8")).hexdigest()


def render(name: str, latex: str, output: Path) -> None:
    """Render one formula to ``output``, a PNG cropped to its ink on a transparent background."""
    document = PREAMBLE + "\\begin{document}\n$\\displaystyle " + latex + "$\n\\end{document}\n"
    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        (folder / "formula.tex").write_text(document, encoding="utf-8")
        compiled = subprocess.run(
            ["latex", "-interaction=nonstopmode", "-halt-on-error", "formula.tex"],
            cwd=folder, capture_output=True, text=True,
        )
        if compiled.returncode != 0:
            errors = [line for line in compiled.stdout.splitlines() if line.startswith("!")] or compiled.stdout.splitlines()[-10:]
            raise RuntimeError(f"LaTeX failed on formula {name!r}:\n" + "\n".join(errors))
        subprocess.run(
            ["dvipng", "-q", "-T", "tight", "-bg", "Transparent", "-D", str(FORMULA_DPI), "-o", str(output), "formula.dvi"],
            cwd=folder, check=True, capture_output=True,
        )


def main() -> None:
    formulas = read_formulas(FORMULAS_FILE)
    OUTPUT_DIR.mkdir(exist_ok=True)
    hashes = json.loads(HASHES_FILE.read_text(encoding="utf-8")) if HASHES_FILE.exists() else {}
    rendered = 0
    for name, latex in formulas.items():
        output = OUTPUT_DIR / f"{name}.png"
        digest = formula_hash(latex)
        if hashes.get(name) == digest and output.exists():
            continue
        render(name, latex, output)
        hashes[name] = digest
        rendered += 1
        print(f"rendered {output.relative_to(PROJECT_ROOT)}")
    # Pictures of formulas no longer in the file.
    for stale in set(hashes) - set(formulas):
        (OUTPUT_DIR / f"{stale}.png").unlink(missing_ok=True)
        del hashes[stale]
        print(f"removed picture-gen/{stale}.png")
    HASHES_FILE.write_text(json.dumps(hashes, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"{len(formulas)} formulas, {rendered} rendered, the rest up to date.")


if __name__ == "__main__":
    main()
