# 4.02 The Schwarzschild metric

*Discover Spacetime in 1+1 Dimensions*, by Nicolas A. Blanc. Chapter 4: Schwarzschild spacetime. [Watch it from 1:08:46](https://www.youtube.com/watch?v=_al6HVy9toc&t=4126s) (3:11). Its script: [`slide_4_02_schwarzschild_metric.py`](../examples/slide_4_02_schwarzschild_metric.py).

**The Schwarzschild metric, and how it deforms near the horizon.**

Slide 4.01 named the Schwarzschild metric. This slide shows it: its equation, the spacetime around a mass, which depends on the distance r from the mass's center but not on the time t; the grid it is drawn on, the coordinates of an observer far away, which, as the viewer knows by now, only labels events, near the mass or far from it -- only the metric measures; the event horizon, at the Schwarzschild radius, named but left aside, as many other videos cover it; then the metric itself, placed on the grid, moved in time, where it keeps its shape, and toward the horizon, where it deforms, and back. It closes on the question the chapter answers: objects move in straight lines, yet a vertical line, with the same metric all along, is not straight in this spacetime.

## On the slide

Headline, in turn:

- **Schwarzschild metric[1]** — $\mathrm{d}s^2 = -\left(1 - \dfrac{r_s}{r}\right) c^2\,\mathrm{d}t^2 + \left(1 - \dfrac{r_s}{r}\right)^{-1} \mathrm{d}r^2$ — $r_s = \dfrac{2GM}{c^2}$
- **Schwarzschild metric[1]** — $\mathrm{d}s^2 = -\left(1 - \dfrac{1}{r}\right) \mathrm{d}t^2 + \left(1 - \dfrac{1}{r}\right)^{-1} \mathrm{d}r^2$ — $G = c = 1,\ M = \tfrac{1}{2}\ \Rightarrow\ r_s = 1$

Key points, in order:

- The grid: the coordinates of a far observer
- The grid only labels events: only the metric measures
- At $r = r_s = 1$: the event horizon
- It depends on $r$, not on $t$
- The metric holds only at its event, or very near it
- Moving in time, the metric keeps its shape
- Near the horizon, it deforms strongly
- Objects naturally move in straight lines
- Yet a vertical line is not straight here

## References

1. K. Schwarzschild, Sitzungsber. Preuss. Akad. Wiss., 189 (1916)

## Beat by beat

Each section starts at a beat of the animation: its time in the video, the words spoken until the next beat, and the slide as it stands at the section's end.

### [1:08:46](https://www.youtube.com/watch?v=_al6HVy9toc&t=4126s) `opening`

> This is the Schwarzschild metric in 1+1 dimensions: the spacetime around a mass, such as a planet or a star. r is the distance from its center, and r s, the Schwarzschild radius, depends on its mass.

![Slide 4.02, The Schwarzschild metric, at 1:09:05](slide_4_02_schwarzschild_metric/00_opening.png)

### [1:09:05](https://www.youtube.com/watch?v=_al6HVy9toc&t=4145s) `units`, cue "we chose"

> We chose M to be 0.5, so r s is 1 in the units of the diagram.

![Slide 4.02, The Schwarzschild metric, at 1:09:13](slide_4_02_schwarzschild_metric/01_units.png)

### [1:09:14](https://www.youtube.com/watch?v=_al6HVy9toc&t=4154s) `depends`, cue "notice that it depends"

> Notice that it depends on r, but not on t: the metric is the same at all times. Other models, with several moving masses, give metrics that change in time.

![Slide 4.02, The Schwarzschild metric, at 1:09:28](slide_4_02_schwarzschild_metric/02_depends.png)

### [1:09:29](https://www.youtube.com/watch?v=_al6HVy9toc&t=4169s) `grid`, cue "on the diagram"

> On the diagram, time runs up and the distance r runs horizontally, both in units of the Schwarzschild radius. In these units, the diagram looks the same for any mass. The grid gives the coordinates of an observer far away from the mass.

![Slide 4.02, The Schwarzschild metric, at 1:09:49](slide_4_02_schwarzschild_metric/03_grid.png)

### [1:09:49](https://www.youtube.com/watch?v=_al6HVy9toc&t=4189s) `careful`, cue "by now you know"

> By now, you know that the grid cannot be used to measure distances, neither close to the mass nor far away from it: it only labels events. Only the metric measures. At the Schwarzschild radius, r equals 1,

![Slide 4.02, The Schwarzschild metric, at 1:10:07](slide_4_02_schwarzschild_metric/04_careful.png)

### [1:10:08](https://www.youtube.com/watch?v=_al6HVy9toc&t=4208s) `horizon`, cue "lies the event horizon"

> lies the event horizon of the black hole. It is not the focus of this course: many other videos cover black holes and their horizons.

![Slide 4.02, The Schwarzschild metric, at 1:10:19](slide_4_02_schwarzschild_metric/05_horizon.png)

### [1:10:19](https://www.youtube.com/watch?v=_al6HVy9toc&t=4219s) `metric`, cue "let's place"

> Let's place the metric on the grid, far from the horizon. Here, it looks almost like the Minkowski metric. But it holds only at the event where it is placed, or very near it: the spacetime changes from one place to the next. The metric describes a flat spacetime, the tangent space, that touches the Schwarzschild spacetime only at that event. That is why its drawing fades away from that event.

![Slide 4.02, The Schwarzschild metric, at 1:10:56](slide_4_02_schwarzschild_metric/06_metric.png)

### [1:10:56](https://www.youtube.com/watch?v=_al6HVy9toc&t=4256s) `in_time`, cue "moving in time"

> Moving in time, it keeps its shape: the metric does not depend on t.

![Slide 4.02, The Schwarzschild metric, at 1:11:04](slide_4_02_schwarzschild_metric/07_in_time.png)

### [1:11:04](https://www.youtube.com/watch?v=_al6HVy9toc&t=4264s) `toward`, cue "now toward the horizon"

> Now toward the horizon: halfway, it barely changes, but close to the horizon, it deforms strongly. A unit of proper time spans ever more coordinate time, and a unit of proper distance ever less of r.

![Slide 4.02, The Schwarzschild metric, at 1:11:24](slide_4_02_schwarzschild_metric/08_toward.png)

### [1:11:24](https://www.youtube.com/watch?v=_al6HVy9toc&t=4284s) `back`, cue "and back"

> And back: down in time, then out again, the deformation undoes itself: it depends on r alone.

![Slide 4.02, The Schwarzschild metric, at 1:11:35](slide_4_02_schwarzschild_metric/09_back.png)

### [1:11:35](https://www.youtube.com/watch?v=_al6HVy9toc&t=4295s) `straight`, cue "objects naturally move"

> Objects naturally move in straight lines. But in this spacetime, what is straight is no longer obvious.

![Slide 4.02, The Schwarzschild metric, at 1:11:43](slide_4_02_schwarzschild_metric/10_straight.png)

### [1:11:43](https://www.youtube.com/watch?v=_al6HVy9toc&t=4303s) `vertical`, cue "take a vertical line"

> Take a vertical line: its metric is the same all along it, and yet it is not a straight line in this spacetime. The next slides show why.

![Slide 4.02, The Schwarzschild metric, at 1:11:57](slide_4_02_schwarzschild_metric/11_vertical.png)

## Cite

Nicolas A. Blanc, *Discover Spacetime in 1+1 Dimensions: From Galileo to Einstein's gravity* (2026), slide 4.02, "The Schwarzschild metric", video at 1:08:46. https://doi.org/10.5281/zenodo.24449073 Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Previous: [4.01 Einstein's gravity](slide_4_01_einstein_gravity.md) · [All slides](README.md) · Next: [4.03 The reverse metric](slide_4_03_reverse_metric.md)
