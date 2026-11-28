"""Write the slide index: a page per slide, beat by beat, with its pictures, and the list of slides, for readers and agents who teach from the course.

    python scripts/export_slide_index.py

Writes ``slides/<slide>.md`` for every slide of the video,
``slides/README.md``, the list of slides with how to use and cite them, and
``slides/index.json``, the same in data, with every picture's public
address. Everything is read from the slides' scripts and the published
narration (see ``discover_spacetime.slide_index``); the pictures come from
``scripts/export_slide_pictures.py``, to run first. Run both again whenever
a slide changes.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))
sys.path.insert(0, str(PROJECT_ROOT / "examples"))

from discover_spacetime.slide_index import (  # noqa: E402
    AUTHOR,
    COURSE_TITLE,
    DOI,
    INDEX_DIR,
    REPOSITORY_URL,
    SITE_URL,
    VIDEO_URL,
    Slide,
    clock,
    picture_url,
    pictures,
    slides,
    video_link,
)

YEAR = 2026
LICENSE_URL = "https://creativecommons.org/licenses/by/4.0/"


def citation(slide: Slide) -> str:
    """Return how to cite the slide."""
    return (
        f'{AUTHOR}, *{COURSE_TITLE}: From Galileo to Einstein\'s gravity* ({YEAR}), '
        f'slide {slide.number}, "{slide.title}", video at {clock(slide.start)}. '
        f"https://doi.org/{DOI}"
    )


def length(seconds: float) -> str:
    """Return a slide's length as m:ss."""
    return clock(seconds)


def slide_page(slide: Slide, previous: Slide | None, following: Slide | None) -> str:
    """Return the Markdown page of ``slide``."""
    lines = [
        f"# {slide.number} {slide.title}",
        "",
        f"*{COURSE_TITLE}*, by {AUTHOR}. Chapter {slide.chapter}: {slide.chapter_name}. "
        f"[Watch it from {clock(slide.start)}]({video_link(slide.start)}) ({length(slide.seconds)}). "
        f"Its script: [`{slide.name}.py`](../examples/{slide.name}.py).",
        "",
        f"**{slide.summary}**",
        "",
    ]
    for paragraph in slide.explanation:
        lines += [paragraph, ""]
    if slide.headline or slide.points:
        lines += ["## On the slide", ""]
        if slide.headline:
            lines += ["Headline, in turn:", ""] + [f"- {text}" for text in slide.headline] + [""]
        if slide.points:
            lines += ["Key points, in order:", ""] + [f"- {text}" for text in slide.points] + [""]
    if slide.references:
        lines += ["## References", ""] + [f"{index}. {text}" for index, text in enumerate(slide.references, 1)] + [""]
    narrated = any(section.text for section in slide.sections)
    lines += [
        "## Beat by beat" if narrated else "## The slide",
        "",
    ]
    if narrated:
        lines += [
            "Each section starts at a beat of the animation: its time in the video, the words spoken until the next "
            "beat, and the slide as it stands at the section's end.",
            "",
        ]
    shown_pictures = pictures(slide.name)
    owners = {section.picture: section.name for section in slide.sections}
    for section in slide.sections:
        at = slide.start + section.start
        heading = f"### [{clock(at)}]({video_link(at)}) `{section.name}`"
        if section.cue:
            heading += f', cue "{section.cue}"'
        lines += [heading, ""]
        if section.text:
            lines += [f"> {section.text}", ""]
        picture = shown_pictures.get(section.name, section.picture)
        if picture != section.picture:
            lines += [f"The slide looks as at the end of `{owners[picture]}`: [its picture]({slide.name}/{picture}).", ""]
            continue
        shown = slide.start + section.picture_seconds
        lines += [f"![Slide {slide.number}, {slide.title}, at {clock(shown)}]({slide.name}/{picture})", ""]
    lines += ["## Cite", "", citation(slide) + f" Licensed [CC BY 4.0]({LICENSE_URL}).", ""]
    around = []
    if previous is not None:
        around.append(f"Previous: [{previous.number} {previous.title}]({previous.name}.md)")
    around.append("[All slides](README.md)")
    if following is not None:
        around.append(f"Next: [{following.number} {following.title}]({following.name}.md)")
    lines += [" · ".join(around), ""]
    return "\n".join(lines)


