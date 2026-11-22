"""Helpers for a static observer in a 1+1D Schwarzschild-like spacetime.

Distances and times are in units of the Schwarzschild radius,
r_s = 2GM/c^2 = 1 (with G = c = 1, a mass M = 1/2), so the event horizon
sits at ``x = horizon_x`` (1.0 by default); in these units, the picture is
the same for any mass. The metric along a line of constant
Schwarzschild time reads

    ds^2 = g_00(x) dt^2 + g_11(x) dx^2,
    g_00(x) = 1 - horizon_x / x,      g_11(x) = -1 / g_00(x).

At any single coordinate x (with x > horizon_x, i.e. outside the horizon),
plugging x into the metric gives a local Minkowski-like tangent space: a
unit proper-time interval there corresponds to a coordinate-time step of
``1 / sqrt(g_00(x))``, and a unit proper-distance interval corresponds to a
coordinate-x step of ``sqrt(g_00(x))``. Treating that local metric as
constant over a small region -- rather than a single infinitesimal point --
is the "local flat" approximation these helpers are built for; see
``Observer.set_schwarzschild_transform`` for boosting an observer within
that local tetrad, and ``create_schwarzschild_transform`` for the underlying
matrix.

The reverse metric turns the question around: rather than the events a
given distance from an event, measured with the metric there, it gives the
events from which that event lies a given distance away, each measured with
its own metric. It is the series' own device, not a metric: its curves are
not hyperbolas, lopsided as the metric changes from one event to the next.
See ``reverse_time_offset``, ``reverse_distance_offset`` and
``reverse_metric_curves``.
"""

from __future__ import annotations

import math

from .geometry import METRIC_SPACE_COLOR, METRIC_TIME_COLOR, ParametricCurve


def schwarzschild_g00(x: float, horizon_x: float = 1.0) -> float:
    """Return the g_00 metric coefficient at coordinate x (0 at the horizon, -> 1 far away)."""
    return 1.0 - horizon_x / x


def local_metric_scale(x: float, horizon_x: float = 1.0) -> float:
    """Return sqrt(g_00(x)), the conversion factor between proper and coordinate units."""
    return math.sqrt(schwarzschild_g00(x, horizon_x))


def proper_time_tip(
    x0: float, t0: float, boost: float = 0.0, horizon_x: float = 1.0, d_tau: float = 1.0
) -> tuple[float, float]:
    """Return the coordinate-space tip of the proper-time vector of length d_tau at (x0, t0)."""
    scale = local_metric_scale(x0, horizon_x)
    return x0 + d_tau * math.sinh(boost) * scale, t0 + d_tau * math.cosh(boost) / scale


def proper_distance_tip(
    x0: float, t0: float, boost: float = 0.0, horizon_x: float = 1.0, d_tau: float = 1.0
) -> tuple[float, float]:
    """Return the coordinate-space tip of the proper-distance vector of length d_tau at (x0, t0)."""
    scale = local_metric_scale(x0, horizon_x)
    return x0 + d_tau * math.cosh(boost) * scale, t0 + d_tau * math.sinh(boost) / scale


def solve_hyperbola_intersection(
    timelike_x: float,
    timelike_t: float,
    timelike_scale: float,
    spacelike_x: float,
    spacelike_t: float,
    spacelike_scale: float,
    d_tau: float = 1.0,
) -> tuple[float, float]:
    """Return the intersection of a timelike and a spacelike hyperbola, both of radius d_tau.

    The timelike hyperbola is centered on (timelike_x, timelike_t) and the
    spacelike one on (spacelike_x, spacelike_t), each drawn with its own
    local metric scale (``local_metric_scale`` at its center) held fixed
    along the curve -- the "local flat" approximation -- so the intersection
    is found with a small 2x2 Newton iteration rather than in closed form.
    """
    x = (timelike_x + spacelike_x) / 2.0 + 0.3 * d_tau
    t = (timelike_t + spacelike_t) / 2.0 + 0.3 * d_tau
    d_tau_sq = d_tau * d_tau
    for _ in range(50):
        f1 = ((t - timelike_t) * timelike_scale) ** 2 - ((x - timelike_x) / timelike_scale) ** 2 - d_tau_sq
        f2 = ((x - spacelike_x) / spacelike_scale) ** 2 - ((t - spacelike_t) * spacelike_scale) ** 2 - d_tau_sq
        df1dx = -2.0 * (x - timelike_x) / timelike_scale**2
        df1dt = 2.0 * (t - timelike_t) * timelike_scale**2
        df2dx = 2.0 * (x - spacelike_x) / spacelike_scale**2
        df2dt = -2.0 * (t - spacelike_t) * spacelike_scale**2
        det = df1dx * df2dt - df1dt * df2dx
        dx = (-f1 * df2dt + f2 * df1dt) / det
        dt = (-df1dx * f2 + df2dx * f1) / det
        x += dx
        t += dt
        if abs(dx) < 1e-13 and abs(dt) < 1e-13:
            break
    return x, t


