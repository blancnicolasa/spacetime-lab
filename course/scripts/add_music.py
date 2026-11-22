"""Set music to a slide: render it, and add the music to its video.

    python scripts/add_music.py slide_0_00_cover music [--fps 30]
    python scripts/add_music.py slide_3_05b_interlude music --music audio/slide_0_00_cover/slide_0_00_cover_music.m4a --start 0.5

The music is the file ``audio/<slide>/<slide>_<take>.<ext>``, in any
format ffmpeg reads, as for a narrated take (see ``scripts/narrate.py``),
or the file ``--music`` names, e.g. the cover's, which the interludes
repeat; ``--start`` skips its first seconds, e.g. its silence.
The script renders the slide (a 10 fps draft unless ``--fps`` says
otherwise) and writes ``<slide>_<take>.mp4`` beside the slide's silent
video, in its artifacts folder: the music normalized a little below the
voice, cut to the video's length and faded out at its end (see
``spacetime_lab.narration.add_music``). Unlike a narration, the music sets
no beats: the slide keeps its own timing.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
EXAMPLES_DIR = PROJECT_ROOT / "examples"

sys.path.insert(0, str(PROJECT_ROOT / "src"))
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))

from narrate import find_take  # noqa: E402

from spacetime_lab import narration  # noqa: E402
from spacetime_lab.animation import ARTIFACTS_ROOT_ENV  # noqa: E402
from spacetime_lab.artifacts import resolve_artifact_dir  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("slide", help="the slide's example name, e.g. slide_0_00_cover")
    parser.add_argument("take", help="the music's name, the end of its file name, e.g. music")
    parser.add_argument("--fps", type=int, default=10, help="the video's frame rate: 10 for a draft, 30 for the final video")
    parser.add_argument("--music", type=Path, help="another slide's music to use, e.g. the cover's")
    parser.add_argument("--start", type=float, default=0.0, help="how far into the music to start, in seconds")
    args = parser.parse_args()

    music = PROJECT_ROOT / args.music if args.music else find_take(args.slide, args.take)
    print(f"Rendering {args.slide} at {args.fps} fps ...")
    subprocess.run([sys.executable, str(EXAMPLES_DIR / f"{args.slide}.py"), "--fps", str(args.fps)], check=True, cwd=PROJECT_ROOT)

    video_dir = PROJECT_ROOT / resolve_artifact_dir(args.slide, "video", os.environ.get(ARTIFACTS_ROOT_ENV, "artifacts"))
    output = narration.add_music(video_dir / f"{args.slide}.mp4", music, video_dir / f"{args.slide}_{args.take}.mp4", start=args.start)
    print(f"Video with music saved to: {output}")


if __name__ == "__main__":
    main()
