# 2.03 The Galilean shear

*Discover Spacetime in 1+1 Dimensions*, by Nicolas A. Blanc. Chapter 2: Galilean spacetime. [Watch it from 13:35](https://www.youtube.com/watch?v=_al6HVy9toc&t=815s) (2:28). Its script: [`slide_2_03_galilean_shear_transform.py`](../examples/slide_2_03_galilean_shear_transform.py).

**The Galilean transformation is a shear.**

Slide 2.02 used the Galilean transformation to turn A's coordinates of an event into B's. This slide writes it as a matrix,

[t_B, x_B] = [[1, 0], [-v_B, 1]] [t_A, x_A],

reads B's speed as an angle, v_B = tan(alpha), alpha between A's worldline and B's, and so finds a shear, [[1, 0], [-tan(alpha), 1]]: applied to A's diagram, it sets B's worldline upright, and E lands where the formula put it. With B upright, B's grid is easily drawn, and the counter-shear carries it back into A's view.

## On the slide

Key points, in order:

- The Galilean transformation, as a matrix
- Its first row keeps time, its second shifts position
- The speed of B is the tangent of α
- The matrix is a shear by the angle α
- The worldline of B stands upright: B is at rest
- Time stays the same, only positions slide
- And E lands where the formula said
- With B at rest, its grid is easy to draw
- Now counter-shear, back to the view of A
- A now sees the grid of B, leaning with B
- Its lines: B at rest, and the time A and B share
- The Galilean transformation is just a shear

## Beat by beat

Each section starts at a beat of the animation: its time in the video, the words spoken until the next beat, and the slide as it stands at the section's end.

### [13:35](https://www.youtube.com/watch?v=_al6HVy9toc&t=815s) `opening`

> Here is the diagram of observer A from the last slide, with the same event E. The Galilean transformation

![Slide 2.03, The Galilean shear, at 13:47](slide_2_03_galilean_shear_transform/00_opening.png)

### [13:47](https://www.youtube.com/watch?v=_al6HVy9toc&t=827s) `matrix`, cue "is linear"

> is linear, so we can write it as a matrix. The column t B, x B equals this matrix times the column t A, x A.

![Slide 2.03, The Galilean shear, at 13:58](slide_2_03_galilean_shear_transform/01_matrix.png)

### [13:59](https://www.youtube.com/watch?v=_al6HVy9toc&t=839s) `rows`, cue "its first row"

> Its first row keeps time: one, zero. Its second row shifts position: minus v B, then one. This matrix is a well-known transformation: a shear. Now,

![Slide 2.03, The Galilean shear, at 14:15](slide_2_03_galilean_shear_transform/02_rows.png)

### [14:15](https://www.youtube.com/watch?v=_al6HVy9toc&t=855s) `angle`, cue "speed represents"

> speed represents also an angle. Call alpha the angle between the worldline of A and the worldline of B. The speed of B is the tangent of alpha: one kilometer per hour gives forty-five degrees. Let's put this

![Slide 2.03, The Galilean shear, at 14:33](slide_2_03_galilean_shear_transform/03_angle.png)

### [14:33](https://www.youtube.com/watch?v=_al6HVy9toc&t=873s) `shear_matrix`, cue "into the matrix"

> into the matrix: with tangent alpha in place of v B, it is a shear by the angle alpha.

![Slide 2.03, The Galilean shear, at 14:40](slide_2_03_galilean_shear_transform/04_shear_matrix.png)

### [14:41](https://www.youtube.com/watch?v=_al6HVy9toc&t=881s) `shear`, cue "let's apply"

> Let's apply it to the diagram. Every event slides along its horizontal line, the further from the x axis, the further it slides. The worldline of B stands upright: B is now at rest.

![Slide 2.03, The Galilean shear, at 14:56](slide_2_03_galilean_shear_transform/05_shear.png)

### [14:56](https://www.youtube.com/watch?v=_al6HVy9toc&t=896s) `time`, cue "time stays"

> Time stays the same, only positions slide. And E

![Slide 2.03, The Galilean shear, at 15:01](slide_2_03_galilean_shear_transform/06_time.png)

### [15:01](https://www.youtube.com/watch?v=_al6HVy9toc&t=901s) `landed`, cue "lands at"

> lands at one kilometer and two hours: exactly where the formula put it on the last slide.

![Slide 2.03, The Galilean shear, at 15:08](slide_2_03_galilean_shear_transform/07_landed.png)

### [15:09](https://www.youtube.com/watch?v=_al6HVy9toc&t=909s) `grid_point`, cue "with b at rest"

> With B at rest, its grid is easy to draw:

![Slide 2.03, The Galilean shear, at 15:14](slide_2_03_galilean_shear_transform/08_grid_point.png)

### [15:14](https://www.youtube.com/watch?v=_al6HVy9toc&t=914s) `b_grid`, cue "let's draw the grid"

> let's draw the grid of B.

![Slide 2.03, The Galilean shear, at 15:17](slide_2_03_galilean_shear_transform/09_b_grid.png)

### [15:17](https://www.youtube.com/watch?v=_al6HVy9toc&t=917s) `counter`, cue "now counter"

> Now counter-shear, back to the point of view of A. Everything slides back, and the grid of B with it. A stands

![Slide 2.03, The Galilean shear, at 15:27](slide_2_03_galilean_shear_transform/10_counter.png)

### [15:28](https://www.youtube.com/watch?v=_al6HVy9toc&t=928s) `sees`, cue "upright again"

> upright again, and now A sees the grid of B, leaning with B. The

![Slide 2.03, The Galilean shear, at 15:34](slide_2_03_galilean_shear_transform/11_sees.png)

### [15:35](https://www.youtube.com/watch?v=_al6HVy9toc&t=935s) `lines`, cue "tilted lines"

> tilted lines are observers at rest relative to B. Its horizontal lines are those of A: the time they share.

![Slide 2.03, The Galilean shear, at 15:45](slide_2_03_galilean_shear_transform/12_lines.png)

### [15:46](https://www.youtube.com/watch?v=_al6HVy9toc&t=946s) `conclusion`, cue "so the Galilean"

> So the Galilean transformation is just a shear. As you saw, we could draw the grid of B in the coordinates of A. Next, let's look more closely at what an inertial frame of reference is.

![Slide 2.03, The Galilean shear, at 16:04](slide_2_03_galilean_shear_transform/13_conclusion.png)

## Cite

Nicolas A. Blanc, *Discover Spacetime in 1+1 Dimensions: From Galileo to Einstein's gravity* (2026), slide 2.03, "The Galilean shear", video at 13:35. https://doi.org/10.5281/zenodo.24449073 Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Previous: [2.02 The Galilean transformation](slide_2_02_galilean_transform.md) · [All slides](README.md) · Next: [2.03b Interlude: Spacetime velocity and our first metric!](slide_2_03b_interlude.md)
