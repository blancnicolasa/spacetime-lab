# 4.04 Parallel transport

*Discover Spacetime in 1+1 Dimensions*, by Nicolas A. Blanc. Chapter 4: Schwarzschild spacetime. [Watch it from 1:15:21](https://www.youtube.com/watch?v=_al6HVy9toc&t=4521s) (3:04). Its script: [`slide_4_04_parallel_transport.py`](../examples/slide_4_04_parallel_transport.py).

**Parallel transport, building a free-falling worldline step by step.**

Slide 4.02 closed on a question: observers move in straight lines, yet what is straight in the Schwarzschild spacetime is not obvious. This slide builds such a line, step by step, from the metric alone: an observer A, with its basis vectors along time and space; B, one unit of proper time along the time basis vector, and C, one unit of proper distance along the space basis vector; copied upright, as on the grid, the basis vectors of B and C miss each other: each event has its own metric, its tangent space, and copied upright these do not fit together; one unit of proper distance from B and one unit of proper time from C, each by its own metric, meet at D, the corner that closes the figure, its sides not parallel on the grid but each one unit; boosted, the space basis vector of B reaches D, the gap closing, the time basis vector of C barely turning, and both basis vectors of B tilt, toward the horizon. Each step thus aligns three neighboring tangent spaces, at A, B and C, each a flat, Minkowski-like spacetime. Repeated, the construction traces a worldline that bends toward the horizon: free fall, exact with smaller steps. Carrying the basis vectors without turning them is parallel transport. Naming the worldline a geodesic waits for slide 4.05, which shows it has the most proper time.

## On the slide

Headline, in turn:

- **Parallel transport[1]** — Carry the basis vectors forward, without turning them

Key points, in order:

- Observer A, at rest: its metric and basis vectors
- B: the tip of the time basis vector
- C: the tip of the space basis vector
- Copied upright, the tangent spaces do not fit
- D: the fourth corner, one unit from B and from C
- The basis vectors of B tilt: the gap closes at D
- Each step aligns three neighboring tangent spaces[2]
- The construction repeats from B
- Step by step, the worldline bends toward the horizon
- No force pulls it: this is gravity
- Parallel transport: basis vectors carried without turning

## References

1. T. Levi-Civita, Rend. Circ. Mat. Palermo 42, 173 (1917)
2. Compare Schild's ladder, in C. W. Misner, K. S. Thorne, J. A. Wheeler, Gravitation, Freeman (1973)

## Beat by beat

Each section starts at a beat of the animation: its time in the video, the words spoken until the next beat, and the slide as it stands at the section's end.

### [1:15:21](https://www.youtube.com/watch?v=_al6HVy9toc&t=4521s) `opening`

> Observers naturally move in straight lines. In this spacetime, such a line can be built step by step, from the metric alone.

![Slide 4.04, Parallel transport, at 1:15:32](slide_4_04_parallel_transport/00_opening.png)

### [1:15:32](https://www.youtube.com/watch?v=_al6HVy9toc&t=4532s) `observer`, cue "take an observer"

> Take an observer A, at rest for now,

![Slide 4.04, Parallel transport, at 1:15:36](slide_4_04_parallel_transport/01_observer.png)

### [1:15:36](https://www.youtube.com/watch?v=_al6HVy9toc&t=4536s) `a_metric`, cue "with its metric"

> with its metric

![Slide 4.04, Parallel transport, at 1:15:37](slide_4_04_parallel_transport/02_a_metric.png)

### [1:15:37](https://www.youtube.com/watch?v=_al6HVy9toc&t=4537s) `a_vectors`, cue "and its basis vectors"

> and its basis vectors along time and space.

![Slide 4.04, Parallel transport, at 1:15:41](slide_4_04_parallel_transport/03_a_vectors.png)

### [1:15:41](https://www.youtube.com/watch?v=_al6HVy9toc&t=4541s) `event_b`, cue "the time basis vector"

> The time basis vector of A points at the event B, one unit of proper time later.

![Slide 4.04, Parallel transport, at 1:15:49](slide_4_04_parallel_transport/04_event_b.png)

### [1:15:50](https://www.youtube.com/watch?v=_al6HVy9toc&t=4550s) `event_c`, cue "the space basis vector"

> The space basis vector of A points at the event C, one unit of proper distance away.

![Slide 4.04, Parallel transport, at 1:15:59](slide_4_04_parallel_transport/05_event_c.png)

### [1:15:59](https://www.youtube.com/watch?v=_al6HVy9toc&t=4559s) `upright`, cue "drawn upright"

> Drawn upright, as on the grid, the basis vectors of B and C miss each other. Each event has its own metric, on its own flat, Minkowski-like spacetime. It touches the curved spacetime only at that event, the way a tangent plane touches a curved surface at one point: so it is called the tangent space. Copied upright, the tangent spaces of B and C do not fit together Their basis vectors must be boosted to meet.

![Slide 4.04, Parallel transport, at 1:16:36](slide_4_04_parallel_transport/06_upright.png)

### [1:16:36](https://www.youtube.com/watch?v=_al6HVy9toc&t=4596s) `space_at_b`, cue "one unit of proper distance"

> One unit of proper distance from B, measured with the metric at B, lies on this blue hyperbola.

![Slide 4.04, Parallel transport, at 1:16:44](slide_4_04_parallel_transport/07_space_at_b.png)

### [1:16:44](https://www.youtube.com/watch?v=_al6HVy9toc&t=4604s) `time_at_c`, cue "one unit of proper time"

> One unit of proper time from C, measured with the metric at C, lies on this red one. A boost slides each tip along its hyperbola.

![Slide 4.04, Parallel transport, at 1:16:55](slide_4_04_parallel_transport/08_time_at_c.png)

### [1:16:55](https://www.youtube.com/watch?v=_al6HVy9toc&t=4615s) `event_d`, cue "the two hyperbolas meet"

> The two hyperbolas meet at D, one unit from B and one unit from C: the corner that closes the figure. Drawn on the grid, the figure does not look square, but measured with the metric of each event, every side is one unit.

![Slide 4.04, Parallel transport, at 1:17:14](slide_4_04_parallel_transport/09_event_d.png)

### [1:17:14](https://www.youtube.com/watch?v=_al6HVy9toc&t=4634s) `tilt`, cue "so the space basis"

> So the space basis vector of B turns until its tip reaches D, and the gap closes; the time basis vector of C barely turns. Both basis vectors of B tilt together, toward the horizon.

![Slide 4.04, Parallel transport, at 1:17:33](slide_4_04_parallel_transport/10_tilt.png)

### [1:17:33](https://www.youtube.com/watch?v=_al6HVy9toc&t=4653s) `align`, cue "each step aligns"

> Each step aligns three neighboring tangent spaces, at A, B and C, each a flat, Minkowski-like spacetime, so that they fit together as if spacetime were flat between them.

![Slide 4.04, Parallel transport, at 1:17:48](slide_4_04_parallel_transport/11_align.png)

### [1:17:49](https://www.youtube.com/watch?v=_al6HVy9toc&t=4669s) `repeat`, cue "then the construction repeats"

> Then the construction repeats, B becoming the next A.

![Slide 4.04, Parallel transport, at 1:17:54](slide_4_04_parallel_transport/12_repeat.png)

### [1:17:54](https://www.youtube.com/watch?v=_al6HVy9toc&t=4674s) `worldline`, cue "step by step"

> Step by step, the time basis vectors trace a worldline that bends toward the horizon. With smaller steps, the construction becomes exact.

![Slide 4.04, Parallel transport, at 1:18:06](slide_4_04_parallel_transport/13_worldline.png)

### [1:18:06](https://www.youtube.com/watch?v=_al6HVy9toc&t=4686s) `falls`, cue "the observer falls"

> The observer falls, and no force pulls it: this is gravity.

![Slide 4.04, Parallel transport, at 1:18:12](slide_4_04_parallel_transport/14_falls.png)

### [1:18:13](https://www.youtube.com/watch?v=_al6HVy9toc&t=4693s) `transport`, cue "carrying the basis vectors"

> Carrying the basis vectors without turning them is called parallel transport. The next slide shows what makes its worldline special.

![Slide 4.04, Parallel transport, at 1:18:26](slide_4_04_parallel_transport/15_transport.png)

## Cite

Nicolas A. Blanc, *Discover Spacetime in 1+1 Dimensions: From Galileo to Einstein's gravity* (2026), slide 4.04, "Parallel transport", video at 1:15:21. https://doi.org/10.5281/zenodo.24449073 Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Previous: [4.03 The reverse metric](slide_4_03_reverse_metric.md) · [All slides](README.md) · Next: [4.05 Geodesics in spacetime](slide_4_05_geodesics_in_spacetime.md)
