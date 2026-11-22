"""Publish the narration's timings: each slide's beats and words, from its final take, into narration/.

    python scripts/export_narration.py            # every narrated slide
    python scripts/export_narration.py --check    # only report, write nothing

The recordings stay private in ``audio/``; what the video's timing needs
from them is published (see ``discover_spacetime.narration``). For each
narrated slide, its final take, ``take_<n>`` with the highest ``n``, as
``scripts/assemble.py`` picks it, gives:

- ``narration/<slide>.beats.json``: the take's beats and length, as
  ``scripts/narrate.py`` timed them, without the recording's private path;
- ``narration/<slide>.words.json``: the take's words, each with its start
  and end, in seconds. Whisper's times are kept, but its words are replaced
  by the script's, which match the recording: Whisper hears "cheer" for
  "shear", "world line" for "worldline" or "1 km" for "one kilometer". The
  transcript is aligned with the script word by word (difflib, on lower
  case letters and digits). Where they differ, words that look alike at
  either end of the difference, such as "Center" and "Centered", keep
  their own times; the script's words in between share the time of the
  words Whisper heard there, in proportion to their length.

Last, every beat must start with a published word, as it started with
the word Whisper heard: a beat that falls elsewhere, such as inside a word
Whisper heard as two ("We call" for "Recall"), is reported. Run it again
after recording a new take.
"""

from __future__ import annotations

import argparse
import difflib
import json
import re

from discover_spacetime.narration import (
    EXAMPLES_DIR,
    NARRATION_DIR,
    narrated_slides,
    script_lines,
    timing_file,
    transcript_file,
)
from spacetime_lab.narration import Word

AUDIO_DIR = EXAMPLES_DIR.parent / "audio"
# How alike two words must be (0..1) to share their times one to one,
# where the transcript and the script differ.
WORD_SIMILARITY = 0.75
# How far a beat may fall from the start of a published word, in seconds,
# before it is reported.
BEAT_TOLERANCE = 0.05


def final_take(slide: str) -> str | None:
    """Return the slide's final take, ``take_<n>`` with the highest ``n`` among its timed takes, or None."""
    numbers = [
        int(match.group(1))
        for path in (AUDIO_DIR / slide).glob(f"{slide}_take_*.beats.json")
        if (match := re.fullmatch(rf"{slide}_take_(\d+)\.beats\.json", path.name))
    ]
    return f"take_{max(numbers)}" if numbers else None


def normalized(word: str) -> str:
    """Return ``word`` in lower case letters and digits only, to compare: "Time-space," gives "timespace"."""
    return re.sub(r"[^a-z0-9]", "", word.lower())


def share(words: list[str], start: float, end: float) -> list[Word]:
    """Return ``words`` spread over ``start`` to ``end``, each its share by length."""
    weights = [max(len(normalized(word)), 1) for word in words]
    total = sum(weights)
    result, time = [], start
    for word, weight in zip(words, weights):
        following = time + (end - start) * weight / total
        result.append(Word(word, round(time, 3), round(following, 3)))
        time = following
    return result


def alike(spoken: Word, word: str) -> bool:
    """Return whether the heard word ``spoken`` looks like the script's ``word``, as "Center" and "Centered"."""
    return difflib.SequenceMatcher(None, normalized(spoken.text), normalized(word)).ratio() >= WORD_SIMILARITY


def replaced(heard: list[Word], script: list[str]) -> list[Word]:
    """Return the script's words for a stretch Whisper heard differently: look-alike words at either end keep their times, the rest share theirs."""
    head: list[Word] = []
    tail: list[Word] = []
    while heard and script and alike(heard[0], script[0]):
        head.append(Word(script[0], heard[0].start, heard[0].end))
        heard, script = heard[1:], script[1:]
    while heard and script and alike(heard[-1], script[-1]):
        tail.insert(0, Word(script[-1], heard[-1].start, heard[-1].end))
        heard, script = heard[:-1], script[:-1]
    if script and heard:
        middle = share(script, heard[0].start, heard[-1].end)
    elif script:
        # No heard word left for them: they share the time between their neighbours.
        start = head[-1].end if head else tail[0].start
        end = tail[0].start if tail else head[-1].end
        middle = share(script, start, max(start, end))
    else:
        middle = []
    return head + middle + tail


def corrected(heard: list[Word], script: list[str]) -> list[Word]:
    """Return the script's words with the times of the words Whisper heard, aligned with them."""
    matcher = difflib.SequenceMatcher(None, [normalized(word.text) for word in heard], [normalized(word) for word in script], autojunk=False)
    words: list[Word] = []
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            words += [Word(word, spoken.start, spoken.end) for word, spoken in zip(script[j1:j2], heard[i1:i2])]
        elif tag == "replace":
            words += replaced(heard[i1:i2], script[j1:j2])
        elif tag == "insert":
            # Words Whisper missed: they share the time of the word before
            # them, or, at the very start, of the word after.
            if words:
                before = words.pop()
                words += share([before.text, *script[j1:j2]], before.start, before.end)
            else:
                after = heard[i1]
                words += share(script[j1:j2], after.start, after.start)
        # "delete": words Whisper heard that the script does not have are left out.
    return words


def check_beats(words: list[Word], beats: dict[str, float]) -> list[str]:
    """Return the beats that do not start with one of ``words``, each with the word nearest to it."""
    issues = []
    for name, time in beats.items():
        nearest = min(words, key=lambda word: abs(word.start - time))
        if abs(nearest.start - time) > BEAT_TOLERANCE:
            issues.append(f"{name} at {time:.2f} s: the nearest word, {nearest.text!r}, starts at {nearest.start:.2f} s")
    return issues


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="only report, write nothing")
    arguments = parser.parse_args()
    NARRATION_DIR.mkdir(exist_ok=True)
    problems = 0
    for slide in narrated_slides():
        take = final_take(slide)
        if take is None:
            print(f"{slide}: no timed take, skipped")
            continue
        recording = AUDIO_DIR / slide / f"{slide}_{take}"
        timing = json.loads(recording.with_suffix(".beats.json").read_text(encoding="utf-8"))
        transcript = json.loads(recording.with_suffix(".words.json").read_text(encoding="utf-8"))
        heard = [Word(**word) for word in transcript["words"]]
        script = " ".join(script_lines(slide)).split()
        words = corrected(heard, script)
        changed = sum(tag != "equal" for tag, *_ in difflib.SequenceMatcher(None, [normalized(w.text) for w in heard], [normalized(w) for w in script], autojunk=False).get_opcodes())
        issues = check_beats(words, timing["beats"])
        problems += len(issues)
        print(f"{slide}: {take}, {len(words)} words, {changed} corrections" + ("" if not issues else ", beats off a word:"))
        for issue in issues:
            print(f"    {issue}")
        if arguments.check:
            continue
        beats = {"take": take, "audio_seconds": timing["audio_seconds"], "beats": timing["beats"]}
        timing_file(slide).write_text(json.dumps(beats, indent=1) + "\n", encoding="utf-8")
        published = {"take": take, "model": transcript["model"], "language": transcript["language"], "source": "Whisper's times, the script's words", "words": [vars(word) for word in words]}
        transcript_file(slide).write_text(json.dumps(published, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{problems} beat(s) to look at" if problems else "Every beat starts with a published word.")


if __name__ == "__main__":
    main()
