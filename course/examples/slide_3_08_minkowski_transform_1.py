"""Slide 3.08: the Galilean shear and the Lorentz transformation side by side.

Slide 2.06 swung Galilean spacetime and found its distances kept. This
slide swings Minkowski spacetime beside it, on the same timeline, with the
same three observers -- A at rest, B at a steady speed, a third
accelerating -- and the same two separations. On the left, the Galilean
shear slides events along horizontal lines; on the right, the Lorentz
transformation slides them along hyperbolas, which keep their Minkowski
distance from the origin as the horizontal lines keep their Galilean one.
There, the red and blue separations change length on screen, and the red one
tilts, yet their Minkowski distances stay the same, their ends sliding along
hyperbolas: each transformation keeps its own metric.

Chapter 3, slide 8 of the video. The slide reuses two animations as they
are, ``galilean_transform_1`` on the left and ``minkowski_transform_1`` on
the right, both driven by their own ``build_scene`` and ``update_scene`` on
one timeline -- the Galilean one, which the Minkowski animation follows --
so their observers fade in together and their frames swing together. The
navy band holds the title, "Galilean and Lorentz", and the chapters,
Minkowski spacetime current; below it the two panels, each clipped to its
own square, and a caption under each, naming its transformation. Two
diagrams leave no room for key points: the captions carry the message.

Each time the narration turns to one side, "on the left" or "on the
right", that panel is lifted, a little larger over a soft shadow (see
``discover_spacetime.slides.lifted_panel``), until the narration turns to the
other side or speaks of both again. The red segment's comparison, which
switches sides within a sentence, is one left phase and one right phase,
both panels level again for its conclusion.
"""

from __future__ import annotations

from pathlib import Path

import galilean_transform_1 as galilean
import minkowski_transform_1 as minkowski

from spacetime_lab import FADE_SECONDS, AnimationRenderer
from spacetime_lab.geometry import DARK_GREY, Label
from spacetime_lab.narration import beat
from discover_spacetime.slides import BAND_HEIGHT, SLIDE_BACKGROUND, SLIDE_WIDTH, chapter_band, focus_lift, lifted_panel

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = 30
# Both animations share one timeline.
assert galilean.FRAME_COUNT == minkowski.FRAME_COUNT and galilean.FRAME_RATE == minkowski.FRAME_RATE == FRAME_RATE
FRAME_COUNT = galilean.FRAME_COUNT

CHAPTER = 3
TITLE = "Galilean and Lorentz"

# The two square panels side by side below the band, with a caption under
# each, in pixels.
PANEL_SIZE = 840
PANEL_TOP = BAND_HEIGHT + 30
PANEL_GAP = 60
LEFT_PANEL_X = (SLIDE_WIDTH - 2 * PANEL_SIZE - PANEL_GAP) // 2
RIGHT_PANEL_X = LEFT_PANEL_X + PANEL_SIZE + PANEL_GAP
CAPTION_SIZE = 30
# How far each caption sits below its panel, clear of the panel lifted.
CAPTION_GAP = 35

# The panel the narration turns to is lifted: each focus beat, on its cue;
# without narration, spread between the animation's beats. The beats are
# named focus_*, apart from the animations' own.
INTRO_LEFT = beat("focus_intro_left", galilean.A_START + FADE_SECONDS)
INTRO_RIGHT = beat("focus_intro_right", (galilean.A_START + FADE_SECONDS + galilean.B_START) / 2)
DOTS_RIGHT = beat("focus_dots_right", (galilean.TANGENT_START + galilean.SWINGS_START) / 2)
SLIDE_LEFT = beat("focus_slide_left", galilean.SWINGS_START + 1.0)
SLIDE_RIGHT = beat("focus_slide_right", galilean.SLIDE_POINT_START)
RED_LEFT = beat("focus_red_left", galilean.SPATIAL_SWINGS_START + 1.0)
RED_RIGHT = beat("focus_red_right", galilean.SPATIAL_SWINGS_START + 3.0)
RED_BOTH = beat("focus_red_both", galilean.SPATIAL_SWINGS_START + 5.0)
# When each panel is in focus, the Galilean one's and the Minkowski one's.
LEFT_FOCUS = [(INTRO_LEFT, INTRO_RIGHT), (SLIDE_LEFT, SLIDE_RIGHT), (RED_LEFT, RED_RIGHT)]
RIGHT_FOCUS = [(INTRO_RIGHT, galilean.B_START), (DOTS_RIGHT, galilean.SWINGS_START), (SLIDE_RIGHT, galilean.SPATIAL_START), (RED_RIGHT, RED_BOTH)]


