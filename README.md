# Spacetime Lab

[![DOI](https://zenodo.org/badge/1467948368.svg)](https://doi.org/10.5281/zenodo.24449073)

![Discover Spacetime in 1+1 Dimensions](docs/cover.png)

> *Ce que l'on conçoit bien s'énonce clairement,*<br>
> *Et les mots pour le dire arrivent aisément.*
>
> What is well understood is clearly said, and the words to say it come with ease.<br>
> — Nicolas Boileau, *L'Art poétique* (1674)

**Spacetime Lab** is a Python library for drawing spacetime diagrams and
turning them into narrated teaching videos. It draws observers, their axes,
light cones, worldlines and the metric's hyperbolas, and moves them with
Galilean shears, Lorentz boosts and a 1+1D Schwarzschild metric. Each frame
is drawn with [Dear PyGui](https://github.com/hoffstadt/DearPyGui) and
streamed into ffmpeg.

This repository also holds a complete course built with the library:
**Discover Spacetime in 1+1 Dimensions — From Galileo to Einstein's gravity**.
It is an 84-minute narrated video, [on YouTube](https://www.youtube.com/watch?v=_al6HVy9toc), in four chapters: an introduction on
timespace diagrams, Galilean spacetime, Minkowski spacetime and
Schwarzschild spacetime. All its
slides, animations and scripts are in [`course/`](course/), and
[`course/slides/`](course/slides/README.md) opens the video up slide by
slide, beat by beat: the words spoken, a link to that moment of the video
and a picture of the slide, ready to teach from and cite. To watch it with
an AI assistant as a study companion, see
[`course/STUDY.md`](course/STUDY.md).

<p align="center"><img src="docs/boosted_observer.gif" alt="An observer boosted back and forth inside the Minkowski metric" width="400"></p>

## Contents

- [What is in the repository](#what-is-in-the-repository)
- [Installation](#installation)
- [External tools](#external-tools)
- [A first animation](#a-first-animation)
- [The library](#the-library)
- [The course](#the-course)
- [Tests](#tests)
- [Limitations](#limitations)
- [Licence and citation](#licence-and-citation)

## What is in the repository

```text
spacetime-lab/
├── src/spacetime_lab/      the library (MIT)
│   └── fonts/              Inter, the labels' font (SIL Open Font License)
├── examples/               a minimal animation to start from
├── tests/                  the library's unit tests
├── docs/                   the pictures in this README
└── course/                 "Discover Spacetime in 1+1 Dimensions"
    ├── src/discover_spacetime/   the course's slide layout, citations, interlude cards and narration helpers
    ├── examples/           every slide and animation of the video
    ├── scripts/            narration, music, formulas, cover, assembly
    ├── narration/          each slide's cue times and word-by-word transcript, from the recordings, and its place in the video
    ├── slides/             a page per slide, beat by beat: words, video time and picture, for teaching and citing
    ├── tests/              frame tests, with their reference images
    └── formulas.txt        the slides' formulas, in LaTeX
```

## Installation

Spacetime Lab needs Python 3.10 or later. Install it from a clone of the
repository:

```bash
git clone https://github.com/blancnicolasa/spacetime-lab.git
cd spacetime-lab
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e .
```

The optional extras add the following:

| Extra | Adds | Needed for |
| --- | --- | --- |
| `narration` | `faster-whisper` | timing an animation from a recorded voice |
| `dev` | `pytest`, `ruff`, `mypy`, `cmudict` | the tests and the course's reading copies |

To work on the course too, install both packages:

```bash
pip install -e ".[dev,narration]" -e "./course[dev]"
```

## External tools

The Python packages are not enough on their own. Some features call
programs that must be on your `PATH`:

| Tool | Used by | Needed for |
| --- | --- | --- |
| [ffmpeg](https://ffmpeg.org/) | `AnimationRenderer`, `spacetime_lab.narration`, the course scripts | **every video**; also reading recordings and mixing voice and music. Without it, only `--frames` (PNG frames) works. |
| `xelatex` with the packages `fontspec`, `mathspec` and `standalone`, and `pdftocairo` | `spacetime_lab.latex_text` | labels containing `$...$` math. Plain labels need no LaTeX. |
| `latex` and `dvipng`, with the package `cmbright` | `course/scripts/generate_formulas.py` | the course's formula pictures (`picture-gen/`) |
| Whisper model `small` (about 500 MB) | `spacetime_lab.narration` (`narration` extra) | transcribing a recorded voice. It is downloaded on first use and runs on the CPU. |

[MiKTeX](https://miktex.org/) or [TeX Live](https://tug.org/texlive/)
provides all the LaTeX tools; `pdftocairo` comes with them or with
Poppler. MiKTeX installs missing packages on first use.

## A first animation

[`examples/boosted_observer.py`](examples/boosted_observer.py) is a complete
animation in about 40 lines. It shows a rest frame with the Minkowski metric
and an observer B whose rapidity swings from 0 to 0.8, over to −0.8 and back
(the GIF above):

```python
RAPIDITY = Keyframes(0.0).hold(1.0).to(0.8, 3.0, ease=smoothstep).to(-0.8, 6.0, ease=smoothstep).to(0.0, 3.0, ease=smoothstep).hold(1.0)

metric = minkowski_metric_observer("metric", distances=[1.0, 2.0, 3.0], view_extent=4.0)
observer_b = Observer(tag="observer_b", show_time_axis=True, show_time_axis_ticks=True, time_axis_color=GOLD,
                      show_spatial_axis=True, show_spatial_axis_ticks=True, spatial_axis_color=GOLD)
rest_frame = rest_frame_observer(sub_observers=[metric, observer_b])

with AnimationRenderer("boosted_observer", x_range=(-4, 4), t_range=(-4, 4), frame_rate=30) as animation:
    for frame in range(frame_count(RAPIDITY.duration, 30)):
        observer_b.set_hyperbolic_transform(RAPIDITY.at(frame / 30))
        animation.render(rest_frame)
```

Run it:

```bash
python examples/boosted_observer.py                     # a 10 fps draft
python examples/boosted_observer.py --fps 30            # the full-quality video
python examples/boosted_observer.py --frames 0,60,120   # three PNG frames, no video
```

Every animation accepts the same options:

- **Default:** a quick 10 fps draft. The animation is still timed at 30
  frames per second, but only every third frame is drawn, so the video keeps
  its length.
- **`--fps 30`:** the full-quality video.
- **`--frames`:** draws only the listed video frames, saved as PNG files, and
  encodes no video.

The output goes to `artifacts/<animation>/` in the folder you run from:

```text
artifacts/boosted_observer/
├── frames/    frame_0000.png, …   (only with --frames)
└── video/     boosted_observer.mp4
```

## The library

| Module | What it provides |
| --- | --- |
| `observer` | `Observer`: a frame with its grid, axes, ticks, light cone, basis vectors, curves, labels and sub-observers, moved by a boost (`set_hyperbolic_transform`, `set_shear_transform`, …) and a position (`set_pos`). Ready-made layers for the Galilean, Minkowski and Schwarzschild metrics. |
| `geometry` | Drawable shapes: `LineSegment`, `ParametricCurve`, `Polygon`, `Rectangle`, `Label`, `Picture`, the metric's hyperbolas, angle marks, and the series' colors and sizes. |
| `transforms` | The transformation matrices: shear, double shear, rotation, hyperbolic rotation, Schwarzschild. |
| `schwarzschild` | The 1+1D Schwarzschild helpers: `g00`, the local metric's scale, proper time and distance tips, hyperbola intersections. |
| `animation` | `AnimationRenderer`, and the timeline tools: `Keyframes`, easings, `fade_in`, `fade_out`, `pulse`, `dim`, `frame_count`. |
| `diagram` | `Diagram`: the drawing surface and its orientations (`DiagramOrientation`), spacetime with time up or timespace with time to the right. |
| `levels` | `Level`: the drawing order of grids, axes, vectors and labels. |
| `latex_text` | Labels with `$...$` math, typeset in Inter by XeLaTeX and cached in `text-gen/`. |
| `narration` | Times an animation from a recorded voice: Whisper finds each beat's cue in the recording, and `beat()` and `ending()` return those times. It also cleans the voice and mixes it, and music, into the video. |
| `artifacts` | The output folders, `artifacts/<animation>/frames` and `video`. |

### Narrated animations

An animation becomes narrated when its timeline uses `beat` and `ending`
instead of fixed numbers:

```python
from spacetime_lab.narration import beat, ending

BOOST_START = beat("boost", 5.0, earliest=2.0)   # starts when the voice says the cue
END = ending(BOOST_START + 8.0)                   # ends a moment after the voice
```

The slide's module names each beat's cue, a phrase of the narration, in
`CUES = {"boost": "now let B move"}`. Without a recording, `beat` returns its
default, so the animation renders on its own. With a recording,
`course/scripts/narrate.py` transcribes it, finds the cues and passes their
times through the `SPACETIME_LAB_NARRATION` environment variable. A beat
never starts before its `earliest`.

### Generated files

The library writes three folders in the folder an animation runs from. All
three are caches or output, and git ignores them:

- **`artifacts/`:** frames and videos.
- **`text-gen/`:** the typeset `$...$` labels. Each is made once and reused.
- **`picture-gen/`:** formula pictures, which `formula()` and `Picture`
  look up by name.

## The course

[`course/`](course/) is a complete worked example: the whole video
*Discover Spacetime in 1+1 Dimensions*, slide by slide. Run everything in it
from inside `course/`, so the generated folders land there:

```bash
cd course
python examples/minkowski_twin_paradox.py          # one animation, a 10 fps draft
python scripts/generate_formulas.py                # the formula pictures, first
python examples/slide_3_11_twin_paradox.py         # one slide
```

The scripts in [`course/scripts/`](course/scripts/) turn slides into the
finished video:

| Script | What it does |
| --- | --- |
| `generate_formulas.py` | Renders every formula in `formulas.txt` to `picture-gen/<name>.png` with `latex` and `dvipng`. Only changed formulas are rendered again. Run it first: the slides need these pictures. |
| `generate_cover.py` | Composes the cover, `picture-gen/cover.png`, from three animation frames. |
| `generate_all_examples.py [names] [--narrated] [--fps 30]` | Renders every animation and slide, or the ones named, and prints a summary. With `--narrated`, each slide is timed exactly as in the video, from `narration/<slide>.beats.json`. |
| `narrate.py <slide> <take> [--fps 30]` | Narrates a slide from the recording `audio/<slide>/<slide>_<take>.<ext>`. It transcribes the recording with Whisper, times the beats from the cues, renders the slide and adds the cleaned-up voice. |
| `add_music.py <slide> <take> [--music FILE --start S]` | Renders a slide and adds music instead of a voice, as on the cover and the interludes. |
| `reading_copy.py <slide> \| --all [--check]` | Writes a reading copy of a slide's narration, with each word's stressed syllable marked, to `reading/<slide>.md`. It uses the CMU pronouncing dictionary (`cmudict`). |
| `generate_references.py` | Collects the slides' footer citations into the references section of the video description. |
| `export_narration.py [--check]` | Publishes each slide's final take into `narration/`: its cue times, and its Whisper transcript with the script's words in place of Whisper's mishearings. |
| `assemble.py --fps 30 [--resume]` | Renders every slide with its latest take or music, joins them into `artifacts/final/discover_spacetime.mp4`, and writes the YouTube chapters and each slide's place in the video, `narration/video.json`. |
| `export_slide_pictures.py [slides]` | Renders, for each beat of each slide, the slide as it stands at the beat's end, timed as in the video, into `slides/<slide>/`. |
| `export_slide_index.py` | Writes the slide index, `slides/`: a page per slide with its key points, references and narration beat by beat, each beat with its video link and picture, the list of slides, and `index.json`. |

The voice recordings are not in the repository, so `narrate.py`,
`add_music.py` and `assemble.py` need your own recordings in `course/audio/`.
Every slide still renders without them: on its default timing, or with
`generate_all_examples.py --narrated` on the video's timing, from the
published files in `course/narration/`.

See [`course/README.md`](course/README.md) for the course's slide list and
conventions.

## Tests

Library unit tests (keyframes, geometry, Schwarzschild physics), from the
repository root:

```bash
pytest
```

The course's frame tests, from `course/`:

```bash
cd course
pytest                                   # all examples, about 3 minutes (longer the first time)
pytest -k twin_paradox                   # one example
pytest --update-references               # after an intended visual change
```

The frame tests render four frames of every example and compare them with
the images in `course/tests/references/`. A frame passes when at most 20
pixels differ by more than one intensity level. On a failure, the new frame
and a diff image (changed pixels in magenta) go to `course/tests/output/`.
When you add an example, add its frame count to `FRAME_COUNTS` in
`course/tests/test_example_frames.py`.

The first run after a fresh clone is slower: it renders every formula
picture (`generate_formulas.py`) and typesets every math label with
XeLaTeX. Both are cached in `picture-gen/` and `text-gen/` for later runs.

## Limitations

- **A desktop is required.** Dear PyGui opens a real window for every
  animation, so rendering and the frame tests do not run headless, for
  example on a CI server without a display.
- **Frame tests are tied to one machine.** The reference images were made
  on Windows. Font rendering and antialiasing differ between systems, so on
  another machine, regenerate the references first.
- **Full renders are slow.** At 30 fps, a long slide with many layers can
  take over an hour; drafts take a few minutes.
- **The API may still change.** The library grew with the course, and its
  version is 0.1.

## Licence and citation

- **The library and all code** are MIT licensed: see [LICENSE](LICENSE).
- **The bundled Inter fonts** are under the SIL Open Font License: see
  [OFL.txt](src/spacetime_lab/fonts/OFL.txt).
- **The course content** (its slides, texts, narration scripts and
  pictures) is licensed CC BY 4.0: see [course/LICENSE](course/LICENSE).

To cite the library or the course, use its DOI,
[10.5281/zenodo.24449073](https://doi.org/10.5281/zenodo.24449073), which always points to the latest
version, or [CITATION.cff](CITATION.cff). Each release has its own DOI on
[Zenodo](https://doi.org/10.5281/zenodo.24449073) too.

---

Great math deserves great animations. Nothing would make me happier than to
see beautiful lectures of your own made with this library.

— Nicolas A. Blanc
