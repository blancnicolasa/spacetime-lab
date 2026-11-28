# 2.04 Spacetime velocity

*Discover Spacetime in 1+1 Dimensions*, by Nicolas A. Blanc. Chapter 2: Galilean spacetime. [Watch it from 16:12](https://www.youtube.com/watch?v=_al6HVy9toc&t=972s) (3:15). Its script: [`slide_2_04_spacetime_velocity.py`](../examples/slide_2_04_spacetime_velocity.py).

**Proper time, proper distance, and the spacetime velocity vector.**

Slide 2.03 showed that the Galilean transformation is a shear. This slide measures on an observer's own clock and ruler. For B, moving at 3 km/h, the shear first sets B upright, where its clock and ruler are the grid's: one hour later B is at the event E_tau, and E_sigma is one kilometer away at t = 0, reached from the origin O by the vectors tau and sigma, each 1 long, B's basis vectors; they give proper time and proper distance. Sheared back, E_tau slides along the line t = 1 to where A reads it, and tau looks longer, though it is still one hour on B's clock; it is tangent to B's worldline: it is called the spacetime velocity vector, slide 1.04's [1, dx/dt], its Delta t = 1 now explained, and every observer's is 1 long. Generalizing this into the metric is left to slide 2.05.

## On the slide

Headline, in turn:

- **Galilean transformation** — $\begin{bmatrix} t_B \\ x_B \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ -v_B & 1 \end{bmatrix} \begin{bmatrix} t_A \\ x_A \end{bmatrix}$
- ${\|\vec{\tau}\| = t_B = 1}$ h — ${\|\vec{\sigma}\| = x_B = 1}$ km
- ${\vec{\tau}} = \begin{bmatrix} \Delta t \\ \Delta x \end{bmatrix} = \begin{bmatrix} 1 \\ v_B \end{bmatrix}$
- **All observers move with velocity 1 in spacetime!**

Key points, in order:

- Proper time is written $\tau$, proper distance $\sigma$
- We shear until B stands upright
- One hour later on its clock, B is at $E_\tau$
- $\vec{\tau}$ goes from $O$ to $E_\tau$, straight up
- $E_\sigma$ is one kilometer away, at time zero
- $\vec{\sigma}$ goes from $O$ to $E_\sigma$
- The length of $\vec{\tau}$ is 1 h, of $\vec{\sigma}$ 1 km
- They are the basis vectors of B
- Together, they form its inertial frame of reference
- They give proper time and proper distance
- In the grid of A, $E_\tau$ is at 3 km and 1 h
- $\vec{\tau}$ looks longer, but is still 1 h for B
- $\vec{\tau}$ is tangent to the worldline of B
- $\vec{\tau}$ is called the spacetime velocity vector
- $\Delta t = 1$ is one hour on the clock of B
- The length of $\vec{\tau}$ is the proper time of B

## Beat by beat

Each section starts at a beat of the animation: its time in the video, the words spoken until the next beat, and the slide as it stands at the section's end.

### [16:12](https://www.youtube.com/watch?v=_al6HVy9toc&t=972s) `opening`

> Here, observer B moves at three kilometers per hour. Let's find what B measures, with its own clock and its own ruler. In spacetime,

![Slide 2.04, Spacetime velocity, at 16:26](slide_2_04_spacetime_velocity/00_opening.png)

### [16:27](https://www.youtube.com/watch?v=_al6HVy9toc&t=987s) `names`, cue "proper time the time"

> proper time, the time on the clock of B, is traditionally written tau. And for proper distance, the distance on its ruler, we'll write sigma.

![Slide 2.04, Spacetime velocity, at 16:39](slide_2_04_spacetime_velocity/01_names.png)

### [16:39](https://www.youtube.com/watch?v=_al6HVy9toc&t=999s) `shear`, cue "let's apply"

> Let's apply the shear, until B stands upright. Now the grid is the grid of B: B is at rest.

![Slide 2.04, Spacetime velocity, at 16:49](slide_2_04_spacetime_velocity/02_shear.png)

### [16:49](https://www.youtube.com/watch?v=_al6HVy9toc&t=1009s) `event_tau`, cue "first the clock"

> First, the clock. One hour later on its clock, B is at the event we call E tau: zero kilometers and one hour.

![Slide 2.04, Spacetime velocity, at 17:00](slide_2_04_spacetime_velocity/03_event_tau.png)

### [17:01](https://www.youtube.com/watch?v=_al6HVy9toc&t=1021s) `tau`, cue "draw the vector"

> Draw the vector tau, from the origin O to E tau, straight up.

![Slide 2.04, Spacetime velocity, at 17:07](slide_2_04_spacetime_velocity/04_tau.png)

### [17:07](https://www.youtube.com/watch?v=_al6HVy9toc&t=1027s) `event_sigma`, cue "now the ruler"

> Now the ruler. The event E sigma is one kilometer away, at time zero.

![Slide 2.04, Spacetime velocity, at 17:14](slide_2_04_spacetime_velocity/05_event_sigma.png)

### [17:15](https://www.youtube.com/watch?v=_al6HVy9toc&t=1035s) `sigma`, cue "draw the vector"

> Draw the vector sigma, from the origin to E sigma.

![Slide 2.04, Spacetime velocity, at 17:20](slide_2_04_spacetime_velocity/06_sigma.png)

### [17:20](https://www.youtube.com/watch?v=_al6HVy9toc&t=1040s) `norms`, cue "so the length"

> So the length of tau is one hour, and the length of sigma is one kilometer. They are the

![Slide 2.04, Spacetime velocity, at 17:28](slide_2_04_spacetime_velocity/07_norms.png)

### [17:28](https://www.youtube.com/watch?v=_al6HVy9toc&t=1048s) `frame`, cue "basis vectors"

> basis vectors of B:

![Slide 2.04, Spacetime velocity, at 17:30](slide_2_04_spacetime_velocity/08_frame.png)

### [17:30](https://www.youtube.com/watch?v=_al6HVy9toc&t=1050s) `frame_of_reference`, cue "together they form"

> together, they form its inertial frame of reference. They span its grid, the square one. They give

![Slide 2.04, Spacetime velocity, at 17:40](slide_2_04_spacetime_velocity/09_frame_of_reference.png)

### [17:40](https://www.youtube.com/watch?v=_al6HVy9toc&t=1060s) `proper`, cue "proper time"

> proper time, read on the clock of B, and proper distance, read on its ruler. Now let's

![Slide 2.04, Spacetime velocity, at 17:48](slide_2_04_spacetime_velocity/10_proper.png)

### [17:48](https://www.youtube.com/watch?v=_al6HVy9toc&t=1068s) `back`, cue "go back"

> go back to the point of view of A.

![Slide 2.04, Spacetime velocity, at 17:50](slide_2_04_spacetime_velocity/11_back.png)

### [17:51](https://www.youtube.com/watch?v=_al6HVy9toc&t=1071s) `a_reading`, cue "in the grid of"

> In the grid of A, E tau is at three kilometers and one hour: the shear slid it along the line t equals one.

![Slide 2.04, Spacetime velocity, at 18:01](slide_2_04_spacetime_velocity/12_a_reading.png)

### [18:01](https://www.youtube.com/watch?v=_al6HVy9toc&t=1081s) `longer`, cue "on the diagram"

> On the diagram, tau looks longer. But it is still one hour on the clock of B. And sigma has not moved.

![Slide 2.04, Spacetime velocity, at 18:11](slide_2_04_spacetime_velocity/13_longer.png)

### [18:11](https://www.youtube.com/watch?v=_al6HVy9toc&t=1091s) `tangent`, cue "it lies along"

> It lies along the worldline of B, tangent to it. Tau is

![Slide 2.04, Spacetime velocity, at 18:16](slide_2_04_spacetime_velocity/14_tangent.png)

### [18:16](https://www.youtube.com/watch?v=_al6HVy9toc&t=1096s) `velocity`, cue "called the spacetime"

> called the spacetime velocity vector of B. Its components are delta t, one, and delta x, v B. It is the

![Slide 2.04, Spacetime velocity, at 18:28](slide_2_04_spacetime_velocity/15_velocity.png)

### [18:28](https://www.youtube.com/watch?v=_al6HVy9toc&t=1108s) `why`, cue "vector we drew"

> vector we drew in the introduction, and now we know why delta t is one: it is the time basis vector of B, one hour on its own clock. And this holds for

![Slide 2.04, Spacetime velocity, at 18:41](slide_2_04_spacetime_velocity/16_why.png)

### [18:41](https://www.youtube.com/watch?v=_al6HVy9toc&t=1121s) `all`, cue "every observer"

> every observer: all observers move with velocity one in spacetime, whatever unit of time we choose.

![Slide 2.04, Spacetime velocity, at 18:49](slide_2_04_spacetime_velocity/17_all.png)

### [18:49](https://www.youtube.com/watch?v=_al6HVy9toc&t=1129s) `same`, cue "in this example"

> In this example, tau has different coordinates in A and in B, but it is the same vector. In B, it points purely in the time direction: it has no space component. So we can give a meaning to the length of tau, even in A: it is the proper time of B, going from O to E tau: one hour. While defining spacetime velocity, we implicitly touched a second core concept of spacetime: the metric, which we will develop next.

![Slide 2.04, Spacetime velocity, at 19:27](slide_2_04_spacetime_velocity/18_same.png)

## Cite

Nicolas A. Blanc, *Discover Spacetime in 1+1 Dimensions: From Galileo to Einstein's gravity* (2026), slide 2.04, "Spacetime velocity", video at 16:12. https://doi.org/10.5281/zenodo.24449073 Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Previous: [2.03b Interlude: Spacetime velocity and our first metric!](slide_2_03b_interlude.md) · [All slides](README.md) · Next: [2.05 The Galilean metric](slide_2_05_galilean_metric.md)
