"""Display the Lorentz transformation and the Minkowski metric.

In the coordinate convention used here, begin with the double-shear
coefficient ``tan(alpha)``. After adding the scale factor

    gamma = 1/sqrt(1 - tan(alpha)^2),

the Lorentzian transformation is

    x' = gamma*(x - tan(alpha)*t)
    t' = gamma*(t - tan(alpha)*x)

In matrix form:

    [x']   [gamma,          -gamma*tan(alpha)] [x]
    [t'] = [-gamma*tan(alpha), gamma]          [t].

This is the double-shear transformation coupled with a scaling. It is
reversible when ``abs(tan(alpha)) < 1``.

The same Lorentzian matrix can also be understood as a hyperbolic-rotation
matrix. Introduce the rapidity ``eta``, also called the hyperbolic angle, by

    tan(alpha) = tanh(eta).

Since

    1/sqrt(1 - tanh(eta)^2) = cosh(eta)

and

    cosh(eta)*tanh(eta) = sinh(eta),

the scaled double shear becomes the hyperbolic transformation

    [[cosh(eta), -sinh(eta)],
     [-sinh(eta), cosh(eta)]].

In summary, the two parameters describe the same coefficient:

    tan(alpha) = tanh(eta).

The scaling changes the double shear into a reversible transformation that
preserves the Minkowski metric:

    t'^2 - x'^2 = t^2 - x^2.

The metric is represented by two families of hyperbolas. For a non-zero
proper spatial distance ``dS``, the red spatial family is

    dx^2 - dt^2 = dS^2

For a non-zero proper temporal distance ``dT``, the blue temporal family is

    dt^2 - dx^2 = dT^2.

The lightlike separations lie on the two light rays

    dt^2 - dx^2 = 0,

which form the light cone. Minkowski spacetime is therefore divided into
three regions:

* the red spacelike region, outside the light cone, where ``dx^2 - dt^2 > 0``;
* the blue timelike region, inside the light cone, where ``dt^2 - dx^2 > 0``;
* the lightlike boundary, on the light cone, where ``dt^2 - dx^2 = 0``.

This can be compared with the Galilean metric. Horizontal lines represent
simultaneous events in the chosen reference frame in both spacetimes. The
difference lies in the metric: in Galilean spacetime, the spatial class
collapses to the line ``dt = 0``; in Minkowski spacetime, the lightlike
boundaries form a V-shaped light cone, and the metric level sets are
hyperbolas. The spatial region is therefore unsqueezed into the whole red
region outside the cone, while the blue region inside the cone contains the
timelike separations.

The animation displays these hyperbolas in the fixed rest-frame grid. It then
shows a blue observer whose time axis and ticks are transformed by the
Lorentz transformation. To maintain the same parameterization as the
double-shear animation, the ordinary angle ``alpha`` follows

    alpha: 0 -> +pi/5 -> -pi/5 -> 0.

At each frame, this angle is converted to the rapidity

    eta = atanh(tan(alpha)),

and the hyperbolic transformation is evaluated using ``eta``. Since
``abs(alpha) <= pi/5``, the corresponding value satisfies ``abs(tan(alpha)) < 1``
and the Lorentz transformation remains reversible.

Unlike the double-shear animation, the observer's ticks remain on the
corresponding hyperbolas. This demonstrates that the Lorentz transformation
preserves the Minkowski metric.


##############################################################################
#
# Derive the Lorentz factor from the requirement that the scaled double shear
#
#############################################################################
The Lorentz factor is derived by requiring the scaled double shear to be
reversible when ``alpha`` changes to ``-alpha``. The opposite-parameter
double shear is

    D(-alpha) = [[1, tan(alpha)], [tan(alpha), 1]],

and their product is

    D(alpha)D(-alpha) = (1 - tan(alpha)^2)I.

Therefore, we require

    gamma^2*(1 - tan(alpha)^2) = 1.

This gives

    gamma = 1/sqrt(1 - tan(alpha)^2).

Using ``tan(alpha) = tanh(eta)``, this is ``gamma = cosh(eta)``. The unscaled
double shear loses invertibility when ``abs(tan(alpha)) = 1``, whereas the
scaling factor makes the transformation reversible for
``abs(tan(alpha)) < 1``.


##############################################################################
#
# Derive the metric from the two special classes of separation
#
##############################################################################
The metric can be derived by constructing the same two families of events as
in the Galilean case. For a spatial separation, set

    x' = dS,    t' = 0.

The condition ``t' = 0`` gives ``t = tan(alpha)*x``. Substituting this into the
equation for ``x'`` gives

    dS = gamma*(x - tan(alpha)^2*x)
       = x/gamma.

Therefore,

    x = gamma*dS
    t = gamma*tan(alpha)*dS,

and hence

    x^2 - t^2
      = gamma^2*dS^2*(1 - tan(alpha)^2)
      = dS^2.

The spatially separated events therefore lie on the hyperbola

    dx^2 - dt^2 = dS^2.

For a temporal separation, set

    x' = 0,      t' = dT.

The condition ``x' = 0`` gives ``x = tan(alpha)*t``. Substituting this into the
equation for ``t'`` gives

    dT = gamma*(t - tan(alpha)^2*t)
       = t/gamma.

Therefore,

    t = gamma*dT
    x = gamma*tan(alpha)*dT,

and hence

    t^2 - x^2
      = gamma^2*dT^2*(1 - tan(alpha)^2)
      = dT^2.

The temporally separated events therefore lie on the hyperbola

    dt^2 - dx^2 = dT^2.

The two constructions give the same quadratic expression with opposite
signs. In unified form, the Minkowski metric is

    ds^2 = dx^2 - dt^2,

with ``ds^2 = dS^2`` for spatial separations and
``ds^2 = -dT^2`` for temporal separations. Here one event has been translated
to the origin, so ``dx`` and ``dt`` are the coordinate differences between
the two events.
"""

