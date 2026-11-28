"""Slide 4.04: parallel transport, building a free-falling worldline step by step.

Slide 4.02 closed on a question: observers move in straight lines, yet what
is straight in the Schwarzschild spacetime is not obvious. This slide
builds such a line, step by step, from the metric alone: an observer A,
with its basis vectors along time and space; B, one unit of proper time
along the time basis vector, and C, one unit of proper distance along the
space basis vector; copied upright, as on the grid, the basis vectors of
B and C miss each other: each event has its own metric, its tangent
space, and copied upright these do not fit together; one unit of proper
distance from B and one unit of proper time from C, each by its own
metric, meet at D, the corner that closes the figure, its sides not
parallel on the grid but each one unit; boosted, the space basis vector
of B reaches D, the gap closing, the time basis vector of C barely
turning, and both basis vectors of B tilt, toward the horizon. Each step
thus aligns three neighboring tangent spaces, at A, B and C, each a flat,
Minkowski-like spacetime. Repeated, the construction traces a worldline
that bends toward the horizon: free fall, exact with smaller steps. Carrying the basis
vectors without turning them is parallel transport. Naming the worldline
a geodesic waits for slide 4.05, which shows it has the most proper time.

Chapter 4, slide 4 of the video, in the series' standard layout (see
``discover_spacetime.slides.StandardLayout``): the navy band with the title,
"Parallel transport", and the chapters, Schwarzschild spacetime current;
on the left, ``schwarzschild_parallel_transport_1``, played on the
narration's beats; on the right, the headline, parallel transport,
Levi-Civita's paper cited at the slide's bottom, and below it
the key points of the narration, each appearing on its cue. A first draft,
to refine.
"""

from __future__ import annotations

from pathlib import Path

import schwarzschild_parallel_transport_1 as transport

from spacetime_lab import FADE_SECONDS, AnimationRenderer, frame_count
from discover_spacetime import references
from spacetime_lab.narration import beat, ending
from discover_spacetime.slides import SLIDE_BACKGROUND, StandardLayout, chapter_band, reference_footer

ANIMATION_NAME = Path(__file__).stem
FRAME_RATE = transport.FRAME_RATE

CHAPTER = 4
TITLE = "Parallel transport"

# The key points the narration makes after the animation's last beat, each
# on its cue; without narration, a moment after the beat before.
TRANSPORT_START = beat(
    "transport", transport.ENDING_START + transport.ENDING_SECONDS + 1.0, earliest=transport.ENDING_START + FADE_SECONDS
)
END = ending(max(transport.END, TRANSPORT_START + 6.0), earliest=max(transport.ENDING_START + transport.ENDING_SECONDS, TRANSPORT_START + FADE_SECONDS))
FRAME_COUNT = frame_count(END, FRAME_RATE)

# The headline: what parallel transport does.
HEADLINE = [(0.5, r"\textbf{Parallel transport$^{1}$}\\[15.6pt] Carry the basis vectors forward, without turning them")]

# The key points, each appearing on its beat.
POINTS = [
    (transport.OBSERVER_START, "Observer A, at rest: its metric and basis vectors"),
    (transport.EVENT_B_START, "B: the tip of the time basis vector"),
    (transport.EVENT_C_START, "C: the tip of the space basis vector"),
    (transport.UPRIGHT_START, "Copied upright, the tangent spaces do not fit"),
    (transport.EVENT_D_START, "D: the fourth corner, one unit from B and from C"),
    (transport.TILT_START, "The basis vectors of B tilt: the gap closes at D"),
    (transport.ALIGN_START, r"Each step aligns three neighboring tangent spaces$^{2}$"),
    (transport.REPEAT_START, "The construction repeats from B"),
    (transport.WORLDLINE_START, "Step by step, the worldline bends toward the horizon"),
    (transport.ENDING_START, "No force pulls it: this is gravity"),
    (TRANSPORT_START, "Parallel transport: basis vectors carried without turning"),
]

# Levi-Civita's paper, cited from the start, with the headline; Schild's
# ladder, the closest established construction, to compare, as the
# narration sums up the step.
REFERENCES = [
    (0.5, [references.LEVI_CIVITA_1917]),
    (transport.ALIGN_START, ["Compare Schild's ladder, in " + references.MISNER_THORNE_WHEELER_1973]),
]

