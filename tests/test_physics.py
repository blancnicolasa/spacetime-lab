import math

import pytest

from spacetime_lab import (
    reverse_distance_offset,
    reverse_metric_curves,
    reverse_time_offset,
    local_metric_scale,
    proper_distance_tip,
    proper_time_tip,
    rapidity_from_angle,
    schwarzschild_g00,
    solve_hyperbola_intersection,
)


def test_rapidity_from_angle():
    assert rapidity_from_angle(0.0) == 0.0
    # A worldline at speed v = tan(alpha) has rapidity atanh(v): v = tanh(eta).
    alpha = math.radians(30.0)
    assert math.tanh(rapidity_from_angle(alpha)) == pytest.approx(math.tan(alpha))
    assert rapidity_from_angle(-alpha) == pytest.approx(-rapidity_from_angle(alpha))


def test_schwarzschild_metric_vanishes_at_the_horizon_and_tends_to_one():
    assert schwarzschild_g00(1.0) == 0.0
    assert schwarzschild_g00(1e9) == pytest.approx(1.0)
    assert local_metric_scale(4.0) == pytest.approx(math.sqrt(0.75))


@pytest.mark.parametrize("boost", [0.0, 0.4, -0.7])
def test_proper_time_and_distance_tips_have_unit_length(boost):
    x0, t0 = 3.0, 1.0
    scale = local_metric_scale(x0)
    for tip, sign in [(proper_time_tip(x0, t0, boost), 1.0), (proper_distance_tip(x0, t0, boost), -1.0)]:
        dx, dt = tip[0] - x0, tip[1] - t0
        # Local metric at x0: ds^2 = g00 dt^2 - dx^2 / g00 (+1 timelike, -1 spacelike).
        assert (scale * dt) ** 2 - (dx / scale) ** 2 == pytest.approx(sign)


@pytest.mark.parametrize("d_tau", [1.0, 0.5, 0.1])
def test_hyperbola_intersection_lies_on_both_hyperbolas(d_tau):
    timelike_x, timelike_t, timelike_scale = 2.5, 0.0, local_metric_scale(2.5)
    spacelike_x, spacelike_t, spacelike_scale = 2.0, 1.2, local_metric_scale(2.0)
    x, t = solve_hyperbola_intersection(
        timelike_x, timelike_t, timelike_scale, spacelike_x, spacelike_t, spacelike_scale, d_tau
    )
    timelike = ((t - timelike_t) * timelike_scale) ** 2 - ((x - timelike_x) / timelike_scale) ** 2
    spacelike = ((x - spacelike_x) / spacelike_scale) ** 2 - ((t - spacelike_t) * spacelike_scale) ** 2
    assert timelike == pytest.approx(d_tau**2)
    assert spacelike == pytest.approx(d_tau**2)


def _leg(start, end):
    """Return the proper length of the straight leg from ``start`` to ``end``, measured with the metric at ``start``."""
    g = 1.0 - 1.0 / start[0]
    dx, dt = end[0] - start[0], end[1] - start[1]
    return math.sqrt(abs(g * dt * dt - dx * dx / g))


@pytest.mark.parametrize("x", [1.5, 2.0, 4.0, 6.0])
def test_reverse_time_offset_measures_one_unit_from_the_starting_event(x):
    dt = reverse_time_offset(x, 4.0)
    assert _leg((x, 0.0), (4.0, dt)) == pytest.approx(1.0)


@pytest.mark.parametrize("side, dt", [(1.0, 0.0), (1.0, 0.7), (-1.0, 0.0), (-1.0, 0.7)])
def test_reverse_distance_offset_measures_one_unit_from_the_starting_event(side, dt):
    x = reverse_distance_offset(dt, 4.0, side, d_sigma=2.0)
    assert (x - 4.0) * side > 0.0 and x > 1.0
    assert _leg((x, 0.0), (4.0, dt)) == pytest.approx(2.0)


def test_reverse_metric_curves_stay_outside_the_horizon_and_within_extent():
    curves = reverse_metric_curves(2.0, [1, 2, 3], extent=2.5)
    # Curves that would start beyond the extent are left out.
    assert curves
    for curve in curves:
        for x, t in curve.points():
            assert 2.0 + x > 1.0
            assert abs(x) <= 2.5 + 1e-6 and abs(t) <= 2.5 + 1e-6
