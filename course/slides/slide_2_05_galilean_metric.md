# 2.05 The Galilean metric

*Discover Spacetime in 1+1 Dimensions*, by Nicolas A. Blanc. Chapter 2: Galilean spacetime. [Watch it from 19:27](https://www.youtube.com/watch?v=_al6HVy9toc&t=1167s) (4:37). Its script: [`slide_2_05_galilean_metric.py`](../examples/slide_2_05_galilean_metric.py).

**The Galilean metric, read off the transformation and carried to any event.**

Slide 2.04 found an observer's proper time and proper distance. This slide generalizes them. The Galilean transformation, time first, tells which events are one unit from the origin for an observer B at any speed: in time, t_A = d_tau and x_A = v_B d_tau, so all events on a line t = d_tau are d_tau from the origin; in space, t_A = 0 and x_A = d_sigma, so only events at one time have a space distance. That is the metric, d_tau = |Delta t| and d_sigma = |Delta x| if Delta t = 0. Spacetime is flat, so the metric can be centered on any event and measures every distance from it.

## On the slide

Headline, in turn:

- **Galilean transformation** — $\begin{bmatrix} t_B \\ x_B \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ -v_B & 1 \end{bmatrix} \begin{bmatrix} t_A \\ x_A \end{bmatrix}$
- **The metric measures time to any past or future event and space only to simultaneous ones**

Key points, in order:

- Galilean metric: one measuring device for all observers
- The metric can be centered on any event
- Let's measure the path P, Q, R, S, back to P
- The shear slides events along equidistant lines

## Beat by beat

Each section starts at a beat of the animation: its time in the video, the words spoken until the next beat, and the slide as it stands at the section's end.

### [19:27](https://www.youtube.com/watch?v=_al6HVy9toc&t=1167s) `opening`

> The metric is nothing more than a formula that gives the distance between any two events either in time or in space. Figuratively speaking, it is a measuring device for time and space distances, shared by all observers. And we can derive this formula directly from the Galilean transformation.

![Slide 2.05, The Galilean metric, at 19:51](slide_2_05_galilean_metric/00_opening.png)

### [19:52](https://www.youtube.com/watch?v=_al6HVy9toc&t=1192s) `time_heading`, cue "first time distance"

> First, time distance.

![Slide 2.05, The Galilean metric, at 19:54](slide_2_05_galilean_metric/01_time_heading.png)

### [19:55](https://www.youtube.com/watch?v=_al6HVy9toc&t=1195s) `time_equation`, cue "in its own grid"

> In its own grid, the vector tau of B is d tau, zero. Let's put it into the transformation.

![Slide 2.05, The Galilean metric, at 20:03](slide_2_05_galilean_metric/02_time_equation.png)

### [20:03](https://www.youtube.com/watch?v=_al6HVy9toc&t=1203s) `time_solution`, cue "solve for"

> Solve for the coordinates of A: t A equals d tau, and x A equals v B times d tau. Whatever the speed of B, t A is d tau.

![Slide 2.05, The Galilean metric, at 20:16](slide_2_05_galilean_metric/03_time_solution.png)

### [20:17](https://www.youtube.com/watch?v=_al6HVy9toc&t=1217s) `corner`, cue "if"

> If t A is zero, d tau is zero too, and so is x A: the only solution is the origin itself. No time distance reaches the other events at the same time, so we leave this case out; the space distance will cover them. And since a

![Slide 2.05, The Galilean metric, at 20:38](slide_2_05_galilean_metric/04_corner.png)

### [20:38](https://www.youtube.com/watch?v=_al6HVy9toc&t=1238s) `positive`, cue "distance is positive"

> distance is positive, d tau is the absolute value of t A.

![Slide 2.05, The Galilean metric, at 20:46](slide_2_05_galilean_metric/05_positive.png)

### [20:47](https://www.youtube.com/watch?v=_al6HVy9toc&t=1247s) `time_rule`, cue "so the time distance"

> So the time distance from the origin is the absolute value of t A, as long as t A is not zero.

![Slide 2.05, The Galilean metric, at 20:55](slide_2_05_galilean_metric/06_time_rule.png)

### [20:55](https://www.youtube.com/watch?v=_al6HVy9toc&t=1255s) `time_lines`, cue "all the events"

> All the events one hour away fill the lines t equals plus minus one, two

![Slide 2.05, The Galilean metric, at 21:02](slide_2_05_galilean_metric/07_time_lines.png)

### [21:02](https://www.youtube.com/watch?v=_al6HVy9toc&t=1262s) `time_line_2`, cue "hours the lines"

> hours, the lines t equals plus minus two, three

![Slide 2.05, The Galilean metric, at 21:08](slide_2_05_galilean_metric/08_time_line_2.png)

### [21:08](https://www.youtube.com/watch?v=_al6HVy9toc&t=1268s) `time_line_3`, cue "hours the lines"

> hours, the lines t equals plus minus three,

![Slide 2.05, The Galilean metric, at 21:13](slide_2_05_galilean_metric/09_time_line_3.png)

### [21:13](https://www.youtube.com/watch?v=_al6HVy9toc&t=1273s) `time_line_4`, cue "and so on"

> and so on.

![Slide 2.05, The Galilean metric, at 21:15](slide_2_05_galilean_metric/10_time_line_4.png)

### [21:15](https://www.youtube.com/watch?v=_al6HVy9toc&t=1275s) `space_heading`, cue "now space distance"

> Now, space distance.

![Slide 2.05, The Galilean metric, at 21:17](slide_2_05_galilean_metric/11_space_heading.png)

### [21:17](https://www.youtube.com/watch?v=_al6HVy9toc&t=1277s) `space_equation`, cue "again in its own"

> Again in its own grid, the vector sigma of B is zero, d sigma.

![Slide 2.05, The Galilean metric, at 21:27](slide_2_05_galilean_metric/12_space_equation.png)

### [21:27](https://www.youtube.com/watch?v=_al6HVy9toc&t=1287s) `space_solution`, cue "solve again"

> Solve again: t A is zero, and x A is d sigma.

![Slide 2.05, The Galilean metric, at 21:35](slide_2_05_galilean_metric/13_space_solution.png)

### [21:35](https://www.youtube.com/watch?v=_al6HVy9toc&t=1295s) `space_rule`, cue "so the space distance"

> So the space distance from the origin is the absolute value of x A, but only when t A is zero.

![Slide 2.05, The Galilean metric, at 21:44](slide_2_05_galilean_metric/14_space_rule.png)

### [21:44](https://www.youtube.com/watch?v=_al6HVy9toc&t=1304s) `space_dots`, cue "this gives"

> This gives only two events for d sigma one: one and minus one kilometer, on the line t equals zero. For d sigma two, two

![Slide 2.05, The Galilean metric, at 21:55](slide_2_05_galilean_metric/15_space_dots.png)

### [21:55](https://www.youtube.com/watch?v=_al6HVy9toc&t=1315s) `space_dot_2`, cue "events as well"

> events as well: two and minus two kilometers.

![Slide 2.05, The Galilean metric, at 21:59](slide_2_05_galilean_metric/16_space_dot_2.png)

### [22:00](https://www.youtube.com/watch?v=_al6HVy9toc&t=1320s) `space_dot_3`, cue "for d sigma"

> For d sigma three, three and minus three kilometers,

![Slide 2.05, The Galilean metric, at 22:04](slide_2_05_galilean_metric/17_space_dot_3.png)

### [22:04](https://www.youtube.com/watch?v=_al6HVy9toc&t=1324s) `space_dot_4`, cue "and so on"

> and so on.

![Slide 2.05, The Galilean metric, at 22:06](slide_2_05_galilean_metric/18_space_dot_4.png)

### [22:06](https://www.youtube.com/watch?v=_al6HVy9toc&t=1326s) `summary`, cue "at this point"

> At this point, we can drop the A's from the metric: t A becomes t, and x A becomes x. In short: d tau is the absolute value of delta t, when delta t is not zero, and d sigma is the absolute value of delta x, when delta t is zero.

![Slide 2.05, The Galilean metric, at 22:33](slide_2_05_galilean_metric/19_summary.png)

### [22:33](https://www.youtube.com/watch?v=_al6HVy9toc&t=1353s) `metric`, cue "the picture shows"

> The picture shows the Galilean metric: a measuring device for every observer, the same everywhere in spacetime.

![Slide 2.05, The Galilean metric, at 22:43](slide_2_05_galilean_metric/20_metric.png)

### [22:43](https://www.youtube.com/watch?v=_al6HVy9toc&t=1363s) `points`, cue "so it can be centered"

> So it can be centered on any event: the crosshair marks its center.

![Slide 2.05, The Galilean metric, at 22:50](slide_2_05_galilean_metric/21_points.png)

### [22:50](https://www.youtube.com/watch?v=_al6HVy9toc&t=1370s) `measure`, cue "let's measure"

> Let's measure this path: P, Q, R, S, and back to P.

![Slide 2.05, The Galilean metric, at 22:57](slide_2_05_galilean_metric/22_measure.png)

### [22:57](https://www.youtube.com/watch?v=_al6HVy9toc&t=1377s) `first_segment`, cue "the first segment"

> The first segment, from P to Q: Q is two kilometers away, but three hours later. The metric measures time: three hours.

![Slide 2.05, The Galilean metric, at 23:12](slide_2_05_galilean_metric/23_first_segment.png)

### [23:12](https://www.youtube.com/watch?v=_al6HVy9toc&t=1392s) `second_segment`, cue "the second segment"

> The second segment stays at one time: it measures space, three kilometers.

![Slide 2.05, The Galilean metric, at 23:18](slide_2_05_galilean_metric/24_second_segment.png)

### [23:18](https://www.youtube.com/watch?v=_al6HVy9toc&t=1398s) `third_segment`, cue "the third segment"

> The third segment goes one hour back in time: one hour. And

![Slide 2.05, The Galilean metric, at 23:24](slide_2_05_galilean_metric/25_third_segment.png)

### [23:24](https://www.youtube.com/watch?v=_al6HVy9toc&t=1404s) `last_segment`, cue "the last segment"

> the last segment, back to P: two hours.

![Slide 2.05, The Galilean metric, at 23:28](slide_2_05_galilean_metric/26_last_segment.png)

### [23:28](https://www.youtube.com/watch?v=_al6HVy9toc&t=1408s) `ending`, cue "so time is measured"

> So time is measured from the center of the metric to any event in the past or in the future, and space only to events at the same time.

![Slide 2.05, The Galilean metric, at 23:43](slide_2_05_galilean_metric/27_ending.png)

### [23:44](https://www.youtube.com/watch?v=_al6HVy9toc&t=1424s) `slides`, cue "the time formula"

> The time formula shows that events equidistant from the origin lie on a line parallel to the x axis. And the shear slides every event along such a line. This sheds a new light on the shear transformation: let's see it on the next slide.

![Slide 2.05, The Galilean metric, at 24:04](slide_2_05_galilean_metric/28_slides.png)

## Cite

Nicolas A. Blanc, *Discover Spacetime in 1+1 Dimensions: From Galileo to Einstein's gravity* (2026), slide 2.05, "The Galilean metric", video at 19:27. https://doi.org/10.5281/zenodo.24449073 Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Previous: [2.04 Spacetime velocity](slide_2_04_spacetime_velocity.md) · [All slides](README.md) · Next: [2.06 The Galilean transformation](slide_2_06_galilean_transformation_1.md)
