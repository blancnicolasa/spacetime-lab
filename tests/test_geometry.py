import pytest

from spacetime_lab import ParametricCurve, label_position, label_width
from spacetime_lab.geometry import with_opacity


def test_with_opacity_makes_rgb_opaque_rgba():
    assert with_opacity([10, 20, 30], 1.0) == [10, 20, 30, 255]
    assert with_opacity([10, 20, 30], 0.5) == [10, 20, 30, 127.5]


def test_with_opacity_scales_an_existing_alpha():
    assert with_opacity([10, 20, 30, 100], 0.5) == [10, 20, 30, 50]


def test_curve_points_include_both_ends():
    curve = ParametricCurve(lambda p: (p, 2 * p), p_min=0.0, p_max=1.0, steps=10)
    points = curve.points()
    assert len(points) == 11
    assert points[0] == [0.0, 0.0]
    assert points[-1] == [1.0, 2.0]


def test_curve_ends_exactly_at_p_max_despite_rounding():
    curve = ParametricCurve(lambda p: (p, 0.0), p_min=0.0, p_max=0.3, steps=3)
    assert curve.points()[-1] == [0.3, 0.0]


def test_empty_curve_has_no_points():
    curve = ParametricCurve(lambda p: (p, p), p_min=0.5, p_max=0.5)
    assert curve.points() == []


def test_curve_without_fades_is_opaque_everywhere():
    curve = ParametricCurve(lambda p: (p, 0.0), p_min=0.0, p_max=1.0, steps=10)
    assert curve.fade_factors(curve.points()) == [1.0] * 11


def test_fades_follow_length_along_the_curve():
    curve = ParametricCurve(lambda p: (p, 0.0), p_min=0.0, p_max=1.0, steps=10, fade_start=0.2, fade_end=0.4)
    factors = curve.fade_factors(curve.points())
    assert factors[0] == 0.0 and factors[-1] == 0.0
    assert factors[1] == pytest.approx(0.5)  # halfway through the first 20%
    assert factors[2:7] == [1.0] * 5
    assert factors[8] == pytest.approx(0.5)  # halfway through the last 40%


def test_rejects_fades_covering_more_than_the_curve():
    with pytest.raises(ValueError):
        ParametricCurve(lambda p: (p, p), p_min=0.0, p_max=1.0, fade_start=0.6, fade_end=0.6)


def test_rejects_fewer_than_one_step():
    with pytest.raises(ValueError):
        ParametricCurve(lambda p: (p, p), p_min=0.0, p_max=1.0, steps=0)


def test_label_position_puts_the_text_on_the_requested_side():
    # A label's position is its top-left corner: to the right and below, the
    # anchor is just the offset point; to the left and above, it is shifted
    # by the text's width and height.
    assert label_position(0.0, 0.0, 1.0, 0.0, "abc", 1.0) == (1.0, 0.0)
    x, t = label_position(0.0, 0.0, -1.0, 0.0, "abc", 1.0)
    assert (x, t) == (pytest.approx(-1.0 - label_width("abc")), 0.0)
    assert label_position(0.0, 0.0, 0.0, 1.0, "abc", 1.0) == (0.0, pytest.approx(1.0 + 0.3))


def test_label_position_keeps_the_label_inside_the_view():
    x, t = label_position(4.9, 7.9, 1.0, 1.0, "abcdef", 1.0, x_range=(-5.0, 5.0), t_range=(-3.0, 8.0))
    assert x + label_width("abcdef") <= 5.0
    assert t <= 8.0
