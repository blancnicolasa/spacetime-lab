"""Assemble the full video: render every slide with its sound, join them in order, and list the YouTube chapters.

    python scripts/assemble.py --fps 30              # the final video, overnight
    python scripts/assemble.py --fps 30 --resume     # after an interruption
    python scripts/assemble.py --root artifacts --no-render   # join the drafts as they are

The slides are the examples named ``slide_<chapter>_<nn>[b]_<name>``, in
name order: the cover, the outline, the chapters with their interludes,
the back cover. Each is rendered with its sound, at ``--fps``, into its own
folder under ``--root`` (``artifacts/final`` by default, so the drafts in
``artifacts`` stay as they are), ``--jobs`` at a time:

- a narrated slide with its latest take, ``<slide>_take_<n>``, the highest
  ``n`` (see ``scripts/narrate.py``);
- a slide with music, ``<slide>_music``, such as the cover (see
  ``scripts/add_music.py``);
- an interlude with the cover's music, from INTERLUDE_MUSIC_START seconds in.

Each slide's log goes to ``<root>/logs``. Then every clip's sound is made
alike, stereo at 48 kHz, so the clips join without re-encoding the video,
and they are joined into ``<root>/discover_spacetime.mp4``. Last, the
YouTube chapters, one per course chapter and one per interlude, which
starts the part it announces, titled by its "Next" line, are printed and
written to ``<root>/youtube_chapters.txt``, ready for the video's
description. The slides' places in the video, where each starts and how
long it lasts, are written to ``narration/video.json``, published with the
course (see ``discover_spacetime.slide_index``).
"""

from __future__ import annotations

import argparse
import importlib
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
EXAMPLES_DIR = PROJECT_ROOT / "examples"
AUDIO_DIR = PROJECT_ROOT / "audio"
SCRIPTS_DIR = PROJECT_ROOT / "scripts"

sys.path.insert(0, str(PROJECT_ROOT / "src"))
sys.path.insert(0, str(EXAMPLES_DIR))

from spacetime_lab.animation import ARTIFACTS_ROOT_ENV  # noqa: E402
from spacetime_lab.artifacts import resolve_artifact_dir  # noqa: E402
from discover_spacetime.slide_index import write_timeline  # noqa: E402
from discover_spacetime.slides import CHAPTERS  # noqa: E402

SLIDE_PATTERN = re.compile(r"^slide_(\d)_(\d{2})(b?)_\w+$")
COVER_MUSIC = Path("audio/slide_0_00_cover/slide_0_00_cover_music.m4a")
INTERLUDE_MUSIC_START = 0.5
OUTPUT_NAME = "discover_spacetime.mp4"
CHAPTERS_NAME = "youtube_chapters.txt"
# YouTube's shortest chapter, in seconds.
MIN_CHAPTER_SECONDS = 10.0


def slides() -> list[str]:
    """Return the slides, in presentation order."""
    return sorted(path.stem for path in EXAMPLES_DIR.glob("slide_*.py") if SLIDE_PATTERN.match(path.stem))


def latest_take(slide: str) -> str | None:
    """Return the name of the slide's latest recorded take, ``take_<n>`` with the highest ``n``, or None."""
    numbers = [
        int(match.group(1))
        for path in (AUDIO_DIR / slide).glob(f"{slide}_take_*.*")
        if path.suffix != ".json" and (match := re.fullmatch(rf"{slide}_take_(\d+)", path.stem))
    ]
    return f"take_{max(numbers)}" if numbers else None


def render_plan(slide: str, fps: int) -> tuple[list[str], str]:
    """Return the command rendering ``slide`` with its sound, and the name of the take it writes."""
    python = sys.executable
    if "b_interlude" in slide:
        return [python, str(SCRIPTS_DIR / "add_music.py"), slide, "music", "--music", str(COVER_MUSIC), "--start", str(INTERLUDE_MUSIC_START), "--fps", str(fps)], "music"
    if any((AUDIO_DIR / slide).glob(f"{slide}_music.*")):
        return [python, str(SCRIPTS_DIR / "add_music.py"), slide, "music", "--fps", str(fps)], "music"
    take = latest_take(slide)
    if take is None:
        raise SystemExit(f"{slide} has no recording, no music and is no interlude: record it, or leave it out of the slides.")
    return [python, str(SCRIPTS_DIR / "narrate.py"), slide, take, "--fps", str(fps)], take


def clip_path(slide: str, take: str, root: Path) -> Path:
    """Return where the slide's video with its sound is written."""
    return PROJECT_ROOT / resolve_artifact_dir(slide, "video", root) / f"{slide}_{take}.mp4"


def render(slide: str, command: list[str], root: Path) -> tuple[str, float]:
    """Render ``slide`` with ``command``, its output in ``<root>/logs``; return it and how long it took, in seconds."""
    logs = PROJECT_ROOT / root / "logs"
    logs.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, **{ARTIFACTS_ROOT_ENV: str(root)})
    start = time.monotonic()
    with open(logs / f"{slide}.log", "w", encoding="utf-8") as log:
        result = subprocess.run(command, cwd=PROJECT_ROOT, env=env, stdout=log, stderr=subprocess.STDOUT)
    if result.returncode != 0:
        raise RuntimeError(f"{slide} failed; see {logs / f'{slide}.log'}")
    return slide, time.monotonic() - start


def seconds_of(video: Path) -> float:
    """Return the duration of ``video``, in seconds."""
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(video)],
        check=True, capture_output=True, text=True,
    )
    return float(result.stdout)


