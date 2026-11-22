import sys

import pytest

from spacetime_lab import FADE_SECONDS, Keyframes, ease_in_out, fade_in, fade_out, flash, smoothstep
from spacetime_lab.animation import video_frame, video_frame_rate


def test_video_frame_rate_defaults_to_a_10_fps_draft(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["example.py"])
    assert video_frame_rate() == 10


def test_video_frame_rate_takes_fps_from_the_command_line(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["example.py", "--fps", "30"])
    assert video_frame_rate() == 30


def test_video_keeps_every_third_frame_at_a_third_of_the_rate():
    kept = {frame: video_frame(frame, 30, 10) for frame in range(7)}
    assert kept == {0: 0, 1: None, 2: None, 3: 1, 4: None, 5: None, 6: 2}


def test_video_at_the_animation_rate_keeps_every_frame():
    assert [video_frame(frame, 30, 30) for frame in range(4)] == [0, 1, 2, 3]


def test_holds_and_moves():
    curve = Keyframes(0.0).hold(1.0).to(78.0, 6.0).hold(2.0)
    assert curve.duration == 9.0
    assert curve.at(0.5) == 0.0
    assert curve.at(1.0) == 0.0
    assert curve.at(4.0) == pytest.approx(39.0)
    assert curve.at(7.0) == pytest.approx(78.0)
    assert curve.at(8.0) == pytest.approx(78.0)


def test_clamps_outside_its_duration():
    curve = Keyframes(1.0).to(3.0, 2.0)
    assert curve.at(-5.0) == 1.0
    assert curve.at(50.0) == 3.0


def test_interpolates_tuples_component_wise():
    path = Keyframes((0.0, 0.0)).to((2.0, 4.0), 2.0)
    assert path.at(1.0) == pytest.approx((1.0, 2.0))


def test_zero_length_move_jumps_to_the_new_value():
    curve = Keyframes(0.0).hold(1.0).to(5.0, 0.0).hold(1.0)
    assert curve.at(1.0) == 5.0
    assert curve.at(1.5) == 5.0


def test_eased_move_keeps_its_ends_and_paces_the_middle():
    curve = Keyframes(0.0).hold(1.0).to(10.0, 2.0, ease=smoothstep)
    assert curve.at(1.0) == 0.0
    assert curve.at(1.5) == pytest.approx(10.0 * smoothstep(0.25))
    assert curve.at(2.0) == pytest.approx(5.0)
    assert curve.at(3.0) == 10.0


def test_smoothstep_starts_and_ends_at_rest():
    assert smoothstep(0.0) == 0.0
    assert smoothstep(1.0) == 1.0
    assert smoothstep(0.01) < 0.01
    assert smoothstep(0.99) > 0.99


def test_ease_in_out_keeps_its_ends_and_middle():
    ease = ease_in_out(3.0)
    assert ease(0.0) == 0.0
    assert ease(0.5) == 0.5
    assert ease(1.0) == 1.0


def test_ease_in_out_lingers_longer_as_power_grows():
    assert ease_in_out(1.0)(0.1) == pytest.approx(0.1)
    assert ease_in_out(3.0)(0.1) < ease_in_out(2.0)(0.1) < smoothstep(0.1)


def test_ease_in_out_rejects_powers_below_one():
    with pytest.raises(ValueError):
        ease_in_out(0.5)


def test_rejects_negative_durations():
    with pytest.raises(ValueError):
        Keyframes(0.0).hold(-1.0)


def test_fade_in_and_out_take_the_standard_half_second():
    rise, fall = fade_in(2.0), fade_out(2.0)
    assert (rise.at(2.0), rise.at(2.25), rise.at(2.5)) == (0.0, pytest.approx(0.5), 1.0)
    assert (fall.at(2.0), fall.at(2.25), fall.at(2.5)) == (1.0, pytest.approx(0.5), 0.0)
    assert FADE_SECONDS == 0.5


def test_flash_blinks_then_stays_shown():
    track = flash(1.0, count=3, flash_seconds=0.5)
    assert track.at(1.0) == 0.0
    assert track.at(1.25) == 1.0  # first flash on
    assert track.at(1.5) == 0.0  # and off again
    assert track.at(2.25) == 1.0  # the last flash stays on
    assert track.at(10.0) == 1.0