GUIDE = f"""\
# {COURSE_TITLE}, slide by slide

*From Galileo to Einstein's gravity*, by {AUTHOR}: an {{minutes}}-minute
[video]({VIDEO_URL}) that explains relativity with geometry first, in one
dimension of space and one of time. This folder opens it up slide by slide,
for teachers, learners and AI agents who explain physics with it.

Each slide's page gives what the slide teaches, its headline and key points
as text, the works it cites, and its narration cut at the beats of its
animation. Each beat links to its second in the video, quotes the words
spoken, and shows the slide as it stands at the beat's end. The pictures are
frames of the video, rendered from the slide's script; nothing on them is
drawn by hand. A beat that only stresses what is already there, such as a
pulse, points to the picture before it.

## Teaching with the course

- **Find the slide.** The table below names what each slide teaches; its
  page lists its key points. The slides build on one another, so the slides
  before one are the ones it assumes.
- **Show the picture of the beat you explain**, and link the video at that
  beat, so the learner sees and hears the course's own explanation.
- **Keep the course's words apart from yours.** Quote the narration as the
  course's, with credit; a paraphrase or a further explanation is yours, and
  should read as yours.
- **Keep its conventions.** Time runs up and space to the right; c = 1, so
  light moves along the diagonals; time is blue, space red; events and
  vectors are written time first, (t, x).
- **Do not imitate the author's voice**, and say so when a narration is
  synthesized or translated.
- **Cite it** as each page's "Cite" section shows: author, course, slide
  number and title, time in the video, and the DOI
  [{DOI}](https://doi.org/{DOI}).

To accompany a student watching the video, slide by slide, see
[Studying with an AI companion](../STUDY.md).

The course content is licensed [CC BY 4.0]({LICENSE_URL}): share and adapt
it, with credit to "{COURSE_TITLE}, by {AUTHOR}", and say what you changed.
The code that draws it is MIT licensed: see the
[repository]({REPOSITORY_URL}).

## The slides

[`index.json`](index.json) holds the same in data: each slide with its
key points, and each beat with its time, words and picture's address,
under {SITE_URL}/course/slides/.

| Slide | Title | In the video | Length |
| --- | --- | --- | --- |
"""


def guide(all_slides: list[Slide]) -> str:
    """Return the list of slides, with how to teach from them and cite them."""
    total = all_slides[-1].start + all_slides[-1].seconds
    rows, chapter = [], None
    for slide in all_slides:
        if slide.chapter != chapter and 1 <= slide.chapter <= 4:
            rows.append(f"| **{slide.chapter}** | **{slide.chapter_name}** | | |")
        chapter = slide.chapter
        rows.append(
            f"| {slide.number} | [{slide.title}]({slide.name}.md) | "
            f"[{clock(slide.start)}]({video_link(slide.start)}) | {length(slide.seconds)} |"
        )
    return GUIDE.format(minutes=round(total / 60)) + "\n".join(rows) + "\n"


def data(all_slides: list[Slide]) -> dict:
    """Return the index as data."""
    return {
        "course": COURSE_TITLE,
        "author": AUTHOR,
        "video": VIDEO_URL,
        "doi": DOI,
        "license": "CC-BY-4.0",
        "slides": [
            {
                "slide": slide.name,
                "number": slide.number,
                "title": slide.title,
                "chapter": slide.chapter,
                "chapter_name": slide.chapter_name,
                "summary": slide.summary,
                "explanation": slide.explanation,
                "headline": slide.headline,
                "key_points": slide.points,
                "references": slide.references,
                "start": slide.start,
                "seconds": slide.seconds,
                "video": video_link(slide.start),
                "page": f"{SITE_URL}/course/slides/{slide.name}.md",
                "script": f"{SITE_URL}/course/examples/{slide.name}.py",
                "beats": [
                    {
                        "beat": section.name,
                        "cue": section.cue,
                        "start": round(slide.start + section.start, 2),
                        "end": round(slide.start + section.end, 2),
                        "video": video_link(slide.start + section.start),
                        "words": section.text,
                        "picture": picture_url(slide.name, shown[section.name]),
                        "unchanged": shown[section.name] != section.picture,
                    }
                    for section in slide.sections
                ],
            }
            for slide in all_slides
            for shown in [shown_by_beat(slide)]
        ],
    }


def shown_by_beat(slide: Slide) -> dict[str, str]:
    """Return the picture each beat of ``slide`` shows, by beat: its own unless the export found the slide unchanged."""
    shown = pictures(slide.name)
    return {section.name: shown.get(section.name, section.picture) for section in slide.sections}


def main() -> None:
    all_slides = slides()
    INDEX_DIR.mkdir(exist_ok=True)
    missing = [
        f"{slide.name}/{picture}"
        for slide in all_slides
        for picture in sorted(set(shown_by_beat(slide).values()))
        if not (INDEX_DIR / slide.name / picture).exists()
    ]
    for index, slide in enumerate(all_slides):
        previous = all_slides[index - 1] if index > 0 else None
        following = all_slides[index + 1] if index + 1 < len(all_slides) else None
        (INDEX_DIR / f"{slide.name}.md").write_text(slide_page(slide, previous, following), encoding="utf-8")
    (INDEX_DIR / "README.md").write_text(guide(all_slides), encoding="utf-8")
    (INDEX_DIR / "index.json").write_text(json.dumps(data(all_slides), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(all_slides)} slide pages, README.md and index.json in {INDEX_DIR}.")
    if missing:
        print(f"Warning: {len(missing)} pictures are missing; run scripts/export_slide_pictures.py. First: {missing[0]}")


if __name__ == "__main__":
    main()
