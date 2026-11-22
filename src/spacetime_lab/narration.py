"""Narration: time an animation's beats from a recorded voice, and add the voice to its video.

A slide's narration is recorded as one audio file per take, in
``audio/<slide>/``. Whisper (``faster-whisper``) transcribes it, word by
word, each word with its start time; the transcript is kept beside the
recording, ``<take>.words.json``, so later renders need not transcribe it
again (see ``transcribe``).

A slide names, for each beat of its animation, a cue: a short phrase of the
narration, at whose first word the beat starts (see ``cue_times``). The
cues are found in order, each after the one before, tolerating the small
slips of a transcription. The beats' times are written to a timing file,
``<take>.beats.json``, beside the recording.

An animation reads its beats through ``beat`` and its length through
``ending``: given a timing file, by the SPACETIME_LAB_NARRATION environment
variable, they take the narration's times; without one, their defaults, so
an animation without narration renders exactly as before. A beat never
starts before its ``earliest``, the end of the step before it: a narration
running ahead of the animation pushes the beat later, with a warning.

The course's ``scripts/narrate.py`` runs the whole pipeline for a take: it transcribes,
times the beats, renders the slide with them, and adds the voice to the
video.
"""

from __future__ import annotations

import difflib
import json
import os
import re
import subprocess
import warnings
from dataclasses import asdict, dataclass
from functools import lru_cache
from pathlib import Path

import numpy as np

# The environment variable naming the timing file an animation reads its
# beats from.
NARRATION_ENV = "SPACETIME_LAB_NARRATION"
# The Whisper model: "small" transcribes a minute of speech in about half a
# minute on a CPU, accurately enough for its words' times.
WHISPER_MODEL = "small"
# The narration's language. Left to guess it from the first 30 seconds,
# mostly the opening pauses, Whisper may hear an accent as French and
# transcribe the English in French.
WHISPER_LANGUAGE = "en"
# The sample rate Whisper listens at.
SAMPLE_RATE = 16000
# How alike a transcribed word and a cue's word must be to match (0..1),
# so a slip such as "meter" for "meters" still matches.
WORD_SIMILARITY = 0.75
# How long an animation holds after the voice ends, in seconds.
END_HOLD_SECONDS = 2.0


@dataclass
class Word:
    """One transcribed word, and when it is spoken, in seconds from the recording's start."""

    text: str
    start: float
    end: float


