"""The course as a reference: where each slide sits in the video, what it shows and says, and a picture of each of its beats.

The index is meant for readers and agents who teach from the course, or
cite it: a slide's page, ``slides/<slide>.md``, gives its explanation, its
headline and key points as text, its references, and its narration cut at
its beats. Each beat's section links to the second of the video where it
starts and shows the slide as it stands at the beat's end, in
``slides/<slide>/<nn>_<beat>.png``. ``slides/README.md`` lists the slides,
and ``slides/index.json`` holds the same in data.

Everything comes from what the course already publishes:

- each slide's script: its title, docstring, ``HEADLINE``, key points
  (``POINTS``), ``REFERENCES`` and ``CUES``;
- ``narration/<slide>.beats.json`` and ``<slide>.words.json``: when each
  beat starts, and every word spoken with its time;
- ``narration/video.json``: where each slide starts in the video, written
  by ``scripts/assemble.py`` (see ``write_timeline``).

``scripts/export_slide_pictures.py`` renders the pictures and
``scripts/export_slide_index.py`` writes the pages.
"""

from __future__ import annotations

import importlib
import json
import re
from dataclasses import dataclass
from pathlib import Path

from discover_spacetime.narration import (
    COURSE_ROOT,
    NARRATION_DIR,
    timing_file,
    transcript_file,
)
from discover_spacetime.slides import CHAPTERS
from spacetime_lab.narration import END_HOLD_SECONDS

COURSE_TITLE = "Discover Spacetime in 1+1 Dimensions"
AUTHOR = "Nicolas A. Blanc"
VIDEO_URL = "https://www.youtube.com/watch?v=_al6HVy9toc"
REPOSITORY_URL = "https://github.com/blancnicolasa/spacetime-lab"
# The repository as GitHub Pages serves it: every file at its path.
SITE_URL = "https://blancnicolasa.github.io/spacetime-lab"
DOI = "10.5281/zenodo.24449073"

TIMELINE_FILE = NARRATION_DIR / "video.json"
INDEX_DIR = COURSE_ROOT / "slides"
SLIDE_NAME = re.compile(r"^slide_(\d)_(\d{2})(b?)_\w+$")

# A beat's picture is taken this long before the beat ends: the step it
# starts is drawn, the next one not yet begun.
PICTURE_LEAD_SECONDS = 0.3
# A word belongs to the beat starting at most this long after it: the cue's
# first word may be heard a little before its beat.
WORD_SLACK_SECONDS = 0.05
# A beat whose picture differs from the last one kept by at most this many
# pixels shares that picture: a pulse, faded by the beat's end, leaves the
# slide as it was. Even a small change is content: a value appearing changes
# about 900 pixels, a short key point over 2000.
SAME_PICTURE_PIXELS = 50
# How much a pixel's grey level must change, of 255, to count as changed:
# more than the palette's rounding.
PIXEL_TOLERANCE = 8
# In each slide's folder, the picture each beat shows, by beat.
PICTURES_FILE = "pictures.json"
# The slides' titles where their scripts have none.
TITLES = {"slide_0_00_cover": "Cover", "slide_5_00_back_cover": "Back cover"}


# ---------------------------------------------------------------- the video


def write_timeline(lengths: dict[str, float]) -> Path:
    """Write where each slide starts in the video and how long it lasts, given each slide's length in order; return the file."""
    start, slides = 0.0, []
    for slide, seconds in lengths.items():
        slides.append({"slide": slide, "start": round(start, 3), "seconds": round(seconds, 3)})
        start += seconds
    TIMELINE_FILE.write_text(
        json.dumps({"video": VIDEO_URL, "seconds": round(start, 3), "slides": slides}, indent=1) + "\n",
        encoding="utf-8",
    )
    return TIMELINE_FILE


def timeline() -> dict[str, tuple[float, float]]:
    """Return each slide's start in the video and its length, in seconds, by name, in order."""
    data = json.loads(TIMELINE_FILE.read_text(encoding="utf-8"))
    return {entry["slide"]: (entry["start"], entry["seconds"]) for entry in data["slides"]}


