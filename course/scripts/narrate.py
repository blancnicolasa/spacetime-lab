"""Narrate a slide: time its beats from a recorded take, render it, and add the voice to its video.

    python scripts/narrate.py slide_1_01_timespace_intro test [--fps 30]

The take is the recording ``audio/<slide>/<slide>_<take>.<ext>``, in any
format ffmpeg reads. The script transcribes it (see
``spacetime_lab.narration``), finds the slide's CUES in it, and writes the
beats' times beside the recording; prints each beat's cue and time, with
the transcript, so a missed or misplaced cue is easy to spot; renders the
slide with those times (a 10 fps draft unless ``--fps`` says otherwise);
and writes the narrated video, ``<slide>_<take>.mp4``, beside the slide's
silent one, in its artifacts folder, its voice cleaned up: rumble cut,
lightly denoised, its level evened out and normalized (see
``spacetime_lab.narration.VOICE_CLEANUP``). ``--raw`` also writes
``<slide>_<take>_raw.mp4``, with the recording as it is, to compare.
"""

from __future__ import annotations

import argparse
import importlib
import os
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
EXAMPLES_DIR = PROJECT_ROOT / "examples"
AUDIO_DIR = PROJECT_ROOT / "audio"

sys.path.insert(0, str(PROJECT_ROOT / "src"))
sys.path.insert(0, str(EXAMPLES_DIR))

from spacetime_lab import narration  # noqa: E402
from spacetime_lab.animation import ARTIFACTS_ROOT_ENV  # noqa: E402
from spacetime_lab.artifacts import resolve_artifact_dir  # noqa: E402


def find_take(slide: str, take: str) -> Path:
    """Return the recording of ``take`` for ``slide``, whatever its format."""
    candidates = [path for path in (AUDIO_DIR / slide).glob(f"{slide}_{take}.*") if path.suffix != ".json"]
    if not candidates:
        raise SystemExit(f"No recording {slide}_{take}.* in {AUDIO_DIR / slide}.")
    return candidates[0]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("slide", help="the slide's example name, e.g. slide_1_01_timespace_intro")
    parser.add_argument("take", help="the take's name, the end of its file name, e.g. test")
    parser.add_argument("--fps", type=int, default=10, help="the video's frame rate: 10 for a draft, 30 for the final video")
    parser.add_argument("--raw", action="store_true", help="also write the video with the recording as it is, not cleaned up, to compare")
    args = parser.parse_args()

    audio = find_take(args.slide, args.take)
    slide = importlib.import_module(args.slide)
    if not hasattr(slide, "CUES"):
        raise SystemExit(
            f"{args.slide} has no CUES: it is not set up for narration yet. Give it a CUES dict, one cue phrase per beat,"
            " and have its animation's timeline read its beats with spacetime_lab.narration.beat and ending."
        )
    cues = slide.CUES
    print(f"Transcribing {audio.name} ...")
    words = narration.transcribe(audio)
    print(" ".join(f"{word.text}@{word.start:.1f}" for word in words))
    timing = narration.write_timing(audio, cues)
    times = narration.cue_times(words, cues)
    print("\nBeats:")
    for name, cue in cues.items():
        print(f"  {name:<14} {times[name]:6.1f} s   {cue!r}")

    print(f"\nRendering {args.slide} at {args.fps} fps ...")
    env = dict(os.environ, **{narration.NARRATION_ENV: str(timing)})
    # From the project's root, where the slide writes its artifacts.
    subprocess.run([sys.executable, str(EXAMPLES_DIR / f"{args.slide}.py"), "--fps", str(args.fps)], env=env, check=True, cwd=PROJECT_ROOT)

    video_dir = PROJECT_ROOT / resolve_artifact_dir(args.slide, "video", os.environ.get(ARTIFACTS_ROOT_ENV, "artifacts"))
    output = narration.add_voice(video_dir / f"{args.slide}.mp4", audio, video_dir / f"{args.slide}_{args.take}.mp4")
    print(f"Narrated video saved to: {output}")
    if args.raw:
        raw = narration.add_voice(video_dir / f"{args.slide}.mp4", audio, video_dir / f"{args.slide}_{args.take}_raw.mp4", clean=False)
        print(f"Raw narrated video saved to: {raw}")


if __name__ == "__main__":
    main()