def decode_audio(path: Path) -> np.ndarray:
    """Return the recording at ``path`` as mono samples at SAMPLE_RATE, decoded by ffmpeg."""
    command = ["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "1", "-ar", str(SAMPLE_RATE), "-"]
    raw = subprocess.run(command, capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32)


def audio_seconds(path: Path) -> float:
    """Return the length of the recording at ``path``, in seconds."""
    return len(decode_audio(path)) / SAMPLE_RATE


def transcript_path(audio: Path) -> Path:
    """Return where the transcript of the recording ``audio`` is kept."""
    return audio.with_suffix(".words.json")


def timing_path(audio: Path) -> Path:
    """Return where the beats timed from the recording ``audio`` are written."""
    return audio.with_suffix(".beats.json")


def transcribe(audio: Path) -> list[Word]:
    """Return the words spoken in the recording ``audio``, each with its times, transcribing it only if its transcript is missing, older, or in another language."""
    cache = transcript_path(audio)
    if cache.exists() and cache.stat().st_mtime >= audio.stat().st_mtime:
        transcript = json.loads(cache.read_text(encoding="utf-8"))
        if transcript.get("language") == WHISPER_LANGUAGE:
            return [Word(**word) for word in transcript["words"]]
    from faster_whisper import WhisperModel

    model = WhisperModel(WHISPER_MODEL, device="cpu", compute_type="int8")
    segments, _ = model.transcribe(decode_audio(audio), language=WHISPER_LANGUAGE, word_timestamps=True)
    words = [Word(word.word.strip(), round(word.start, 3), round(word.end, 3)) for segment in segments for word in segment.words]
    transcript = {"model": WHISPER_MODEL, "language": WHISPER_LANGUAGE, "words": [asdict(word) for word in words]}
    cache.write_text(json.dumps(transcript, indent=1), encoding="utf-8")
    return words


def tokens(text: str) -> list[str]:
    """Return ``text``'s words, lower case, without punctuation: "time-space diagram." gives ["time", "space", "diagram"]."""
    return re.findall(r"[a-z0-9']+", text.lower())


def find_cue(words: list[Word], cue: str, after: float = 0.0, strictly: bool = False) -> float | None:
    """Return when the phrase ``cue`` starts being spoken, at or after ``after``, or strictly after it if ``strictly``, or None if it is not found.

    The transcript's words are split like the cue's (a hyphenated word
    counts as two); each of the cue's words must match its transcribed word
    closely, by WORD_SIMILARITY.
    """
    spoken = [(token, word.start) for word in words for token in tokens(word.text)]
    wanted = tokens(cue)
    for index in range(len(spoken) - len(wanted) + 1):
        if spoken[index][1] < after or (strictly and spoken[index][1] == after):
            continue
        candidates = spoken[index : index + len(wanted)]
        if all(difflib.SequenceMatcher(None, token, want).ratio() >= WORD_SIMILARITY for (token, _), want in zip(candidates, wanted)):
            return spoken[index][1]
    return None


def cue_times(words: list[Word], cues: dict[str, str]) -> dict[str, float]:
    """Return each beat's time, the start of its cue, the cues found in order, each strictly after the one before.

    So a phrase repeated in the narration can cue several beats in a row,
    each at its next occurrence.
    """
    times: dict[str, float] = {}
    after = 0.0
    for name, cue in cues.items():
        time = find_cue(words, cue, after, strictly=bool(times))
        if time is None:
            raise ValueError(f"The cue {cue!r}, for the beat {name!r}, is not in the narration after {after:.1f} s.")
        times[name] = after = time
    return times


def write_timing(audio: Path, cues: dict[str, str]) -> Path:
    """Transcribe the recording ``audio``, time ``cues`` in it, and write the timing file; return its path."""
    times = cue_times(transcribe(audio), cues)
    path = timing_path(audio)
    path.write_text(json.dumps({"audio": str(audio), "audio_seconds": audio_seconds(audio), "beats": times}, indent=1), encoding="utf-8")
    return path


@lru_cache(maxsize=None)
def _timing() -> dict | None:
    """Return the timing file named by NARRATION_ENV, or None when there is none."""
    path = os.environ.get(NARRATION_ENV)
    return None if not path else json.loads(Path(path).read_text(encoding="utf-8"))


def beat(name: str, default: float, earliest: float | None = None) -> float:
    """Return the start of the beat ``name``, in seconds: the narration's time for it, if a timing file has one, else ``default``.

    A narrated beat never starts before ``earliest``, the end of the step
    before it: it is pushed later, with a warning, if the narration runs
    ahead of the animation.
    """
    timing = _timing()
    if timing is None or name not in timing["beats"]:
        return default
    time = timing["beats"][name]
    if earliest is not None and time < earliest:
        warnings.warn(f"The beat {name!r} is narrated at {time:.1f} s, before the step before it ends, at {earliest:.1f} s: it starts then.")
        return earliest
    return time


def ending(default: float, earliest: float) -> float:
    """Return when the animation ends: END_HOLD_SECONDS after the narration's voice ends, if narrated, but not before ``earliest``; else ``default``."""
    timing = _timing()
    if timing is None:
        return default
    return max(earliest, timing["audio_seconds"] + END_HOLD_SECONDS)


# The voice's cleanup, as ffmpeg filters, in order: a high-pass at 80 Hz,
# cutting rumble and handling noise below the voice; a light denoise, so
# the silences of spliced takes sound alike; a dynamic normalizer, evening
# out the level over a window of about three seconds (200 ms frames, a
# window of 15 of them), so a take recorded louder or softer than its
# neighbours meets them, with at most 5 times the gain; and loudness
# normalization to -16 LUFS, peaks at -1.5 dB, the usual target for online
# video, resampled back to 48 kHz. None of them shifts the voice in time,
# so the beats timed from the raw recording still fall on their words.
VOICE_CLEANUP = "highpass=f=80,afftdn=nf=-25,dynaudnorm=f=200:g=15:m=5,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000"


# Music sits below the voice: normalized to MUSIC_LOUDNESS LUFS, a little
# quieter than the voice's -16, so a slide with music and the narrated one
# after it sound alike; and faded out over MUSIC_FADE_SECONDS at the
# video's end, so a longer piece never stops mid-note.
MUSIC_LOUDNESS = -20
MUSIC_FADE_SECONDS = 1.5


def video_seconds(video: Path) -> float:
    """Return the duration of ``video``, in seconds."""
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(video)],
        check=True, capture_output=True, text=True,
    )
    return float(result.stdout)


def add_music(video: Path, music: Path, output: Path, fade_seconds: float = MUSIC_FADE_SECONDS, start: float = 0.0) -> Path:
    """Write ``output``: the ``video``, untouched, with ``music`` as its sound, from ``start`` seconds in, normalized to MUSIC_LOUDNESS, cut to the video's length and faded out over its last ``fade_seconds``; return its path.

    ``start`` skips the music's beginning, e.g. its silence, so a short
    slide, an interlude, gets the music's motif at once.
    """
    seconds = video_seconds(video)
    fade_start = max(seconds - fade_seconds, 0.0)
    filters = f"loudnorm=I={MUSIC_LOUDNESS}:TP=-1.5:LRA=11,aresample=48000,afade=t=out:st={fade_start:.3f}:d={fade_seconds:.3f},apad"
    command = [
        "ffmpeg", "-y", "-v", "error",
        "-i", str(video), "-ss", f"{start:.3f}", "-i", str(music),
        "-map", "0:v", "-map", "1:a",
        "-c:v", "copy", "-af", filters, "-c:a", "aac", "-b:a", "192k",
        "-t", f"{seconds:.3f}",
        str(output),
    ]
    subprocess.run(command, check=True)
    return output


def add_voice(video: Path, audio: Path, output: Path, clean: bool = True) -> Path:
    """Write ``output``: the ``video``, untouched, with the recording ``audio`` as its sound, cleaned up by VOICE_CLEANUP unless ``clean`` is False, encoded as AAC; return its path.

    The recording itself is left as it is: only the video's sound is cleaned.
    """
    cleanup = ["-af", VOICE_CLEANUP] if clean else []
    command = [
        "ffmpeg", "-y", "-v", "error",
        "-i", str(video), "-i", str(audio),
        "-map", "0:v", "-map", "1:a",
        "-c:v", "copy", *cleanup, "-c:a", "aac", "-b:a", "192k",
        str(output),
    ]
    subprocess.run(command, check=True)
    return output
