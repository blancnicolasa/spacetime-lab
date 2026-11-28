# 3.04 The Lorentz factor

*Discover Spacetime in 1+1 Dimensions*, by Nicolas A. Blanc. Chapter 3: Minkowski spacetime. [Watch it from 35:43](https://www.youtube.com/watch?v=_al6HVy9toc&t=2143s) (2:12). Its script: [`slide_3_04_lorentz_factor.py`](../examples/slide_3_04_lorentz_factor.py).

**The Lorentz factor gamma(v), the scale that makes the double shear reversible, derived step by step.**

Slides 3.02 and 3.03 found the double shear's two problems: it scales, and it is not reversible. This slide fixes both at once, searching for a scale factor gamma(v), called the Lorentz factor. Rescale the double shear T(v) by gamma(v); B sees A move at -v, so the way back is the same rule at -v; and the transformation must be reversible, the round trip changing nothing:

gamma(-v) T(-v) gamma(v) T(v) = I.

Gathering the scale factors, and multiplying out T(-v) T(v) = (1 - v^2) I, gives gamma(v) gamma(-v) (1 - v^2) = 1. With no preferred direction, gamma(-v) = gamma(v), so gamma(v)^2 = 1 / (1 - v^2), and gamma(v) = sqrt(1 / (1 - v^2)).

## On the slide

Key points, in order:

- We search for a scale factor $\gamma(v)$
- It is called the Lorentz factor[1]
- (1) The double shear, $T(v)$
- (2) Rescale it by $\gamma(v)$
- (3) B sees A at $-v$, by the same rule
- (4) It must be reversible: substitute (2) into (3)
- (5) The round trip is the identity
- (6) – (8) The calculation: $T(-v)\,T(v) = (1 - v^2)\,I$
- (9) No preferred direction[2]: $\gamma(-v) = \gamma(v)$
- (10) (11) The Lorentz factor: the correct scale

## References

1. H. A. Lorentz, Proc. KNAW 6, 809 (1904)
2. A. A. Michelson, E. W. Morley, Am. J. Sci. 34, 333 (1887)

## Beat by beat

Each section starts at a beat of the animation: its time in the video, the words spoken until the next beat, and the slide as it stands at the section's end.

### [35:43](https://www.youtube.com/watch?v=_al6HVy9toc&t=2143s) `opening`

> On the last slide, the double shear was only one scaling factor off.

![Slide 3.04, The Lorentz factor, at 35:49](slide_3_04_lorentz_factor/00_opening.png)

### [35:50](https://www.youtube.com/watch?v=_al6HVy9toc&t=2150s) `search`, cue "so we search"

> So we search for that factor: we call it gamma of v.

![Slide 3.04, The Lorentz factor, at 35:54](slide_3_04_lorentz_factor/01_search.png)

### [35:54](https://www.youtube.com/watch?v=_al6HVy9toc&t=2154s) `name`, cue "it is known as"

> It is known as the Lorentz factor.

![Slide 3.04, The Lorentz factor, at 35:57](slide_3_04_lorentz_factor/02_name.png)

### [35:58](https://www.youtube.com/watch?v=_al6HVy9toc&t=2158s) `double_shear`, cue "here is the double"

> Here is the double shear again, T of v. The vector a holds the coordinates of an event for A, and the vector b, the coordinates of the same event for B.

![Slide 3.04, The Lorentz factor, at 36:10](slide_3_04_lorentz_factor/03_double_shear.png)

### [36:10](https://www.youtube.com/watch?v=_al6HVy9toc&t=2170s) `rescale`, cue "now we rescale"

> Now we rescale it by gamma of v: this is the rule that turns a into b.

![Slide 3.04, The Lorentz factor, at 36:18](slide_3_04_lorentz_factor/04_rescale.png)

### [36:18](https://www.youtube.com/watch?v=_al6HVy9toc&t=2178s) `way_back`, cue "seen from"

> Seen from the point of view of B, A moves at minus v: so the way back is the same rule, at minus v. And the transformation

![Slide 3.04, The Lorentz factor, at 36:29](slide_3_04_lorentz_factor/05_way_back.png)

### [36:29](https://www.youtube.com/watch?v=_al6HVy9toc&t=2189s) `reversible`, cue "must be reversible"

> must be reversible: going to the point of view of B and back must change nothing. In other words, the product of the two rules

![Slide 3.04, The Lorentz factor, at 36:38](slide_3_04_lorentz_factor/06_reversible.png)

### [36:39](https://www.youtube.com/watch?v=_al6HVy9toc&t=2199s) `identity`, cue "must be the identity"

> must be the identity.

![Slide 3.04, The Lorentz factor, at 36:42](slide_3_04_lorentz_factor/07_identity.png)

### [36:42](https://www.youtube.com/watch?v=_al6HVy9toc&t=2202s) `calculation`, cue "here is the calculation"

> Here is the calculation. You don't need to follow every detail: you can read it later, at your own pace.

![Slide 3.04, The Lorentz factor, at 36:52](slide_3_04_lorentz_factor/08_calculation.png)

### [36:53](https://www.youtube.com/watch?v=_al6HVy9toc&t=2213s) `product`, cue "notice one thing"

> Notice one thing: applied both ways, the double shear shrinks everything by one minus v squared. That is the shrinking we saw on the last two slides.

![Slide 3.04, The Lorentz factor, at 37:03](slide_3_04_lorentz_factor/09_product.png)

### [37:04](https://www.youtube.com/watch?v=_al6HVy9toc&t=2224s) `symmetry`, cue "now comes the key"

> Now comes the key step. We assume that gamma of minus v equals gamma of v: moving left or right at the same speed scales the same way. There is no preferred direction. This fits the experiment of Michelson and Morley: light showed no preferred direction either.

![Slide 3.04, The Lorentz factor, at 37:25](slide_3_04_lorentz_factor/10_symmetry.png)

### [37:26](https://www.youtube.com/watch?v=_al6HVy9toc&t=2246s) `square`, cue "if we accept"

> If we accept this assumption, gamma of v squared is one over one minus v squared, and we immediately get

![Slide 3.04, The Lorentz factor, at 37:34](slide_3_04_lorentz_factor/11_square.png)

### [37:35](https://www.youtube.com/watch?v=_al6HVy9toc&t=2255s) `factor`, cue "the lorentz factor"

> the Lorentz factor: gamma of v is the square root of one over one minus v squared. It is the correct solution: the scale that makes the double shear reversible. Let's retry the double shear, rescaled by gamma.

![Slide 3.04, The Lorentz factor, at 37:55](slide_3_04_lorentz_factor/12_factor.png)

## Cite

Nicolas A. Blanc, *Discover Spacetime in 1+1 Dimensions: From Galileo to Einstein's gravity* (2026), slide 3.04, "The Lorentz factor", video at 35:43. https://doi.org/10.5281/zenodo.24449073 Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Previous: [3.03 The double shear's metric](slide_3_03_double_shear_metric.md) · [All slides](README.md) · Next: [3.05 The double shear, rescaled](slide_3_05_double_shear_fixed.md)