from __future__ import annotations

import math
from pathlib import Path

from spacetime_lab import (
    FADE_SECONDS,
    AnimationRenderer,
    Keyframes,
    Observer,
    ParametricCurve,
    fade_in,
    frame_count,
    rapidity_from_angle,
    rest_frame_observer,
)
from spacetime_lab.geometry import BLUE, RED, spacelike_hyperbolas, timelike_hyperbolas
from spacetime_lab.narration import beat, ending

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30

# The view spans -VIEW_EXTENT..VIEW_EXTENT on both axes.
VIEW_EXTENT = 5.0
VIEW_RANGE = (-VIEW_EXTENT, VIEW_EXTENT)
# The view, for this animation and for any slide showing it.
X_RANGE = VIEW_RANGE
T_RANGE = VIEW_RANGE

# The observer's axes fade in first, then the metric -- the blue hyperbolas
# of time, the red ones of space, and the light cone between them -- and
# after a moment the observer starts to move.
#
# Narrated (see ``spacetime_lab.narration``), each beat starts on its cue,
# but never before the step before it ends; and the animation ends a moment
# after the voice. Without narration, the metric appears at once, as before.
AXES_START = 0.0
METRIC_START = AXES_START + FADE_SECONDS + 0.5
TIME_CURVES_START = beat("time_curves", METRIC_START, earliest=AXES_START + FADE_SECONDS)
SPACE_CURVES_START = beat("space_curves", METRIC_START, earliest=TIME_CURVES_START)
CONE_START = beat("cone", METRIC_START, earliest=SPACE_CURVES_START)
SWING_START = beat("swing", METRIC_START + FADE_SECONDS + 1.0, earliest=CONE_START + FADE_SECONDS)
INITIAL_HOLD_SECONDS = SWING_START
LEG_SECONDS = 3.0
ALPHA_MAX = math.pi / 5
# In seconds: 0 -> +ALPHA_MAX -> -ALPHA_MAX -> 0 in three equal legs.
ALPHA = (
    Keyframes(0.0).hold(INITIAL_HOLD_SECONDS)
    .to(ALPHA_MAX, LEG_SECONDS)
    .to(-ALPHA_MAX, LEG_SECONDS)
    .to(0.0, LEG_SECONDS)
)
SWING_END = ALPHA.duration
END = ending(SWING_END, earliest=SWING_END)
FRAME_COUNT = frame_count(END, FRAME_RATE)


AXES_OPACITY = fade_in(AXES_START)
TIME_CURVES_OPACITY = fade_in(TIME_CURVES_START)
SPACE_CURVES_OPACITY = fade_in(SPACE_CURVES_START)
CONE_OPACITY = fade_in(CONE_START)


def metric_hyperbolas() -> list[ParametricCurve]:
    """Return the red spatial and blue temporal hyperbola families, each ending at the view's border."""
    style = {"steps": 200, "view_extent": VIEW_EXTENT}
    return spacelike_hyperbolas(range(1, 5), **style) + timelike_hyperbolas(range(1, 5), **style)


def build_scene() -> tuple[Observer, Observer, Observer, list[ParametricCurve]]:
    """Build the scene; return the rest frame, the transformed observer, the light cone and the hyperbolas."""
    blue_observer = Observer(
        tag="blue_observer",
        show_time_axis=True,
        show_time_axis_ticks=True,
        time_axis_color=BLUE,
        show_spatial_axis=True,
        show_spatial_axis_ticks=True,
        spatial_axis_color=RED,
    )
    # Its own observer, so it fades in with the metric rather than with the
    # rest frame's grid.
    light_cone = Observer(tag="light_cone", show_light_cone=True)
    hyperbolas = metric_hyperbolas()
    rest_frame = rest_frame_observer(
        time_axis_name="t [yr]",
        spatial_axis_name="x [ly]",
        show_parametric_curves=True,
        parametric_curves=hyperbolas,
        sub_observers=[light_cone, blue_observer],
    )
    return rest_frame, blue_observer, light_cone, hyperbolas


def update_scene(scene: tuple, seconds: float) -> Observer:
    """Set the scene built by ``build_scene`` to its state at ``seconds``; return its root observer, to draw.

    Separate from ``main`` so other animations, such as a slide showing this
    one beside another, can drive the same scene.
    """
    rest_frame, blue_observer, light_cone, hyperbolas = scene
    blue_observer.opacity = AXES_OPACITY.at(seconds)
    light_cone.opacity = CONE_OPACITY.at(seconds)
    # The red hyperbolas of space come first in the list, the blue ones of
    # time after them (see ``metric_hyperbolas``).
    for index, curve in enumerate(hyperbolas):
        curve.opacity = (SPACE_CURVES_OPACITY if index < len(hyperbolas) // 2 else TIME_CURVES_OPACITY).at(seconds)
    # The animation varies the rapidity eta (hyperbolic angle), not the velocity directly.
    # The corresponding velocity is v = tanh(eta).
    blue_observer.set_hyperbolic_transform(rapidity_from_angle(ALPHA.at(seconds)))
    return rest_frame


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        x_range=X_RANGE,
        t_range=T_RANGE,
        title="Minkowski Metric",
        frame_rate=FRAME_RATE,
    ) as animation:
        scene = build_scene()

        for frame in range(FRAME_COUNT):
            animation.render(update_scene(scene, frame / FRAME_RATE))


if __name__ == "__main__":
    main()
