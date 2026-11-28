# Discover Spacetime in 1+1 Dimensions

*From Galileo to Einstein's gravity*, by Nicolas A. Blanc.

This folder holds the course, an 84-minute narrated video built with
[Spacetime Lab](../README.md). Watch it [on YouTube](https://www.youtube.com/watch?v=_al6HVy9toc). It explains relativity with geometry first,
in one dimension of space and one of time. Velocity becomes a direction in
spacetime, a change of observer becomes a shear or a boost, and the metric's
hyperbolas measure time and distance alike for every observer. Gravity, in
the last chapter, is what free fall looks like in a curved metric.

## Chapters and slides

Each slide is one script in [`examples/`](examples/), named
`slide_<chapter>_<number>_<name>.py`. Many slides show one or two of the
animations beside them, such as `minkowski_twin_paradox.py`. Interludes
(`…b_interlude.py`) are short title cards between parts.

| Slide | Title |
| --- | --- |
| 0.00 | Cover |
| 0.01 | Outline |
| **1** | **Introduction** |
| 1.01 | Timespace: a gentle start |
| 1.02 | Velocity as a slope |
| 1.03 | Velocity in Euclidean space |
| 1.04 | Velocity in timespace |
| **2** | **Galilean spacetime** |
| 2.01 | The spacetime diagram |
| 2.02 | The Galilean transformation |
| 2.03 | The Galilean shear |
| 2.04 | Spacetime velocity |
| 2.05 | The Galilean metric |
| 2.06 | The Galilean transformation |
| **3** | **Minkowski spacetime** |
| 3.01 | The speed of light |
| 3.02 | The double shear |
| 3.03 | The double shear's metric |
| 3.04 | The Lorentz factor |
| 3.05 | The double shear, rescaled |
| 3.06 | The Minkowski metric |
| 3.07 | The metric at work |
| 3.08 | Galilean and Lorentz |
| 3.09 | Time dilation, both ways |
| 3.10 | Simultaneity at work (the muon) |
| 3.11 | The twin paradox |
| 3.12 | An accelerated trip |
| 3.13 | Rapidity |
| 3.14 | Uniform acceleration |
| 3.15 | The accelerated worldline |
| **4** | **Schwarzschild spacetime** |
| 4.01 | Einstein's gravity |
| 4.02 | The Schwarzschild metric |
| 4.03 | The reverse metric |
| 4.04 | Parallel transport |
| 4.05 | Geodesics in spacetime |
| 4.06 | Newton's apple |
| 5.00 | Back cover |

## Reading a slide

Each slide script is self-contained:

- **The docstring** describes what the slide shows and why.
- **A comment block** headed "The narration's script" holds the words as
  recorded, with each cue in `[brackets]`.
- **`CUES`** maps each beat of the animation to the phrase of the narration
  it starts on (see `spacetime_lab.narration`).
- **[`narration/`](narration/)** holds, for each narrated slide, when each
  beat starts in the recording (`<slide>.beats.json`) and every spoken word
  with its start and end in seconds (`<slide>.words.json`).
- **`REFERENCES`** lists the works the slide cites in its footer.

[`slides/`](slides/README.md) gathers all of this into one page per slide,
for teaching from the course and citing it: what the slide teaches, its key
points, its references, and its narration beat by beat, each beat with a
link to its moment in the video and a picture of the slide at its end.
`scripts/export_slide_pictures.py` and `scripts/export_slide_index.py`
generate it.

The package [`discover_spacetime`](src/discover_spacetime/) holds what the
slides share: the slide layout with its chapter band and panels
(`slides.py`), the citations (`references.py`), the interlude cards
(`interlude.py`) and the narration's scripts and published timings
(`narration.py`).

## Making the video

Run everything from this folder. The scripts are described in the
[main README](../README.md#the-course); the usual order is:

```bash
python scripts/generate_formulas.py           # formula pictures, needs latex and dvipng
python scripts/generate_cover.py              # the cover picture
python examples/slide_3_11_twin_paradox.py    # a silent draft of one slide
python scripts/generate_all_examples.py --narrated slide_3_11_twin_paradox   # silent, on the video's timing
python scripts/narrate.py slide_3_11_twin_paradox take_1   # with audio/slide_3_11_twin_paradox/slide_3_11_twin_paradox_take_1.m4a
python scripts/assemble.py --fps 30           # the whole video, overnight
```

The recordings themselves are not published; their timings and
transcripts are, in `narration/`. To narrate the course in your own voice,
record each slide's script into `audio/<slide>/<slide>_<take>.<ext>`, in any
format ffmpeg reads, and run `narrate.py` on it.

## Licence

The code here is MIT licensed, like the library. The course content (the
slides' texts, narration scripts, formulas and pictures) is licensed
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): you may share and
adapt it, with credit to "Discover Spacetime in 1+1 Dimensions, by
Nicolas A. Blanc". See [LICENSE](LICENSE).