def captions() -> list[Label]:
    """Return a caption under each panel, naming its transformation."""
    caption_t = PANEL_TOP + PANEL_SIZE + CAPTION_GAP
    return [
        Label(LEFT_PANEL_X, caption_t, "Galilean spacetime: a shear", text_size=CAPTION_SIZE, color=DARK_GREY),
        Label(RIGHT_PANEL_X, caption_t, "Minkowski spacetime: the Lorentz transformation", text_size=CAPTION_SIZE, color=DARK_GREY),
    ]


# The narration's script; each "." marks a pause, and [brackets] mark the cues:
#
#   .
#   Let's compare the two spacetimes, side by side:
#   Galilean [on the left], Minkowski [on the right].
#   .
#   [On both sides], the same observers:
#   A at rest, and B moving at a steady speed.
#   .
#   And [a third one], in green, who accelerates.
#   [The same argument] as in Galilean spacetime holds:
#   the Lorentz transformation relates inertial observers only,
#   but nothing prevents us from drawing an accelerated one in their diagrams.
#   At all times, it has a spacetime velocity, tangent to its worldline.
#   [On the right, its dots] are not clock ticks:
#   they only mark events, so we can follow them.
#   .
#   [Now let's swing] both diagrams, back and forth,
#   with the metric centered on the origin.
#   [On the left, events] slide along its horizontal lines,
#   so they keep their distance from the origin.
#   .
#   [On the right, they] slide along its hyperbolas,
#   which play the same role.
#   .
#   [Now, in red], a space distance, two.
#   As on the previous slide,
#   we center the metric on its first event.
#   .
#   [Let's swing again].
#   [On the left, the red] segment keeps its length,
#   [but not on the right]: it stretches and tilts.
#   [Yet its other end] never leaves the metric at two:
#   the second red dot on the left,
#   the second red hyperbola on the right.
#   .
#   [And in blue], a time distance, two as well.
#   The metric moves to its first event.
#   .
#   [Let's swing once more].
#   Again, the other end slides along the metric:
#   the blue distance stays two.
#   .
#   [So each transformation] keeps its own metric:
#   the Lorentz transformation keeps time and space distances,
#   like the Galilean one, but in its own way.
#   .
#   Up to now, all observers agreed on the time of every event.
#   That is no longer the case.
#   And this is where the adventure truly begins.
#   .
#
# The narration's cues: for each of the shared timeline's beats, the phrase
# at whose first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``); the beats are ``galilean_transform_1``'s, which
# ``minkowski_transform_1`` follows. They avoid the observers' names, such as
# "B", often heard as "p", and "shear", which the transcription may hear as
# "sheer".
CUES = {
    "focus_intro_left": "on the left",
    "focus_intro_right": "on the right",
    "b": "on both sides",
    "accelerated": "third one",
    "tangent": "the same argument",
    "focus_dots_right": "on the right its dots",
    "swings": "now let's swing",
    "focus_slide_left": "on the left events",
    "focus_slide_right": "on the right they",
    "spatial": "now in red",
    "spatial_swings": "let's swing again",
    "focus_red_left": "on the left the red",
    "focus_red_right": "but not on the right",
    "focus_red_both": "yet its other end",
    "temporal": "and in blue",
    "temporal_swings": "let's swing once more",
    "ending": "so each transformation",
}


def main() -> None:
    with AnimationRenderer(
        ANIMATION_NAME,
        title="Galilean and Lorentz",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        # Each panel shows its animation's own view.
        diagrams = [
            animation.add_diagram(
                x_range=galilean.X_RANGE, t_range=galilean.T_RANGE,
                pos=(LEFT_PANEL_X, PANEL_TOP), size=(PANEL_SIZE, PANEL_SIZE),
            ),
            animation.add_diagram(
                x_range=minkowski.X_RANGE, t_range=minkowski.T_RANGE,
                pos=(RIGHT_PANEL_X, PANEL_TOP), size=(PANEL_SIZE, PANEL_SIZE),
            ),
        ]
        galilean_scene = galilean.build_scene()
        minkowski_scene = minkowski.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)
        labels = band_labels + captions()

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            shadows = []
            for diagram, left, focus in zip(diagrams, (LEFT_PANEL_X, RIGHT_PANEL_X), (LEFT_FOCUS, RIGHT_FOCUS)):
                pos, size, shadow = lifted_panel((left, PANEL_TOP), (PANEL_SIZE, PANEL_SIZE), focus_lift(focus, seconds))
                diagram.set_frame(pos, size)
                shadows += shadow
            animation.render(
                galilean.update_scene(galilean_scene, seconds),
                minkowski.update_scene(minkowski_scene, seconds),
                slide_labels=labels,
                slide_shapes=band_shapes + shadows,
            )


if __name__ == "__main__":
    main()
