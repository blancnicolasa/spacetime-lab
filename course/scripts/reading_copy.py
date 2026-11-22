"""Write a slide's reading copy: its narration with each word's stressed syllable marked, to read while recording.

    python scripts/reading_copy.py slide_0_01_outline     # one slide
    python scripts/reading_copy.py --all                  # every narrated slide
    python scripts/reading_copy.py --all --check          # list the words to fix by hand

The narration is the slide's script block, the comment that starts "The
narration's script" (see ``scripts/narrate.py``). Each word of two or more
syllables is split into its written syllables, the stressed one in bold
capitals, as WEL-come or ge-OM-e-try; one-syllable words stay as they are.
The stress comes from the CMU pronouncing dictionary (American English,
``pip install cmudict``); the written syllables from a simple rule, matched
to the dictionary's count of syllables. Where the two disagree, or the word
is not in the dictionary, such as a name, OVERRIDES gives it by hand;
``--check`` lists what is still missing.

The copies are written to ``reading/<slide>.md``, which git ignores: they
are for the reader, not part of the course.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import cmudict

from discover_spacetime.narration import narrated_slides, script_lines

PROJECT_ROOT = Path(__file__).resolve().parents[1]
EXAMPLES_DIR = PROJECT_ROOT / "examples"
READING_DIR = PROJECT_ROOT / "reading"

# Words given by hand: their syllables, the stressed one in capitals.
OVERRIDES = {
    "spacetime": "SPACE-time",
    "timespace": "TIME-space",
    "galilean": "gal-i-LEE-an",
    "minkowski": "min-KOF-ski",
    "schwarzschild": "SHVARTS-shild",
    "einstein": "EIN-stein",
    "lorentz": "LOR-ents",
    "matriculation": "ma-tric-u-LA-tion",
    "diagram": "DI-a-gram",
    "diagrams": "DI-a-grams",
    "poincaré": "pwan-ca-RAY",
    "euclidean": "eu-CLID-e-an",
    "eta": "AY-ta",
    "muon": "MU-on",
    "muons": "MU-ons",
    "simultaneity": "si-mul-ta-NEE-i-ty",
    "hyperbolas": "hy-PER-bo-las",
    "rapidities": "ra-PID-i-ties",
    "electromagnetism": "e-lec-tro-MAG-ne-tism",
    "equidistant": "e-qui-DIS-tant",
    "displacement": "dis-PLACE-ment",
    "microseconds": "MI-cro-sec-onds",
    "saturates": "SAT-u-rates",
    "secant": "SE-cant",
    "cosine": "CO-sine",
    "several": "SEV-er-al",
    "hundred": "HUN-dred",
    "nineteen": "nine-TEEN",
    "careful": "CARE-ful",
    "crosshair": "CROSS-hair",
    "deforms": "de-FORMS",
    "everything": "EV-ery-thing",
    "everywhere": "EV-ery-where",
    "something": "SOME-thing",
    "meanwhile": "MEAN-while",
    "flattens": "FLAT-tens",
    "steepens": "STEEP-ens",
    "undoes": "un-DOES",
    "rescale": "re-SCALE",
    "rescaled": "re-SCALED",
    "rescales": "re-SCALES",
    "spacetimes": "SPACE-times",
    "worldline": "WORLD-line",
    "worldlines": "WORLD-lines",
    "observers'": "ob-SER-vers'",
    "doubles": "DOU-bles",
    "doubling": "DOU-bling",
    "requires": "re-QUIRES",
    "required": "re-QUIRED",
    "seeing": "SEE-ing",
    "shearing": "SHEAR-ing",
    "outruns": "out-RUNS",
    "neighboring": "NEIGH-bor-ing",
    "slightly": "SLIGHT-ly",
    "straighter": "STRAIGHT-er",
    "smoothly": "SMOOTH-ly",
    "halfway": "half-WAY",
    "nearby": "near-BY",
    "outside": "out-SIDE",
    "everyone": "EV-ery-one",
    "anymore": "an-y-MORE",
    "doesn't": "DOES-n't",
    "videos": "VID-e-os",
    "disoriented": "dis-OR-i-ent-ed",
}

# Words left as they are: one syllable, letters spelled out, and the French
# of the back cover's motto, read as French.
PLAIN = {
    "tau", "kink", "ac", "bc", "pq", "qp", "dt", "dx", "hour", "hours", "our",
    # Names said as their owners say them.
    "nicolas", "langevin",
    "ce", "que", "l'on", "conçoit", "bien", "s'énonce", "clairement", "et", "les", "mots", "pour", "le", "dire", "arrivent", "aisément",
}

VOWELS = "aeiouy"
# Consonant pairs that stay together, at a syllable's start.
ONSETS = {"bl", "br", "ch", "cl", "cr", "dr", "fl", "fr", "gl", "gr", "ph", "pl", "pr", "sh", "th", "tr", "wh", "qu", "sc", "sp", "st"}

# Vowel pairs usually spoken as one vowel.
TOGETHER = {"ou", "ea", "ee", "oo", "ai", "ay", "ey", "oy", "oi", "au", "aw"}

DICTIONARY = cmudict.dict()


def vowel_groups(word: str) -> list[tuple[int, int]]:
    """Return the spans of the word's vowel groups, a silent final e left out."""
    spans = [match.span() for match in re.finditer(rf"[{VOWELS}]+", word)]
    if word.startswith("y") and spans and spans[0][0] == 0:
        spans[0] = (1, spans[0][1]) if spans[0][1] > 1 else spans[0]
        spans = [span for span in spans if span[1] > span[0]]
    # A final e after a consonant is silent, but not in -le, as in "simple".
    if len(spans) > 1 and word.endswith("e") and spans[-1] == (len(word) - 1, len(word)) and not word.endswith("le"):
        spans.pop()
    # The -es and -ed endings are silent after most consonants.
    if len(spans) > 1 and re.search(r"[^aeiouytd]ed$|[^aeiouyszxhgc]es$", word) and spans[-1][1] == len(word) - 1:
        spans.pop()
    return spans