def reverse_time_offset(x: float, x0: float, d_tau: float = 1.0, horizon_x: float = 1.0) -> float:
    """Return the coordinate time between the event at x and an event at x0 lying ``d_tau`` of proper time from it, measured with the metric at x.

    The same before or after: the reverse metric's time curves, at x0, are
    t0 - this and t0 + this. Solves g_00(x) dt^2 - (x0 - x)^2 / g_00(x) = d_tau^2.
    """
    g = schwarzschild_g00(x, horizon_x)
    dx = x0 - x
    return math.sqrt((d_tau * d_tau + dx * dx / g) / g)


def reverse_distance_offset(dt: float, x0: float, side: float, d_sigma: float = 1.0, horizon_x: float = 1.0) -> float:
    """Return the x of the event from which an event at x0, ``dt`` of coordinate time away, lies ``d_sigma`` of proper distance away, measured with the metric at that event.

    ``side`` picks the event away from the horizon (1, x > x0) or toward it
    (-1, x < x0). Solves (x0 - x)^2 / g_00(x) - g_00(x) dt^2 = d_sigma^2 by
    bisection: away from the horizon, the left side grows with x; toward
    it, it grows without bound as x nears the horizon.
    """

    def excess(x: float) -> float:
        g = schwarzschild_g00(x, horizon_x)
        return (x0 - x) ** 2 / g - g * dt * dt - d_sigma * d_sigma

    if side > 0:
        low, high = x0, x0 + d_sigma
        while excess(high) < 0.0:
            high += d_sigma
    else:
        low, high = horizon_x + 1e-9 * (x0 - horizon_x), x0
    for _ in range(80):
        middle = (low + high) / 2
        # Inside, between the root and x0, the excess is negative.
        if (excess(middle) < 0.0) == (side > 0):
            low = middle
        else:
            high = middle
    return (low + high) / 2


def _bisect(function, low: float, high: float) -> float:
    """Return where ``function``, of opposite signs at ``low`` and ``high``, crosses 0."""
    low_sign = function(low) < 0.0
    for _ in range(80):
        middle = (low + high) / 2
        if (function(middle) < 0.0) == low_sign:
            low = middle
        else:
            high = middle
    return (low + high) / 2


def reverse_metric_curves(
    x0: float,
    distances,
    extent: float,
    horizon_x: float = 1.0,
    time_color=METRIC_TIME_COLOR,
    space_color=METRIC_SPACE_COLOR,
    steps: int = 160,
    fade: float = 0.2,
) -> list[ParametricCurve]:
    """Return the reverse metric of an event at x0, as curves relative to it, for an observer placed there.

    For each distance in ``distances``: its two time curves, the events that
    much proper time before and after, and its two space curves, the events
    that much proper distance away toward and away from the horizon, each
    measured with the metric at that event, not at x0. Each runs within
    ``extent`` of the event, in coordinate units, across and up, and
    outside the horizon, its ends fading over ``fade`` of its length, as
    the chapter's metrics do.
    """
    curves = []
    style = {"steps": steps, "fade_start": fade, "fade_end": fade}
    inner = max(-extent, horizon_x - x0 + 1e-3 * (x0 - horizon_x))
    for distance in distances:
        # The time curves, along x: where they leave the extent, up and
        # across, on each side.
        def height(u, distance=distance):
            return reverse_time_offset(x0 + u, x0, distance, horizon_x)

        if height(0.0) < extent:
            low = _bisect(lambda u: height(u) - extent, inner, 0.0) if height(inner) > extent else inner
            high = _bisect(lambda u: height(u) - extent, 0.0, extent) if height(extent) > extent else extent
            for sign in (1.0, -1.0):
                curves.append(ParametricCurve(
                    lambda u, sign=sign, height=height: (u, sign * height(u)), low, high, color=time_color, **style,
                ))
        # The space curves, along t: where they leave the extent, across.
        for side in (1.0, -1.0):
            def across(dt, side=side, distance=distance):
                return reverse_distance_offset(dt, x0, side, distance, horizon_x) - x0

            if abs(across(0.0)) >= extent:
                continue
            top = _bisect(lambda dt: abs(across(dt)) - extent, 0.0, extent) if abs(across(extent)) > extent else extent
            curves.append(ParametricCurve(
                lambda dt, across=across: (across(dt), dt), -top, top, color=space_color, **style,
            ))
    return curves
