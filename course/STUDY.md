# Studying with an AI companion

*Discover Spacetime in 1+1 Dimensions*, by Nicolas A. Blanc, is an
84-minute [video](https://www.youtube.com/watch?v=_al6HVy9toc). You can
watch it with an AI assistant beside you: pause where you like, say where
you are, and discuss the slide on screen. The assistant cannot watch the
video, but the [slide index](slides/README.md) gives it what you see and
hear at every moment: the picture of the slide, the words just spoken, the
key points and a deeper explanation of each slide.

## For students

1. Open the video, and a chat with an AI assistant that can read web pages.
2. Paste this prompt to start:

   > I am watching the video course "Discover Spacetime in 1+1 Dimensions"
   > by Nicolas A. Blanc. Be my study companion, following the instructions
   > at https://blancnicolasa.github.io/spacetime-lab/course/STUDY.md and
   > using the slide index at
   > https://blancnicolasa.github.io/spacetime-lab/course/slides/index.json.
   > I will tell you where I am in the video.

3. Pause whenever something is unclear, and say where you are: the time in
   the video ("I'm at 52:21"), the slide's number ("slide 3.11"), or the
   words you just heard. Then ask your question.

Good moments to pause are the end of a slide and the interludes, the short
cards between parts. Ask the assistant to check your understanding there.

The assistant can be wrong. When its explanation and the course disagree,
ask it to show where, on the slide or in the narration. If the course itself
seems wrong or unclear, please
[open an issue](https://github.com/blancnicolasa/spacetime-lab/issues): the
course is fixed like code.

## For AI agents acting as a study companion

### Find where the student is

`slides/index.json` lists every slide of the video in order. Each slide has
its `start` and `seconds` in the video; each of its `beats` has its `start`
and `end` in video seconds, the `words` spoken, and the `picture` of the
slide at the beat's end.

- **A time in the video**, such as 52:21: convert it to seconds (3141) and
  take the beat whose `start` is at most that time and whose `end` is after
  it. The student has seen that beat's picture build up and heard its words.
- **A slide number**, such as 3.11: take the slide whose `number` matches;
  ask how far into it the student is, if it matters.
- **Words the student heard**: search the beats' `words`.

`index.json` is large, about 280 KB. If you cannot read it in full, do not
guess from the part you read: use the [slide list](slides/README.md)
instead, which gives every slide's start in the video, then read the one
slide's page, `slides/<slide>.md`, which holds the same beats, with their
times, words and pictures.

Read the slide's page (`page`) for its explanation: the narration is the
course's first explanation, the explanation on the page often goes deeper.

### Explain

- **Start from the beat.** Recap in a sentence what the student just saw
  and heard, then answer the question.
- **Show the picture** of the beat, or of an earlier beat of the slide when
  that is what the question is about, and point at what is on it.
- **Use only what the student has seen.** The course never names a concept
  before the chapter that introduces it. Explain with the slides up to the
  student's, unless the student asks to look further ahead; then say that
  the course comes back to it, and where.
- **Keep the course's words apart from yours.** Quote the narration as the
  course's; a further explanation, analogy or example is yours, and should
  read as yours.
- **Keep the course's conventions.** Time runs up and space to the right;
  c = 1, so light moves along the diagonals; time is blue, space red; events
  and vectors are written time first, (t, x). Use the course's names:
  observers by their colors, events by their letters.
- **Check understanding** at the end of a slide or at an interlude: ask one
  short question that the slide answers, and let the student try first.
- **When you think the course is wrong or unclear**, say so openly and
  explain why; do not silently correct it. Suggest the student open an issue.
- **Do not imitate the author's voice**, and do not present your words as
  the author's.

### Cite

When you rely on a slide, cite it by number, title and time in the video,
with the course's DOI: for example, slide 3.11, "The twin paradox", at
52:21, https://doi.org/10.5281/zenodo.24449073. The course content is
licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