def written_syllables(word: str, count: int) -> list[str] | None:
    """Return the word split into ``count`` written syllables, or None if the rule cannot match the count."""
    spans = vowel_groups(word)
    # Two vowels that are spoken apart, as in "di-a-gram", split when the count asks for it.
    # Pairs usually spoken as one vowel split last, as in "cre-ate".
    while len(spans) < count:
        candidates = [index for index, (start, end) in enumerate(spans) if end - start >= 2]
        if not candidates:
            return None
        apart = [index for index in candidates if word[spans[index][0]:spans[index][0] + 2] not in TOGETHER]
        index = (apart or candidates)[0]
        start, end = spans[index]
        spans[index:index + 1] = [(start, start + 1), (start + 1, end)]
    if len(spans) != count:
        return None
    cuts = []
    for (_, left_end), (right_start, _) in zip(spans, spans[1:]):
        cluster = word[left_end:right_start]
        if len(cluster) == 0:
            cuts.append(left_end)
        elif len(cluster) == 1:
            cuts.append(left_end + (1 if cluster == "x" else 0))
        elif cluster[-2:] in ONSETS and len(cluster) >= 2:
            cuts.append(right_start - 2)
        elif cluster == "ck":
            cuts.append(right_start)
        else:
            cuts.append(left_end + 1)
    pieces, previous = [], 0
    for cut in cuts + [len(word)]:
        pieces.append(word[previous:cut])
        previous = cut
    return pieces


def marked(word: str) -> str | None:
    """Return ``word`` (lower case, letters only) with its syllables and stress marked, or None if unknown."""
    if word in PLAIN:
        return word
    if word in OVERRIDES:
        return OVERRIDES[word]
    if word not in DICTIONARY:
        return None
    stresses = [phone[-1] for phone in DICTIONARY[word][0] if phone[-1].isdigit()]
    if len(stresses) < 2:
        return word
    syllables = written_syllables(word, len(stresses))
    if syllables is None:
        return with_suffix(word)
    return "-".join(piece.upper() if stress == "1" else piece for piece, stress in zip(syllables, stresses))


