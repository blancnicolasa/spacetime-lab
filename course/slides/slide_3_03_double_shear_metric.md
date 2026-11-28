# 3.03 The double shear's metric

*Discover Spacetime in 1+1 Dimensions*, by Nicolas A. Blanc. Chapter 3: Minkowski spacetime. [Watch it from 32:38](https://www.youtube.com/watch?v=_al6HVy9toc&t=1958s) (3:04). Its script: [`slide_3_03_double_shear_metric.py`](../examples/slide_3_03_double_shear_metric.py).

**The double shear's metric, read off its formula as slide 2.05 did, and its second problem: it is not reversible.**

Slide 3.02 found the double shear's first problem, scaling. This slide reads its metric off the formula, the way slide 2.05 read the Galilean one, time first: B's vector tau, [d_tau; 0], gives the events at time distance d_tau from O, t_A = d_tau / (1 - v_B^2) and x_A = v_B d_tau / (1 - v_B^2); squared and subtracted, the speed cancels only once, t_A^2 - x_A^2 = d_tau t_A, a blue curve t^2 - x^2 = d_tau t; and space alike, a red curve x^2 - t^2 = d_sigma x. Then B, at rest, its ticks on the curves; gradually sheared, as slide 3.02 draws it, the grey grid double-sheared, its ticks fall short of the curves. The shear that draws B and the formula that measures it disagree: the double shear is not reversible. By how much is left to slide 3.04, which derives the factor.

## On the slide

Headline, in turn:

- **Double shear** — $\begin{bmatrix} t_B \\ x_B \end{bmatrix} = \begin{bmatrix} 1 & -v_B \\ -v_B & 1 \end{bmatrix}\begin{bmatrix} t_A \\ x_A \end{bmatrix}$

Key points, in order:

- The double shear's metric: these curves
- At rest, B's ticks sit on the curves
- Sheared, they fall short of the curves
- The double shear is not reversible
- Double shear: almost correct
- Only one scaling factor off
- Known as the Lorentz factor

## Beat by beat

Each section starts at a beat of the animation: its time in the video, the words spoken until the next beat, and the slide as it stands at the section's end.

### [32:38](https://www.youtube.com/watch?v=_al6HVy9toc&t=1958s) `opening`

> On the last slide, the double shear failed to keep the scale. Let's read its metric off its formula, as we did for the Galilean transformation.

![Slide 3.03, The double shear's metric, at 32:48](slide_3_03_double_shear_metric/00_opening.png)

### [32:48](https://www.youtube.com/watch?v=_al6HVy9toc&t=1968s) `time_heading`, cue "first time distance"

> First, time distance.

![Slide 3.03, The double shear's metric, at 32:51](slide_3_03_double_shear_metric/01_time_heading.png)

### [32:51](https://www.youtube.com/watch?v=_al6HVy9toc&t=1971s) `time_equation`, cue "in its own grid"

> In its own grid, the vector tau of B is d tau, zero. Let's put it into the double shear.

![Slide 3.03, The double shear's metric, at 32:59](slide_3_03_double_shear_metric/02_time_equation.png)

### [32:59](https://www.youtube.com/watch?v=_al6HVy9toc&t=1979s) `time_solution`, cue "solve for"

> Solve for the coordinates of A: this is what we get.

![Slide 3.03, The double shear's metric, at 33:03](slide_3_03_double_shear_metric/03_time_solution.png)

### [33:03](https://www.youtube.com/watch?v=_al6HVy9toc&t=1983s) `time_square`, cue "now square them"

> Now square them, and subtract: one minus v B squared cancels only once. What is left is d tau times t A.

![Slide 3.03, The double shear's metric, at 33:16](slide_3_03_double_shear_metric/04_time_square.png)

### [33:16](https://www.youtube.com/watch?v=_al6HVy9toc&t=1996s) `time_curves`, cue "as the speed"

> As the speed of B changes, these events trace a curve, one curve for each time distance. The straight horizontal lines of Galilean spacetime are bent into these curves.

![Slide 3.03, The double shear's metric, at 33:30](slide_3_03_double_shear_metric/05_time_curves.png)

### [33:30](https://www.youtube.com/watch?v=_al6HVy9toc&t=2010s) `space_heading`, cue "now space distance"

> Now, space distance. As before,

![Slide 3.03, The double shear's metric, at 33:35](slide_3_03_double_shear_metric/06_space_heading.png)

### [33:35](https://www.youtube.com/watch?v=_al6HVy9toc&t=2015s) `space_equation`, cue "in its own"

> in its own grid, the vector sigma of B is zero, d sigma.

![Slide 3.03, The double shear's metric, at 33:45](slide_3_03_double_shear_metric/07_space_equation.png)

### [33:45](https://www.youtube.com/watch?v=_al6HVy9toc&t=2025s) `space_solution`, cue "solve again"

> Solve again: the same result, with t A and x A swapped.

![Slide 3.03, The double shear's metric, at 33:52](slide_3_03_double_shear_metric/08_space_solution.png)

### [33:52](https://www.youtube.com/watch?v=_al6HVy9toc&t=2032s) `space_square`, cue "square again"

> Square again: this time, what is left is d sigma times x A.

![Slide 3.03, The double shear's metric, at 34:01](slide_3_03_double_shear_metric/09_space_square.png)

### [34:02](https://www.youtube.com/watch?v=_al6HVy9toc&t=2042s) `space_curves`, cue "and again"

> And again, the events trace a curve, one for each space distance. Space distance, squeezed into a single line in Galilean spacetime, now spreads out.

![Slide 3.03, The double shear's metric, at 34:18](slide_3_03_double_shear_metric/10_space_curves.png)

### [34:18](https://www.youtube.com/watch?v=_al6HVy9toc&t=2058s) `summary`, cue "in short"

> In short: these curves are the double shear's metric. We can drop the A's: t A becomes t, and x A becomes x.

![Slide 3.03, The double shear's metric, at 34:31](slide_3_03_double_shear_metric/11_summary.png)

### [34:31](https://www.youtube.com/watch?v=_al6HVy9toc&t=2071s) `b`, cue "now let's check"

> Now let's check it with B at rest. The ticks of B, one unit apart, sit right on the curves.

![Slide 3.03, The double shear's metric, at 34:42](slide_3_03_double_shear_metric/12_b.png)

### [34:42](https://www.youtube.com/watch?v=_al6HVy9toc&t=2082s) `shear`, cue "let's gradually"

> Let's gradually shear B and see what happens to the ticks.

![Slide 3.03, The double shear's metric, at 34:47](slide_3_03_double_shear_metric/13_shear.png)

### [34:47](https://www.youtube.com/watch?v=_al6HVy9toc&t=2087s) `short`, cue "the ticks now"

> The ticks now fall short of the curves. But according to the metric, they should slide along them, at the same distance from the origin.

![Slide 3.03, The double shear's metric, at 35:02](slide_3_03_double_shear_metric/14_short.png)

### [35:02](https://www.youtube.com/watch?v=_al6HVy9toc&t=2102s) `not_reversible`, cue "so the double"

> So the double shear that draws B and the formula that measures it disagree. Going to the point of view of B and back does not bring us back to where we started. The double shear is not reversible.

![Slide 3.03, The double shear's metric, at 35:17](slide_3_03_double_shear_metric/15_not_reversible.png)

### [35:17](https://www.youtube.com/watch?v=_al6HVy9toc&t=2117s) `almost`, cue "fortunately"

> Fortunately, we can derive a scaling factor that makes it reversible.

![Slide 3.03, The double shear's metric, at 35:23](slide_3_03_double_shear_metric/16_almost.png)

### [35:23](https://www.youtube.com/watch?v=_al6HVy9toc&t=2123s) `one_factor`, cue "so this first"

> So this first attempt is only missing one scaling factor. Time is no longer absolute.

![Slide 3.03, The double shear's metric, at 35:30](slide_3_03_double_shear_metric/17_one_factor.png)

### [35:30](https://www.youtube.com/watch?v=_al6HVy9toc&t=2130s) `lorentz`, cue "viewers who know"

> Viewers who know special relativity may already recognize it: the Lorentz factor. We will derive it on the next slide.

![Slide 3.03, The double shear's metric, at 35:42](slide_3_03_double_shear_metric/18_lorentz.png)

## Cite

Nicolas A. Blanc, *Discover Spacetime in 1+1 Dimensions: From Galileo to Einstein's gravity* (2026), slide 3.03, "The double shear's metric", video at 32:38. https://doi.org/10.5281/zenodo.24449073 Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Previous: [3.02 The double shear](slide_3_02_double_shear.md) · [All slides](README.md) · Next: [3.04 The Lorentz factor](slide_3_04_lorentz_factor.md)
