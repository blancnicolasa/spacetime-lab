# 3.06 The Minkowski metric

*Discover Spacetime in 1+1 Dimensions*, by Nicolas A. Blanc. Chapter 3: Minkowski spacetime. [Watch it from 39:14](https://www.youtube.com/watch?v=_al6HVy9toc&t=2354s) (3:07). Its script: [`slide_3_06_minkowski_metric_1.py`](../examples/slide_3_06_minkowski_metric_1.py).

**The Minkowski metric, read off the Lorentz transformation, and kept by it.**

Slides 3.04 and 3.05 found the transformation of special relativity: the double shear, rescaled by the Lorentz factor, the Lorentz transformation. This slide reads its metric off it, as slides 2.05 and 3.03 did for the Galilean transformation and the double shear, time first: B's vector tau, [d_tau; 0], gives the events at time distance d_tau from the origin, t_A = d_tau / sqrt(1 - v_B^2) and x_A = v_B d_tau / sqrt(1 - v_B^2); squared and subtracted, the speed cancels, t_A^2 - x_A^2 = d_tau^2, the blue hyperbola; and space alike, x_A^2 - t_A^2 = d_sigma^2, the red one; between them, the light cone, at zero distance. Then an observer swings, and its ticks slide along the hyperbolas, never off them, unlike the double shear's: the Lorentz transformation keeps the metric, one formula for time and space, ds^2 = dx^2 - dt^2.

## On the slide

Headline, in turn:

- **Lorentz transformation[1,2]** — $\begin{bmatrix} t_B \\ x_B \end{bmatrix} = \frac{1}{\sqrt{1 - v_B^2}} \begin{bmatrix} 1 & -v_B \\ -v_B & 1 \end{bmatrix}\begin{bmatrix} t_A \\ x_A \end{bmatrix}$
- **Minkowski metric[3]** — $\mathrm{d}s^2 = \mathrm{d}x^2 - \mathrm{d}t^2$

Key points, in order:

- The light cone: zero distance, between space and time
- The ticks stay on the hyperbolas: the metric is kept
- $\mathrm{d}s^2$ is a variable: it can be negative
- $\mathrm{d}s^2 > 0$: proper space distance, $\mathrm{d}s^2 = {\mathrm{d}\sigma}^2$
- $\mathrm{d}s^2 < 0$: proper time distance, $\mathrm{d}s^2 = -{\mathrm{d}\tau}^2$

## References

1. H. A. Lorentz, Proc. KNAW 6, 809 (1904)
2. H. Poincaré, C. R. Acad. Sci. Paris 140, 1504 (1905)
3. H. Minkowski, Phys. Z. 10, 104 (1909)

## Beat by beat

Each section starts at a beat of the animation: its time in the video, the words spoken until the next beat, and the slide as it stands at the section's end.

### [39:14](https://www.youtube.com/watch?v=_al6HVy9toc&t=2354s) `opening`

> We have found the transformation of special relativity: the double shear, rescaled by the Lorentz factor. It is called the Lorentz transformation. Let's read its metric off it, as we did for the Galilean transformation and for the double shear.

![Slide 3.06, The Minkowski metric, at 39:29](slide_3_06_minkowski_metric_1/00_opening.png)

### [39:30](https://www.youtube.com/watch?v=_al6HVy9toc&t=2370s) `time_heading`, cue "first time distance"

> First, time distance.

![Slide 3.06, The Minkowski metric, at 39:33](slide_3_06_minkowski_metric_1/01_time_heading.png)

### [39:33](https://www.youtube.com/watch?v=_al6HVy9toc&t=2373s) `time_equation`, cue "in its own grid"

> In its own grid, the vector tau of B is d tau, zero. Let's put it into the Lorentz transformation.

![Slide 3.06, The Minkowski metric, at 39:42](slide_3_06_minkowski_metric_1/02_time_equation.png)

### [39:43](https://www.youtube.com/watch?v=_al6HVy9toc&t=2383s) `time_solution`, cue "solve for"

> Solve for the coordinates of A: this is what we get.

![Slide 3.06, The Minkowski metric, at 39:48](slide_3_06_minkowski_metric_1/03_time_solution.png)

### [39:48](https://www.youtube.com/watch?v=_al6HVy9toc&t=2388s) `time_square`, cue "now square them"

> Now square them, and subtract: one minus v B squared appears above and below, and cancels. The speed is gone: t A squared minus x A squared equals d tau squared.

![Slide 3.06, The Minkowski metric, at 40:05](slide_3_06_minkowski_metric_1/04_time_square.png)

### [40:06](https://www.youtube.com/watch?v=_al6HVy9toc&t=2406s) `time_curves`, cue "whatever the speed"

> Whatever the speed of B, these events lie on one curve, a blue hyperbola, one for each time distance. The straight blue horizontal lines from the Galilean spacetime are bent into the hyperbolas.

![Slide 3.06, The Minkowski metric, at 40:22](slide_3_06_minkowski_metric_1/05_time_curves.png)

### [40:22](https://www.youtube.com/watch?v=_al6HVy9toc&t=2422s) `space_heading`, cue "now space distance"

> Now, space distance.

![Slide 3.06, The Minkowski metric, at 40:26](slide_3_06_minkowski_metric_1/06_space_heading.png)

### [40:26](https://www.youtube.com/watch?v=_al6HVy9toc&t=2426s) `space_equation`, cue "again in its own"

> Again in its own grid, the vector sigma of B is zero, d sigma.

![Slide 3.06, The Minkowski metric, at 40:33](slide_3_06_minkowski_metric_1/07_space_equation.png)

### [40:33](https://www.youtube.com/watch?v=_al6HVy9toc&t=2433s) `space_solution`, cue "solve again"

> Solve again: the same result, with t A and x A swapped.

![Slide 3.06, The Minkowski metric, at 40:38](slide_3_06_minkowski_metric_1/08_space_solution.png)

### [40:38](https://www.youtube.com/watch?v=_al6HVy9toc&t=2438s) `space_square`, cue "square again"

> Square again: the speed cancels once more, and x A squared minus t A squared equals d sigma squared:

![Slide 3.06, The Minkowski metric, at 40:48](slide_3_06_minkowski_metric_1/09_space_square.png)

### [40:49](https://www.youtube.com/watch?v=_al6HVy9toc&t=2449s) `space_curves`, cue "the red hyperbolas"

> the red hyperbolas. The space region of Galilean spacetime, squeezed into a single line at t equals zero, now spreads everywhere outside the light cone.

![Slide 3.06, The Minkowski metric, at 41:01](slide_3_06_minkowski_metric_1/10_space_curves.png)

### [41:01](https://www.youtube.com/watch?v=_al6HVy9toc&t=2461s) `summary`, cue "at this point"

> At this point, we can drop the A's from the metric: t A becomes t, and x A becomes x.

![Slide 3.06, The Minkowski metric, at 41:12](slide_3_06_minkowski_metric_1/11_summary.png)

### [41:13](https://www.youtube.com/watch?v=_al6HVy9toc&t=2473s) `cone`, cue "the light cone"

> The light cone separates space from time. It holds the events at zero distance from the origin: the ones light connects.

![Slide 3.06, The Minkowski metric, at 41:23](slide_3_06_minkowski_metric_1/12_cone.png)

### [41:23](https://www.youtube.com/watch?v=_al6HVy9toc&t=2483s) `swing`, cue "now let's swing"

> Now let's swing an observer, as we did with the double shear. See the ticks: they slide along the hyperbolas, and never leave them.

![Slide 3.06, The Minkowski metric, at 41:35](slide_3_06_minkowski_metric_1/13_swing.png)

### [41:35](https://www.youtube.com/watch?v=_al6HVy9toc&t=2495s) `formula`, cue "traditionally the literature"

> Traditionally, the literature merges these two formulas, which differ only by a sign, into one: d s squared equals d x squared minus d t squared.

![Slide 3.06, The Minkowski metric, at 41:50](slide_3_06_minkowski_metric_1/14_formula.png)

### [41:50](https://www.youtube.com/watch?v=_al6HVy9toc&t=2510s) `variable`, cue "despite its look"

> Despite its look, d s squared is not an expression: it is a variable, which can be negative. Its sign tells which distance it holds.

![Slide 3.06, The Minkowski metric, at 42:02](slide_3_06_minkowski_metric_1/15_variable.png)

### [42:02](https://www.youtube.com/watch?v=_al6HVy9toc&t=2522s) `positive`, cue "positive a proper"

> Positive: a proper space distance, d sigma squared.

![Slide 3.06, The Minkowski metric, at 42:07](slide_3_06_minkowski_metric_1/16_positive.png)

### [42:07](https://www.youtube.com/watch?v=_al6HVy9toc&t=2527s) `negative`, cue "negative a proper"

> Negative: a proper time distance, minus d tau squared. Zero: the light cone.

![Slide 3.06, The Minkowski metric, at 42:21](slide_3_06_minkowski_metric_1/17_negative.png)

## Cite

Nicolas A. Blanc, *Discover Spacetime in 1+1 Dimensions: From Galileo to Einstein's gravity* (2026), slide 3.06, "The Minkowski metric", video at 39:14. https://doi.org/10.5281/zenodo.24449073 Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Previous: [3.05b Interlude: Study the effects of relativity](slide_3_05b_interlude.md) · [All slides](README.md) · Next: [3.07 The metric at work](slide_3_07_minkowski_metric_2.md)