# Endings spoken as a syllable of their own, unstressed, tried when the rule
# cannot split a word: its base is marked, the ending added after it.
SUFFIXES = ("ly", "ing", "ed", "es", "s")


def with_suffix(word: str) -> str | None:
    """Return ``word`` marked as its base and an ending, as AC-cu-rate-ly or SEE-ing, or None."""
    for suffix in SUFFIXES:
        if not word.endswith(suffix) or len(word) < len(suffix) + 2:
            continue
        stem = word[: -len(suffix)]
        for base in (stem, stem + "e"):
            base_marks = marked(base)
            if base_marks is None:
                continue
            pieces = base_marks.split("-")
            # A one-syllable base carries the stress.
            if len(pieces) == 1:
                pieces = [pieces[0].upper()]
            if base != stem:
                pieces[-1] = pieces[-1][:-1]
            spoken = DICTIONARY.get(word)
            count = sum(phone[-1].isdigit() for phone in spoken[0]) if spoken else len(pieces) + 1
            # The ending is a syllable of its own only if the word has one more than its base.
            if count == len(pieces):
                pieces[-1] += suffix.upper() if pieces[-1].isupper() else suffix
            else:
                pieces.append(suffix)
            return "-".join(pieces)
    return None


def mark_word(token: str, missing: set[str]) -> str:
    """Return the token, a word with its punctuation, marked for reading."""
    match = re.fullmatch(r"([^A-Za-zÀ-ÿ']*)([A-Za-zÀ-ÿ][A-Za-zÀ-ÿ']*)([^A-Za-zÀ-ÿ']*)", token)
    if not match:
        return token
    before, word, after = match.groups()
    lower = word.lower()
    suffix = ""
    if lower.endswith("'s") and lower not in DICTIONARY:
        lower, suffix = lower[:-2], "'s"
    result = marked(lower)
    if result is None:
        missing.add(lower)
        return token
    if "-" not in result:
        return token
    # Set the stressed syllable in bold; keep a capital at the start, as in a name.
    parts = [f"**{part}**" if part.isupper() else part for part in result.split("-")]
    if word[0].isupper() and parts[0].islower():
        parts[0] = parts[0].capitalize()
    return before + "-".join(parts) + suffix + after


def reading_copy(slide: str, missing: set[str]) -> str:
    """Return the slide's reading copy, in Markdown."""
    paragraphs, current = [], []
    for line in script_lines(slide):
        if not line:
            if current:
                paragraphs.append(current)
                current = []
            continue
        current.append(" ".join(
            "-".join(mark_word(part, missing) for part in token.split("-")) for token in line.split()
        ))
    if current:
        paragraphs.append(current)
    body = "\n\n".join("  \n".join(paragraph) for paragraph in paragraphs)
    return f"# {slide}\n\nThe stressed syllable is in bold capitals.\n\n{body}\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("slide", nargs="?", help="the slide, e.g. slide_0_01_outline")
    parser.add_argument("--all", action="store_true", help="every narrated slide")
    parser.add_argument("--check", action="store_true", help="only list the words neither the dictionary nor OVERRIDES can mark")
    args = parser.parse_args()
    if not args.all and not args.slide:
        parser.error("give a slide, or --all")
    slides = narrated_slides() if args.all else [args.slide]

    missing: set[str] = set()
    READING_DIR.mkdir(exist_ok=True)
    for slide in slides:
        text = reading_copy(slide, missing)
        if not args.check:
            (READING_DIR / f"{slide}.md").write_text(text, encoding="utf-8")
            print(f"Wrote {READING_DIR / f'{slide}.md'}")
    if missing:
        print(f"\nUnmarked words, to add to OVERRIDES ({len(missing)}):\n  " + ", ".join(sorted(missing)), file=sys.stderr)


if __name__ == "__main__":
    main()