def normalized(clip: Path, folder: Path) -> Path:
    """Return a copy of ``clip`` with its sound stereo at 48 kHz, padded with silence to the video's length, its video untouched, so all clips join alike, without gaps in the sound."""
    output = folder / clip.name
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(clip), "-map", "0:v", "-map", "0:a", "-c:v", "copy",
         "-af", "aresample=48000,apad", "-ac", "2", "-c:a", "aac", "-b:a", "192k", "-shortest", str(output)],
        check=True,
    )
    return output


def join(clips: list[Path], output: Path) -> None:
    """Join ``clips`` into ``output``, without re-encoding, ready for streaming."""
    listing = output.with_suffix(".txt")
    listing.write_text("".join(f"file '{clip.as_posix()}'\n" for clip in clips), encoding="utf-8")
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(listing), "-c", "copy", "-movflags", "+faststart", str(output)],
        check=True,
    )
    listing.unlink()


def timestamp(seconds: float) -> str:
    """Return ``seconds`` as YouTube writes a chapter's start: m:ss, or h:mm:ss past an hour."""
    whole = int(seconds)
    hours, rest = divmod(whole, 3600)
    minutes, secs = divmod(rest, 60)
    return f"{hours}:{minutes:02d}:{secs:02d}" if hours else f"{minutes}:{secs:02d}"


def chapter_title(order: list[str], index: int) -> str | None:
    """Return the title of the YouTube chapter that the slide ``order[index]`` starts, or None if it starts none.

    The cover opens the video; a course chapter's first slide starts it,
    unless an interlude just before already did; an interlude starts the
    part it announces: the next course chapter, named as on the band, or,
    within a chapter, the part its "Next" line names; the back cover closes.
    """
    slide = order[index]
    chapter = int(SLIDE_PATTERN.match(slide).group(1))
    if index == 0:
        return "Welcome"
    if "b_interlude" in slide:
        following = int(SLIDE_PATTERN.match(order[index + 1]).group(1)) if index + 1 < len(order) else chapter
        if following != chapter and 1 <= following <= len(CHAPTERS):
            return f"{following} {CHAPTERS[following - 1]}"
        return importlib.import_module(slide).INTERLUDE.next_text
    previous = order[index - 1]
    previous_chapter = int(SLIDE_PATTERN.match(previous).group(1))
    if chapter != previous_chapter and "b_interlude" not in previous:
        return f"{chapter} {CHAPTERS[chapter - 1]}" if 1 <= chapter <= len(CHAPTERS) else "Closing words"
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--fps", type=int, default=30, help="the video's frame rate: 30 for the final video, 10 for a quick draft")
    parser.add_argument("--root", type=Path, default=Path("artifacts/final"), help="where the clips and the video are written")
    parser.add_argument("--jobs", type=int, default=4, help="how many slides to render at a time")
    parser.add_argument("--resume", action="store_true", help="skip the slides whose clip is already there, e.g. after an interruption")
    parser.add_argument("--no-render", action="store_true", help="join the clips already under --root, rendering none")
    args = parser.parse_args()

    order = slides()
    plans = {slide: render_plan(slide, args.fps) for slide in order}
    clips = {slide: clip_path(slide, take, args.root) for slide, (_, take) in plans.items()}

    if not args.no_render:
        todo = [slide for slide in order if not (args.resume and clips[slide].exists())]
        print(f"Rendering {len(todo)} of {len(order)} slides at {args.fps} fps, {args.jobs} at a time, into {args.root} ...", flush=True)
        start = time.monotonic()
        failures = []
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            futures = {pool.submit(render, slide, plans[slide][0], args.root): slide for slide in todo}
            for done, future in enumerate(as_completed(futures), 1):
                try:
                    slide, seconds = future.result()
                    print(f"  [{done}/{len(todo)}] {slide}: {seconds / 60:.1f} min", flush=True)
                except RuntimeError as error:
                    failures.append(futures[future])
                    print(f"  [{done}/{len(todo)}] {error}", flush=True)
        print(f"Rendered in {(time.monotonic() - start) / 3600:.1f} h.", flush=True)
        if failures:
            raise SystemExit(f"{len(failures)} slides failed: {', '.join(failures)}. Fix them, then run again with --resume.")

    missing = [str(clip) for clip in clips.values() if not clip.exists()]
    if missing:
        raise SystemExit("Missing clips:\n  " + "\n  ".join(missing))

    print("Joining ...", flush=True)
    folder = PROJECT_ROOT / args.root / "joined"
    folder.mkdir(parents=True, exist_ok=True)
    pieces = [normalized(clips[slide], folder) for slide in order]
    output = PROJECT_ROOT / args.root / OUTPUT_NAME
    join(pieces, output)

    chapters, elapsed, lengths = [], 0.0, {}
    for index, (slide, piece) in enumerate(zip(order, pieces)):
        title = chapter_title(order, index)
        if title is not None:
            chapters.append((elapsed, title))
        lengths[slide] = seconds_of(piece)
        elapsed += lengths[slide]
    print(f"Slides' places in the video: {write_timeline(lengths)}")
    for (start, title), (end, _) in zip(chapters, chapters[1:] + [(elapsed, "")]):
        if end - start < MIN_CHAPTER_SECONDS:
            print(f"Warning: the chapter {title!r} lasts {end - start:.1f} s, shorter than YouTube's {MIN_CHAPTER_SECONDS:g} s.")
    text = "\n".join(f"{timestamp(start)} {title}" for start, title in chapters) + "\n"
    (PROJECT_ROOT / args.root / CHAPTERS_NAME).write_text(text, encoding="utf-8")
    print(f"\nVideo: {output} ({seconds_of(output) / 60:.1f} min, {output.stat().st_size / 1e6:.0f} MB)")
    print(f"YouTube chapters ({PROJECT_ROOT / args.root / CHAPTERS_NAME}):\n\n{text}")


if __name__ == "__main__":
    main()