# The narration's script, a first draft; each "." marks a pause, and
# [brackets] mark the cues:
#
#   .
#   Observers naturally move in straight lines.
#   In this spacetime, such a line can be built step by step,
#   from the metric alone.
#   .
#   [Take an observer] A, at rest for now,
#   [with its metric] [and its basis vectors] along time and space.
#   .
#   [The time basis vector] of A points at the event B,
#   one unit of proper time later.
#   [The space basis vector] of A points at the event C,
#   one unit of proper distance away.
#   .
#   [Drawn upright], as on the grid, the basis vectors of B and C
#   miss each other.
#   Each event has its own metric, on its own flat, Minkowski-like spacetime.
#   It touches the curved spacetime only at that event,
#   the way a tangent plane touches a curved surface at one point:
#   so it is called the tangent space.
#   Copied upright, the tangent spaces of B and C do not fit together
#   Their basis vectors must be boosted to meet.
#   .
#   [One unit of proper distance] from B,
#   measured with the metric at B, lies on this blue hyperbola.
#   [One unit of proper time] from C,
#   measured with the metric at C, lies on this red one.
#   A boost slides each tip along its hyperbola.
#   .
#   [The two hyperbolas meet] at D,
#   one unit from B and one unit from C:
#   the corner that closes the figure.
#   Drawn on the grid, the figure does not look square,
#   but measured with the metric of each event, every side is one unit.
#   .
#   [So the space basis vector] of B turns until its tip reaches D,
#   and the gap closes; the time basis vector of C barely turns.
#   Both basis vectors of B tilt together, toward the horizon.
#   .
#   [Each step aligns] three neighboring tangent spaces, at A, B and C,
#   each a flat, Minkowski-like spacetime,
#   so that they fit together as if spacetime were flat between them.
#   .
#   [Then the construction repeats], B becoming the next A.
#   .
#   [Step by step], the time basis vectors trace a worldline
#   that bends toward the horizon.
#   With smaller steps, the construction becomes exact.
#   [The observer falls], and no force pulls it: this is gravity.
#   .
#   [Carrying the basis vectors] without turning them
#   is called parallel transport.
#   The next slide shows what makes its worldline special.
#   .
#
# The narration's cues: for each of the slide's beats, the phrase at whose
# first word it starts (see ``spacetime_lab.narration`` and
# ``scripts/narrate.py``). They avoid the events' letters, which the
# transcription may hear as words.
CUES = {
    "observer": "take an observer",
    "a_metric": "with its metric",
    "a_vectors": "and its basis vectors",
    "event_b": "the time basis vector",
    "event_c": "the space basis vector",
    "upright": "drawn upright",
    "space_at_b": "one unit of proper distance",
    "time_at_c": "one unit of proper time",
    "event_d": "the two hyperbolas meet",
    "tilt": "so the space basis",
    "align": "each step aligns",
    "repeat": "then the construction repeats",
    "worldline": "step by step",
    "falls": "the observer falls",
    "transport": "carrying the basis vectors",
}


def main() -> None:
    layout = StandardLayout(HEADLINE)
    with AnimationRenderer(
        ANIMATION_NAME,
        title="Parallel Transport",
        frame_rate=FRAME_RATE,
        background_color=SLIDE_BACKGROUND,
    ) as animation:
        diagram = animation.add_diagram(
            x_range=transport.X_RANGE, t_range=transport.T_RANGE, pos=layout.diagram_pos, size=(layout.diagram_size,) * 2,
            orientation=transport.ORIENTATION, level_count=transport.LEVEL_COUNT,
        )
        scene = transport.build_scene()
        band_labels, band_shapes = chapter_band(TITLE, CHAPTER)

        for frame in range(FRAME_COUNT):
            seconds = frame / FRAME_RATE
            transport_seconds = min(seconds, transport.END - 1.0 / FRAME_RATE)
            diagram.set_range(*transport.view(transport_seconds))
            animation.render(
                transport.update_scene(scene, transport_seconds),
                slide_labels=band_labels + layout.key_points(POINTS, seconds) + reference_footer(REFERENCES, seconds),
                slide_pictures=layout.headline_pictures(seconds),
                slide_shapes=band_shapes,
            )


if __name__ == "__main__":
    main()