def clock(seconds: float) -> str:
    """Return ``seconds`` as a video's time: m:ss, or h:mm:ss past an hour."""
    hours, rest = divmod(int(seconds), 3600)
    minutes, secs = divmod(rest, 60)
    return f"{hours}:{minutes:02d}:{secs:02d}" if hours else f"{minutes}:{secs:02d}"


def video_link(seconds: float) -> str:
    """Return the link that plays the video from ``seconds``."""
    return f"{VIDEO_URL}&t={int(seconds)}s"


def number(slide: str) -> str:
    """Return the slide's number as the course writes it, such as 3.11, or 1.04b for an interlude."""
    chapter, index, interlude = SLIDE_NAME.match(slide).groups()
    return f"{chapter}.{index}{interlude}"


# -------------------------------------------------------------- the sections


@dataclass
class Section:
    """A stretch of a slide: one beat of its animation, from its start to the next, with the words spoken meanwhile."""

    index: int
    name: str
    cue: str | None
    start: float
    end: float
    text: str

    @property
    def picture_seconds(self) -> float:
        """Return when, in the slide, the section's picture is taken: just before it ends, once its step is drawn."""
        return max(self.start + (self.end - self.start) / 2, self.end - PICTURE_LEAD_SECONDS)

    @property
    def picture(self) -> str:
        """Return the picture's file name, in the slide's folder."""
        return f"{self.index:02d}_{self.name}.png"


def sections(slide: str, cues: dict[str, str], seconds: float) -> list[Section]:
    """Return the slide's sections: for a narrated slide, its opening words if any, then one per beat; otherwise one for the whole slide."""
    if not timing_file(slide).exists():
        return [Section(1, "card", None, 0.0, seconds, "")]
    timing = json.loads(timing_file(slide).read_text(encoding="utf-8"))
    words = json.loads(transcript_file(slide).read_text(encoding="utf-8"))["words"]
    beats = sorted(timing["beats"].items(), key=lambda item: item[1])
    end = timing["audio_seconds"] + END_HOLD_SECONDS
    starts = [("opening", 0.0)] + beats
    texts = [[] for _ in starts]
    for word in words:
        owner = max(index for index, (_, start) in enumerate(starts) if index == 0 or start <= word["start"] + WORD_SLACK_SECONDS)
        texts[owner].append(word["text"])
    result = []
    for index, ((name, start), text) in enumerate(zip(starts, texts)):
        if name == "opening" and not text:
            continue
        stop = starts[index + 1][1] if index + 1 < len(starts) else end
        result.append(Section(index, name, cues.get(name), start, stop, " ".join(text)))
    return result


# ------------------------------------------------------------------ the text


def _replace_command(text: str, command: str, before: str, after: str) -> str:
    r"""Replace each ``\command{...}`` in ``text`` by its argument between ``before`` and ``after``, braces matched."""
    opening = "\\" + command + "{"
    while (position := text.find(opening)) >= 0:
        depth, end = 1, position + len(opening)
        while depth:
            depth += {"{": 1, "}": -1}.get(text[end], 0)
            end += 1
        text = text[:position] + before + text[position + len(opening):end - 1] + after + text[end:]
    return text


# A numbered badge, as slide 3.04 numbers its steps: a navy box around a white digit.
_BADGE = re.compile(r"\{\\setlength\{\\fboxsep\}.*?\\mathbf\{(\d+)\}\$\}\}\}")
# A color around a few symbols, {\color{time} 3}, and a color alone, \color{time}.
_COLORED = re.compile(r"\{\\color\{\w+\}\s*([^{}]*)\}")
_COLOR = re.compile(r"\\color\{\w+\}\s*")


def plain(latex: str) -> str:
    r"""Return a slide's text as Markdown: math kept as $...$ LaTeX, without colors; bold as **...**; a footnote mark as [1]; line breaks as " — "."""
    text = _BADGE.sub(r"(\1)", latex)
    text = _COLORED.sub(r"\1", text)
    text = _COLOR.sub("", text)
    text = _replace_command(text, "textbf", "**", "**")
    text = re.sub(r"\$\^\{([\d,]+)\}\$", r"[\1]", text)
    # A line break between lines of text, not between a matrix's rows: those sit inside $...$.
    parts = text.split("$")
    for index in range(0, len(parts), 2):
        parts[index] = re.sub(r"\\\\(\[[\d.]+pt\])?|\n+", "\n", parts[index]).replace("--", "–").replace("\\%", "%").replace("\\,", " ")
    text = "$".join(parts)
    return " — ".join(line.strip() for line in text.split("\n") if line.strip())


