# 3.12 An accelerated trip

*Discover Spacetime in 1+1 Dimensions*, by Nicolas A. Blanc. Chapter 3: Minkowski spacetime. [Watch it from 55:27](https://www.youtube.com/watch?v=_al6HVy9toc&t=3327s) (4:13). Its script: [`slide_3_12_minkowski_acceleration.py`](../examples/slide_3_12_minkowski_acceleration.py).

**An accelerated worldline's proper time, measured with straight pieces.**

Slide 3.11 settled the twin paradox with a sharp turn. This slide makes the turn smooth: a traveller leaves, speeds up, turns round and comes back, its acceleration changing all along. We can only measure straight pieces, inertial motion, so we cut the worldline into them and add their proper times: one piece, the observer at rest's own worldline, 10; then two, four, eight, the sum shrinking, 9.47, 9.04, 8.81, as each new kink makes a triangle whose two sides hold less proper time than the third; in the limit, the integral of the worldline itself, 8.69. The traveller ages less than the observer at rest: the straight worldline still has the most proper time.

An inset plots the two proper times against each other: across, the accelerated observer's; up, the clock at rest, read along the accelerated observer's line of simultaneity. Along each piece the curve climbs below the diagonal, the clock at rest running slow; at each kink, as the line of simultaneity swings, it steps: up when the traveller accelerates toward the observer at rest, down when it accelerates away, the more the farther. Every curve ends at 10, the reunion, further left as the pieces multiply. In the limit, the ride along the worldline spreads the steps into a smooth climb, steep through the turn: the jump at slide 3.11's sharp turn, spread over a smooth one.

## On the slide

Headline, in turn:

- **Proper time, piece by piece** — $\tau \approx \sum \sqrt{\Delta t^2 - \Delta x^2}$
- **Proper time of a worldline** — $\tau = \int \sqrt{1 - v^2}\, \mathrm{d}t$

Key points, in order:

- A smooth trip: the traveller accelerates
- One straight piece: the observer at rest, $10$
- Inset: the clock at rest, as the traveller reads it
- Each kink makes a triangle: the sum shrinks
- Between kinks it runs slow; at each kink it jumps
- Accelerating away, the clock at rest slips back
- In the limit: the traveller's proper time, $8.69$
- Through the turn, the clock at rest races ahead
- The straight worldline still has the most proper time

## Beat by beat

Each section starts at a beat of the animation: its time in the video, the words spoken until the next beat, and the slide as it stands at the section's end.

### [55:27](https://www.youtube.com/watch?v=_al6HVy9toc&t=3327s) `opening`

> Here is a traveller on a smooth worldline. It leaves the twin at home at A, turns around at B, and comes back at C. Its acceleration changes all along the way.

![Slide 3.12, An accelerated trip, at 55:41](slide_3_12_minkowski_acceleration/00_opening.png)

### [55:41](https://www.youtube.com/watch?v=_al6HVy9toc&t=3341s) `triangle`, cue "the previous slide replaced"

> The previous slide replaced such a worldline with a triangle: the path A, B, C holds less proper time than the path A C. We refine this: we split each straight piece in two, again and again, and add up their proper times. Here is the

![Slide 3.12, An accelerated trip, at 56:02](slide_3_12_minkowski_acceleration/01_triangle.png)

### [56:02](https://www.youtube.com/watch?v=_al6HVy9toc&t=3362s) `sum`, cue "sum formula"

> sum formula. The previous slide also showed why: at the turn, the line of simultaneity swings and points to a later event on the clock at rest. This slide takes a closer look.

The slide looks as at the end of `triangle`: [its picture](slide_3_12_minkowski_acceleration/01_triangle.png).

### [56:19](https://www.youtube.com/watch?v=_al6HVy9toc&t=3379s) `one_chord`, cue "we begin"

> We begin again with one straight piece, from A to C: the worldline of the observer at rest. It measures ten years.

![Slide 3.12, An accelerated trip, at 56:29](slide_3_12_minkowski_acceleration/03_one_chord.png)

### [56:29](https://www.youtube.com/watch?v=_al6HVy9toc&t=3389s) `inset`, cue "the inset"

> The inset plots two proper times. Across, the accelerated observer. Up, the clock at rest, read along the line of simultaneity of the accelerated observer. The clock at rest jumps when this line swings. For the first piece, both observers are the same, so the curve is the diagonal. There is no jump.

![Slide 3.12, An accelerated trip, at 56:59](slide_3_12_minkowski_acceleration/04_inset.png)

### [56:59](https://www.youtube.com/watch?v=_al6HVy9toc&t=3419s) `two_chords`, cue "now let's break"

> Now let's break the piece in two, at the turn. The two new pieces and the straight one form a triangle, just like in the twin paradox. The two new pieces hold less proper time: nine point four seven.

![Slide 3.12, An accelerated trip, at 57:16](slide_3_12_minkowski_acceleration/05_two_chords.png)

### [57:16](https://www.youtube.com/watch?v=_al6HVy9toc&t=3436s) `look`, cue "look at the inset"

> Look at the inset. Along each piece, the curve stays below the diagonal: for the traveller, the clock at rest runs slow. The line of simultaneity swings at the kink, and the clock at rest jumps ahead.

![Slide 3.12, An accelerated trip, at 57:33](slide_3_12_minkowski_acceleration/06_look.png)

### [57:33](https://www.youtube.com/watch?v=_al6HVy9toc&t=3453s) `curve_end`, cue "the curve still"

> The curve still ends at ten, at the reunion, but left from the diagonal: the traveller is younger.

![Slide 3.12, An accelerated trip, at 57:41](slide_3_12_minkowski_acceleration/07_curve_end.png)

### [57:42](https://www.youtube.com/watch?v=_al6HVy9toc&t=3462s) `four_chords`, cue "doubling again"

> Doubling again, each new kink makes a new triangle. The sum shrinks further.

![Slide 3.12, An accelerated trip, at 57:50](slide_3_12_minkowski_acceleration/08_four_chords.png)

### [57:50](https://www.youtube.com/watch?v=_al6HVy9toc&t=3470s) `step_down`, cue "notice"

> Notice the small step down. Here the traveller speeds up, away from the observer at rest. The line of simultaneity tilts back, and the clock at rest slips back a little. The rule: accelerate away from the observer at rest, and its clock slips back; accelerate toward it, and its clock jumps ahead. The farther away, the bigger the jump. The big jumps come in the turn, far from the observer at rest.

![Slide 3.12, An accelerated trip, at 58:24](slide_3_12_minkowski_acceleration/09_step_down.png)

### [58:25](https://www.youtube.com/watch?v=_al6HVy9toc&t=3505s) `eight_chords`, cue "and once more"

> And once more: more steps, smaller ones. The curve ends further left still: eight point eight one.

![Slide 3.12, An accelerated trip, at 58:36](slide_3_12_minkowski_acceleration/10_eight_chords.png)

### [58:36](https://www.youtube.com/watch?v=_al6HVy9toc&t=3516s) `integral`, cue "the pieces become"

> The pieces become infinitely short in the limit. Each takes the velocity of its instant, and the sum becomes an integral.

![Slide 3.12, An accelerated trip, at 58:46](slide_3_12_minkowski_acceleration/11_integral.png)

### [58:47](https://www.youtube.com/watch?v=_al6HVy9toc&t=3527s) `worldline_pass`, cue "let's ride along"

> Let's ride along. The clock at rest runs slow going out.

![Slide 3.12, An accelerated trip, at 58:51](slide_3_12_minkowski_acceleration/12_worldline_pass.png)

### [58:51](https://www.youtube.com/watch?v=_al6HVy9toc&t=3531s) `turn`, cue "the line swings"

> The line swings smoothly through the turn, and the clock at rest races ahead.

![Slide 3.12, An accelerated trip, at 58:58](slide_3_12_minkowski_acceleration/13_turn.png)

### [58:59](https://www.youtube.com/watch?v=_al6HVy9toc&t=3539s) `back`, cue "it runs slow again"

> It runs slow again on the way back. The inset shows the steps melted into a smooth curve. The traveller has aged eight point six nine years at the reunion.

![Slide 3.12, An accelerated trip, at 59:12](slide_3_12_minkowski_acceleration/14_back.png)

### [59:12](https://www.youtube.com/watch?v=_al6HVy9toc&t=3552s) `lesson`, cue "so the traveller"

> So the traveller ages less than the observer at rest. Sharp turn or smooth acceleration: the straight worldline has the most proper time. We can now compute the proper time of any worldline. Next, we go the other way: we build a worldline from its acceleration. But first, we need another concept for speed.

![Slide 3.12, An accelerated trip, at 59:40](slide_3_12_minkowski_acceleration/15_lesson.png)

## Cite

Nicolas A. Blanc, *Discover Spacetime in 1+1 Dimensions: From Galileo to Einstein's gravity* (2026), slide 3.12, "An accelerated trip", video at 55:27. https://doi.org/10.5281/zenodo.24449073 Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Previous: [3.11b Interlude: Ride an accelerated worldline](slide_3_11b_interlude.md) · [All slides](README.md) · Next: [3.13 Rapidity](slide_3_13_minkowski_rapidity.md)
