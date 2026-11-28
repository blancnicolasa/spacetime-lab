# 4.05 Geodesics in spacetime

*Discover Spacetime in 1+1 Dimensions*, by Nicolas A. Blanc. Chapter 4: Schwarzschild spacetime. [Watch it from 1:18:26](https://www.youtube.com/watch?v=_al6HVy9toc&t=4706s) (3:01). Its script: [`slide_4_05_geodesics_in_spacetime.py`](../examples/slide_4_05_geodesics_in_spacetime.py).

**The worldline built by parallel transport takes the most proper time: a geodesic.**

Slide 4.04 built a free-falling worldline by parallel transport. This slide opens on its claim: the worldline takes the most proper time, so it is called straight, a geodesic. Recalling slide 3.11, where the straight worldline took the most proper time, it compares two steps of it, A -> B -> B', two units of proper time, with the grid's straight line, A -> B', which seems longer, measured in one leg with the metric at A; but that is not fair, as the metric at A holds only near A: split into two legs of equal proper time, each measured with the metric where it starts, it is shorter. Then any fair path, a stop M with equal legs: above the one-unit curve of the metric at A, the first leg is longer than one unit; below that of the reverse metric of B' (slide 4.03), the second is; to beat the worldline, a stop must lie in both regions, shaded, and they meet only at B, so no fair path takes more than two units. Its conclusion: Newton's apple follows a geodesic, and is inertial. With steps this coarse the curves overlap by a hair; with smaller steps, they touch exactly at B. Not a formal proof, the slide says, but the idea behind one: Taylor and Wheeler's principle of maximal aging.

## On the slide

Headline, in turn:

- **Geodesic[1]** — The worldline that takes the most proper time

Key points, in order:

- Two steps of the worldline: $1 + 1 = 2$
- The grid's straight line, in one leg: slightly more
- Not fair: the metric at A holds only near A
- In two equal legs: slightly less
- Every fair path loses: take a fair stop M
- Above the metric at A, the first leg is over one unit
- Below the reverse metric of B', the second is
- To beat our worldline, a stop must lie in both
- But the two regions meet only at B
- No fair path takes more than two units
- Not a formal proof, but the idea behind one[1]
- Newton's apple follows a geodesic: it is inertial

## References

1. E. F. Taylor, J. A. Wheeler, Spacetime Physics, 2nd ed., W. H. Freeman (1992)

## Beat by beat

Each section starts at a beat of the animation: its time in the video, the words spoken until the next beat, and the slide as it stands at the section's end.

### [1:18:26](https://www.youtube.com/watch?v=_al6HVy9toc&t=4706s) `opening`

> The last slide built a worldline by parallel transport. It takes the most proper time, so we call it straight: such a worldline is called a geodesic. This is not obvious, and this slide shows why it holds. In the last chapter, the twin who stayed home followed a straight worldline, and it took the most proper time.

![Slide 4.05, Geodesics in spacetime, at 1:18:52](slide_4_05_geodesics_in_spacetime/00_opening.png)

### [1:18:52](https://www.youtube.com/watch?v=_al6HVy9toc&t=4732s) `chain`, cue "here are two steps"

> Here are two steps of our worldline, from A to B, then to B prime: one unit of proper time each, two in all. On the grid, the line from A straight to B prime looks straighter.

![Slide 4.05, Geodesics in spacetime, at 1:19:11](slide_4_05_geodesics_in_spacetime/01_chain.png)

### [1:19:12](https://www.youtube.com/watch?v=_al6HVy9toc&t=4752s) `chord`, cue "measured with"

> Measured with the metric at A, it takes slightly more than two.

![Slide 4.05, Geodesics in spacetime, at 1:19:18](slide_4_05_geodesics_in_spacetime/02_chord.png)

### [1:19:18](https://www.youtube.com/watch?v=_al6HVy9toc&t=4758s) `catch`, cue "but here is"

> But here is the catch: this measure is not fair. We approximate spacetime with tangent spaces, and the metric at A holds only near A. Our worldline is measured in two legs of equal proper time, so the line to B prime must be as well.

![Slide 4.05, Geodesics in spacetime, at 1:19:40](slide_4_05_geodesics_in_spacetime/03_catch.png)

### [1:19:40](https://www.youtube.com/watch?v=_al6HVy9toc&t=4780s) `split`, cue "split into two"

> Split into two equal legs, each measured with the metric where it starts, it takes slightly less than two: our worldline wins.

![Slide 4.05, Geodesics in spacetime, at 1:19:51](slide_4_05_geodesics_in_spacetime/04_split.png)

### [1:19:51](https://www.youtube.com/watch?v=_al6HVy9toc&t=4791s) `kiss`, cue "every fair path"

> Every fair path loses the same way. Take any fair stop M: its two legs are equal.

![Slide 4.05, Geodesics in spacetime, at 1:19:59](slide_4_05_geodesics_in_spacetime/05_kiss.png)

### [1:19:59](https://www.youtube.com/watch?v=_al6HVy9toc&t=4799s) `above`, cue "above the curve"

> Above the curve of the metric at A, the first leg is longer than one unit.

![Slide 4.05, Geodesics in spacetime, at 1:20:05](slide_4_05_geodesics_in_spacetime/06_above.png)

### [1:20:05](https://www.youtube.com/watch?v=_al6HVy9toc&t=4805s) `below`, cue "below the curve"

> Below the curve of the reverse metric of B prime, the second leg is longer than one unit.

![Slide 4.05, Geodesics in spacetime, at 1:20:11](slide_4_05_geodesics_in_spacetime/07_below.png)

### [1:20:12](https://www.youtube.com/watch?v=_al6HVy9toc&t=4812s) `both`, cue "to beat our"

> To beat our worldline, a fair path needs both: its stop must lie in both regions.

![Slide 4.05, Geodesics in spacetime, at 1:20:19](slide_4_05_geodesics_in_spacetime/08_both.png)

### [1:20:19](https://www.youtube.com/watch?v=_al6HVy9toc&t=4819s) `meet`, cue "but the two regions"

> But the two regions meet only at B.

![Slide 4.05, Geodesics in spacetime, at 1:20:23](slide_4_05_geodesics_in_spacetime/09_meet.png)

### [1:20:23](https://www.youtube.com/watch?v=_al6HVy9toc&t=4823s) `none`, cue "so no fair path"

> So no fair path takes more than two units, and only our worldline reaches two. With steps this coarse, the curves overlap by a hair; with smaller steps, they touch exactly at B.

![Slide 4.05, Geodesics in spacetime, at 1:20:40](slide_4_05_geodesics_in_spacetime/10_none.png)

### [1:20:40](https://www.youtube.com/watch?v=_al6HVy9toc&t=4840s) `proof`, cue "this is not"

> This is not a formal proof, but it is the idea behind one: for smooth spacetimes and nearby paths, mathematicians make it rigorous. Taylor and Wheeler call this the principle of maximal aging: between two events, a free-falling object follows the worldline that takes the most proper time.

![Slide 4.05, Geodesics in spacetime, at 1:21:04](slide_4_05_geodesics_in_spacetime/11_proof.png)

### [1:21:04](https://www.youtube.com/watch?v=_al6HVy9toc&t=4864s) `conclusion`, cue "with this"

> With this, we have shown that Newton's apple follows a geodesic, the worldline that takes the most proper time. A geodesic is straight, by definition, so the apple is not accelerating in spacetime: it is inertial. On the next slide, we explain why Newton is accelerating in spacetime.

![Slide 4.05, Geodesics in spacetime, at 1:21:27](slide_4_05_geodesics_in_spacetime/12_conclusion.png)

## Cite

Nicolas A. Blanc, *Discover Spacetime in 1+1 Dimensions: From Galileo to Einstein's gravity* (2026), slide 4.05, "Geodesics in spacetime", video at 1:18:26. https://doi.org/10.5281/zenodo.24449073 Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Previous: [4.04 Parallel transport](slide_4_04_parallel_transport.md) · [All slides](README.md) · Next: [4.06 Newton's apple](slide_4_06_newtons_apple.md)
