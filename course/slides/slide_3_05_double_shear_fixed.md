# 3.05 The double shear, rescaled

*Discover Spacetime in 1+1 Dimensions*, by Nicolas A. Blanc. Chapter 3: Minkowski spacetime. [Watch it from 37:55](https://www.youtube.com/watch?v=_al6HVy9toc&t=2275s) (1:10). Its script: [`slide_3_05_double_shear_fixed.py`](../examples/slide_3_05_double_shear_fixed.py).

**The double shear's scaling problem, fixed by rescaling each shear, and the retry.**

Slide 3.02 found B's grid too small after shearing both ways. This slide works out why, and fixes it: the round trip scales B by 1 - v_B^2; splitting the correction evenly between the two shears rescales each by 1/sqrt(1 - v_B^2). Retried with the rescaled double shear, B's grid lands exactly on the grey one.

## On the slide

Headline, in turn:

- **Double shear** — $\begin{bmatrix} t_B \\ x_B \end{bmatrix} = \begin{bmatrix} 1 & -v_B \\ -v_B & 1 \end{bmatrix}\begin{bmatrix} t_A \\ x_A \end{bmatrix}$

Key points, in order:

- Not reversible: it shrinks by $1 - v_B^2$
- Split the fix between both shears
- Let's rescale B's grid
- And shear in both directions again
- B's ticks now land on the grey grid
- The heart of special relativity, rediscovered

## Beat by beat

Each section starts at a beat of the animation: its time in the video, the words spoken until the next beat, and the slide as it stands at the section's end.

### [37:55](https://www.youtube.com/watch?v=_al6HVy9toc&t=2275s) `opening`

> Here is B again, at zero point six times the speed of light, with its grid, double sheared.

![Slide 3.05, The double shear, rescaled, at 38:04](slide_3_05_double_shear_fixed/00_opening.png)

### [38:05](https://www.youtube.com/watch?v=_al6HVy9toc&t=2285s) `round_trip`, cue "recall the problem"

> Recall the problem: applied both ways, the double shear shrinks everything by one minus v B squared.

![Slide 3.05, The double shear, rescaled, at 38:13](slide_3_05_double_shear_fixed/01_round_trip.png)

### [38:13](https://www.youtube.com/watch?v=_al6HVy9toc&t=2293s) `fix`, cue "the fix is"

> The fix is the Lorentz factor we just found: it rescales each shear by one over the square root of one minus v B squared, splitting the correction evenly between the two directions, just as our assumption required.

![Slide 3.05, The double shear, rescaled, at 38:29](slide_3_05_double_shear_fixed/02_fix.png)

### [38:30](https://www.youtube.com/watch?v=_al6HVy9toc&t=2310s) `rescale`, cue "let's rescale"

> Let's rescale the grid of B.

![Slide 3.05, The double shear, rescaled, at 38:33](slide_3_05_double_shear_fixed/03_rescale.png)

### [38:34](https://www.youtube.com/watch?v=_al6HVy9toc&t=2314s) `counter`, cue "now let's"

> Now let's shear back, in both directions, until B stands upright, as before.

![Slide 3.05, The double shear, rescaled, at 38:40](slide_3_05_double_shear_fixed/04_counter.png)

### [38:41](https://www.youtube.com/watch?v=_al6HVy9toc&t=2321s) `lands`, cue "this time"

> This time, the ticks of B land exactly on the grey grid. The double shear, rescaled by the Lorentz factor, keeps the light cone, keeps the scale, and is reversible.

![Slide 3.05, The double shear, rescaled, at 38:53](slide_3_05_double_shear_fixed/05_lands.png)

### [38:53](https://www.youtube.com/watch?v=_al6HVy9toc&t=2333s) `heart`, cue "and with this"

> And with this, we have just rediscovered the heart of special relativity, with nothing more than a few shears and simple algebra.

![Slide 3.05, The double shear, rescaled, at 39:06](slide_3_05_double_shear_fixed/06_heart.png)

## Cite

Nicolas A. Blanc, *Discover Spacetime in 1+1 Dimensions: From Galileo to Einstein's gravity* (2026), slide 3.05, "The double shear, rescaled", video at 37:55. https://doi.org/10.5281/zenodo.24449073 Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Previous: [3.04 The Lorentz factor](slide_3_04_lorentz_factor.md) · [All slides](README.md) · Next: [3.05b Interlude: Study the effects of relativity](slide_3_05b_interlude.md)