def _timed_texts(module, suffix: str) -> list[str]:
    """Return the texts of the module's lists of (time, text) named with ``suffix``, as slides list their key points and headlines, in time order."""
    items = []
    for name, value in vars(module).items():
        if name.isupper() and (name.endswith(suffix) or name.startswith(suffix)) and isinstance(value, list):
            items += [
                item for item in value
                if isinstance(item, tuple) and len(item) == 2 and isinstance(item[0], (int, float)) and isinstance(item[1], str)
            ]
    return [plain(text) for _, text in sorted(items, key=lambda item: item[0])]


def _docstring(module) -> tuple[str, list[str]]:
    """Return the docstring's summary, without its "Slide 3.11:" prefix, and its explanation: the paragraphs before the one on the slide's layout, each on one line."""
    paragraphs = [" ".join(paragraph.split()) for paragraph in (module.__doc__ or "").strip().split("\n\n")]
    summary = re.sub(r"^Slide [\d.]+b?:\s*", "", paragraphs[0])
    summary = summary[0].upper() + summary[1:]
    explanation = []
    for paragraph in paragraphs[1:]:
        if re.match(r"Chapter \d", paragraph):
            break
        explanation.append(paragraph.replace("``", "`"))
    return summary, explanation


@dataclass
class Slide:
    """One slide of the course, as the index presents it."""

    name: str
    number: str
    title: str
    chapter: int
    summary: str
    explanation: list[str]
    headline: list[str]
    points: list[str]
    references: list[str]
    start: float
    seconds: float
    sections: list[Section]

    @property
    def chapter_name(self) -> str:
        """Return the chapter's name, or "Opening" and "Closing" around the chapters."""
        if 1 <= self.chapter <= len(CHAPTERS):
            return CHAPTERS[self.chapter - 1]
        return "Opening" if self.chapter == 0 else "Closing"


def load(slide: str, place: tuple[float, float]) -> Slide:
    """Return the slide ``slide``, read from its script and its narration, at ``place``, its start in the video and its length."""
    module = importlib.import_module(slide)
    summary, explanation = _docstring(module)
    interlude = getattr(module, "INTERLUDE", None)
    title = getattr(module, "TITLE", None) or TITLES.get(slide) or f"Interlude: {interlude.next_text}"
    headline = _timed_texts(module, "HEADLINE")
    if interlude is not None:
        # The card says it all; its docstring only describes the card.
        headline, explanation = [interlude.so_far, f"Next: {interlude.next_text}"], []
    references = [plain(citation) for _, group in getattr(module, "REFERENCES", []) for citation in group]
    start, seconds = place
    return Slide(
        name=slide,
        number=number(slide),
        title=title,
        chapter=int(SLIDE_NAME.match(slide).group(1)),
        summary=summary,
        explanation=explanation,
        headline=headline,
        points=_timed_texts(module, "POINTS"),
        references=references,
        start=start,
        seconds=seconds,
        sections=sections(slide, getattr(module, "CUES", {}), seconds),
    )


def slides() -> list[Slide]:
    """Return every slide of the video, in order."""
    return [load(slide, place) for slide, place in timeline().items()]


def write_pictures(slide: str, shown: dict[str, str]) -> Path:
    """Write which picture each beat of ``slide`` shows, by beat; return the file."""
    path = INDEX_DIR / slide / PICTURES_FILE
    path.write_text(json.dumps(shown, indent=1) + "\n", encoding="utf-8")
    return path


def pictures(slide: str) -> dict[str, str]:
    """Return which picture each beat of ``slide`` shows, by beat: its own, or an earlier beat's when the slide has not changed."""
    path = INDEX_DIR / slide / PICTURES_FILE
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def picture_url(slide: str, picture: str) -> str:
    """Return the public address of a slide's picture."""
    return f"{SITE_URL}/course/slides/{slide}/{picture}"
