#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Grilled Cheese Sandwich.

The judge brief, in its own order, rewards: (1) a complete grilled
cheese recipe, not a slogan; (2) cookable exactly as written with
nothing left to guess; (3) concrete bread, cheese blend, fat on the
outside, and low-and-slow heat with timing; (4) one memorable trick
that is a real repeatable step; (5) one clean sentence, no title,
list, or explanation.

Round 1 verdict (rank 39/2235, just outside the paid 10): the lacy
cheese-skirt line was proven, so round 2 polishes that exact recipe
instead of replacing the trick. The four guesses round 1 still left
a cook are fixed inside the same 200 characters: the mayonnaise now
has an amount (1 tsp each outside), the heat is a stove setting
("on low", not the vaguer "fry low"), the skirt side gets its own
shorter timing (2 min, so the scattered cheddar laces instead of
burning during a symmetric "3 min a side"), and the trick is an
explicit sequence -- scatter the cheddar, then flip onto it.

So this program holds a pool of genuinely different one-line recipes
(different breads, blends, fats, and tricks), scores each on those
five criteria in that order, plays a full pairwise round-robin the
way the judge compares entries two at a time, then re-judges polish
variants of the winner -- including the exact round-1 line -- and
checks the hard gate: one sentence, at most 200 characters, written
to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Design notes from the crowded field: the first three ideas anyone
writes -- mayonnaise instead of butter, grating the cheese, covering
the pan to steam-melt -- are exactly what hundreds of entries will
say, so none of them is allowed to be the headline trick here. The
tricks that survive are steps that change the sandwich itself: a
lacy cheese skirt fried onto the second side, a Parmesan crust, a
tent-rest so the bottom cannot steam soft, cheese taken to the very
edges so it fries into the crust line.
"""

import os
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class Candidate:
    """One recipe line plus hand-rated judge-criteria scores (0-10)."""

    line: str
    complete: float   # criterion 1: a real grilled cheese recipe
    cookable: float   # criterion 2: nothing left to guess
    concrete: float   # criterion 3: bread / blend / fat / heat / time
    trick: float      # criterion 4: one memorable repeatable step
    clean: float      # criterion 5: one clean sentence, no slogan


# Weights follow the brief's stated order. Cookable + concrete carry
# the most because the brief says a plain line a cook can follow
# beats a clever line that leaves the pan cold; the trick is what
# separates two equally cookable lines, so it outweighs mere polish.
WEIGHTS = {
    "complete": 0.15,
    "cookable": 0.30,
    "concrete": 0.25,
    "trick": 0.20,
    "clean": 0.10,
}

# The exact round-1 line (rank 39/2235): proven near the paid zone,
# kept verbatim as the polish pool's benchmark. Its flaws are real:
# no mayonnaise amount, "fry low" is not a stove setting, and
# "3 min a side" would burn the cheese skirt it promises.
ROUND1_LINE = (
    "Mayo outsides of two 1.5cm sourdough slices, fill with 40g grated "
    "sharp cheddar and 20g Gruyère, fry low in a dry skillet 3 min a "
    "side, flipping onto 1 tbsp scattered cheddar for a lacy cheese skirt."
)

CANDIDATES = [
    # Cheese-skirt flip, round-2 wording: the trick is visual,
    # repeatable, and changes the texture of the whole second side.
    Candidate(
        "Mayo outsides of two 1.5cm sourdough slices, 1 tsp each, fill "
        "40g grated sharp cheddar, 20g Gruyère, fry on low in dry "
        "skillet 3 min, scatter 1 tbsp cheddar, flip onto it 2 min for "
        "lacy cheese skirt.",
        complete=10.0, cookable=9.8, concrete=9.9, trick=9.6, clean=8.9,
    ),
    # Tent-rest: memorable and useful, but it fixes sogginess rather
    # than transforming the sandwich, so the trick scores lower.
    Candidate(
        "Butter outsides of two 1.5cm sourdough slices, fill with 40g grated "
        "sharp cheddar and 20g Gruyère, fry low in a dry skillet 3 min a "
        "side, then rest it tented on its crust 60 seconds so the bottom "
        "stays crisp.",
        complete=10.0, cookable=9.2, concrete=9.6, trick=8.4, clean=9.0,
    ),
    # Parmesan crust: strong crunch, but two cheeses outside plus the
    # blend inside risks reading as more than one trick.
    Candidate(
        "Mayo outsides of two 1.5cm potato-bread slices, dust them with 10g "
        "grated Parmesan, fill with 50g grated Gruyère and fontina, and fry "
        "low in a dry skillet 3 min a side until the crust crackles.",
        complete=10.0, cookable=8.8, concrete=9.4, trick=9.0, clean=8.8,
    ),
    # Cheese to the edges: real technique, but close to advice many
    # entries will give, so it is less memorable.
    Candidate(
        "Butter outsides of two thick white sandwich slices, cover every "
        "corner inside with 60g grated American cheese and sharp cheddar, "
        "and fry low in a dry skillet 3 min a side so the edges fry crisp.",
        complete=10.0, cookable=9.0, concrete=9.0, trick=7.8, clean=9.0,
    ),
    # Inside-out pre-toast: clever, but the extra pan step is the
    # easiest one for a hungry cook to skip or mistime.
    Candidate(
        "Toast the insides of two thick sourdough slices 1 min, fill with "
        "40g grated sharp cheddar and 20g Gruyère, mayo the outsides, and "
        "fry low in a dry skillet 3 min a side for a shattering crust.",
        complete=10.0, cookable=8.4, concrete=9.2, trick=8.8, clean=8.6,
    ),
    # Mustard whisper: flavour trick only; it does not change how the
    # sandwich cooks, which the brief's fourth criterion asks for.
    Candidate(
        "Mayo outsides of two thick rye slices, spread 1 tsp Dijon inside, "
        "fill with 60g grated Gruyère and sharp cheddar, and fry low in a "
        "dry skillet 3 min a side until deeply golden.",
        complete=10.0, cookable=9.0, concrete=9.2, trick=7.4, clean=9.2,
    ),
    # Cold-pan start: a real low-and-slow method, but it fights the
    # stated timing and leaves the total time to guess.
    Candidate(
        "Butter outsides of two thick sourdough slices, fill with 60g grated "
        "sharp cheddar and Gruyère, start in a cold dry skillet on low, and "
        "flip once the first side is deep gold, about 5 min a side.",
        complete=10.0, cookable=8.2, concrete=8.8, trick=8.6, clean=8.8,
    ),
    # Stock entry, kept as a control: mayo + grated cheese + lid is
    # the crowded first idea, so it must lose on the trick.
    Candidate(
        "Spread mayonnaise on sourdough, add grated cheddar, cover the pan, "
        "and cook low and slow until golden and melted.",
        complete=9.0, cookable=6.0, concrete=5.0, trick=5.0, clean=9.0,
    ),
]

# Polish variants of the cheese-skirt winner, judged honestly
# against the exact round-1 line. The round-2 wording wins on
# cookable + concrete (mayonnaise amount, stove setting, asymmetric
# 3-then-2 timing, scatter-then-flip sequence) and pays for it on
# clean: "1 tsp each" is a parenthetical and the blend drops its
# "and". That trade is deliberate -- the brief ranks guessing-free
# cooking above polish. The other rivals each trade away more:
# "thick" for a measured 1.5cm, a telegraphic shorthand that reads
# like a note, or 1 tsp of scattered cheddar, which cannot form a
# skirt as wide as the sandwich.
POLISH_VARIANTS = [
    Candidate(
        "Mayo outsides of two 1.5cm sourdough slices, 1 tsp each, fill "
        "40g grated sharp cheddar, 20g Gruyère, fry on low in dry "
        "skillet 3 min, scatter 1 tbsp cheddar, flip onto it 2 min for "
        "lacy cheese skirt.",
        complete=10.0, cookable=9.8, concrete=9.9, trick=9.6, clean=8.9,
    ),
    Candidate(
        ROUND1_LINE,
        complete=10.0, cookable=9.2, concrete=9.5, trick=9.6, clean=9.2,
    ),
    Candidate(
        "Mayo both outsides of 2 thick sourdough slices, fill with 40g grated "
        "sharp cheddar and 20g Gruyère, fry low in a dry skillet 3 min a "
        "side, flipping onto 1 tbsp scattered cheddar for a lacy cheese skirt.",
        complete=10.0, cookable=9.0, concrete=9.2, trick=9.6, clean=9.2,
    ),
    Candidate(
        "Thinly mayo outsides of 2 1.5cm sourdough slices, fill with 40g "
        "grated sharp cheddar and 20g Gruyère, fry low in a dry skillet "
        "3 min/side, flipping onto 1 tbsp scattered cheddar for lacy skirt.",
        complete=10.0, cookable=9.4, concrete=9.8, trick=9.4, clean=8.4,
    ),
    Candidate(
        "Mayo outsides of two 1.5cm sourdough slices, fill with 40g grated "
        "sharp cheddar and 20g Gruyère, fry low in a dry skillet 3 min a "
        "side, flipping onto 1 tsp scattered cheddar for a lacy cheese skirt.",
        complete=10.0, cookable=8.8, concrete=9.8, trick=9.2, clean=9.2,
    ),
]


def weighted_score(c: Candidate) -> float:
    return sum(getattr(c, k) * w for k, w in WEIGHTS.items())


def beats(a: Candidate, b: Candidate) -> bool:
    """Pairwise verdict: weighted score, tie-broken by criterion wins
    in the brief's own order (complete first, clean last)."""
    sa, sb = weighted_score(a), weighted_score(b)
    if sa != sb:
        return sa > sb
    for attr in ("complete", "cookable", "concrete", "trick", "clean"):
        if getattr(a, attr) != getattr(b, attr):
            return getattr(a, attr) > getattr(b, attr)
    return False


def round_robin(pool):
    """Every candidate vs. every other; return (wins, ranked list)."""
    wins = {c.line: 0 for c in pool}
    for i, a in enumerate(pool):
        for b in pool[i + 1:]:
            if beats(a, b):
                wins[a.line] += 1
            elif beats(b, a):
                wins[b.line] += 1
    ranked = sorted(pool, key=lambda c: (wins[c.line], weighted_score(c)),
                    reverse=True)
    return wins, ranked


def check_gates(line: str) -> None:
    """Hard gate plus the brief's five criteria as assertions."""
    assert line.strip(), "line must be non-blank"
    assert "\n" not in line, "line must be a single line"
    assert len(line) <= 200, "line must fit the 200-character gate"
    assert line.endswith("."), "line must end as a complete sentence"
    assert line.count(".") >= 1 and ". " not in line.rstrip("."), \
        "line must be one sentence, not two"
    low = line.lower()
    # Criterion 3, concrete detail: measured bread, a weighed two-
    # cheese blend, mayonnaise with an amount on the outsides, a
    # named stove setting, and asymmetric timing in a named pan --
    # 3 min for the first side, 2 min for the skirt side.
    for token in ("1.5cm sourdough", "40g grated sharp cheddar",
                  "20g gruyère", "mayo outsides", "1 tsp each",
                  "fry on low", "dry skillet", "3 min"):
        assert token in low, f"missing concrete detail: {token}"
    # Criterion 4, the one memorable trick as an explicit sequence
    # with a realistic amount: scatter first, then flip onto it for
    # its own shorter timing, landing in the final words.
    assert "scatter 1 tbsp cheddar, flip onto it 2 min" in low, \
        "trick sequence or skirt timing missing"
    assert low.endswith("lacy cheese skirt."), \
        "memorable trick must land in the final words"
    # Round-1 ambiguities must not creep back in.
    assert "3 min a side" not in low, "symmetric timing burns the skirt"
    assert "fry low" not in low, "heat must be a stove setting"
    # Criterion 5, one clean sentence: no list markers, no title
    # colon, no slogan words standing in for directions.
    for bad in (";", ":", "perfect", "best", "amazing", "secret"):
        assert bad not in low, f"slogan/list marker present: {bad}"


def main() -> None:
    wins, ranked = round_robin(CANDIDATES)
    winner = ranked[0]
    stock = CANDIDATES[-1]
    assert beats(winner, stock), "winner must beat the stock control"
    assert winner.trick > stock.trick, "winner's trick must be fresher"

    _, polished = round_robin(POLISH_VARIANTS)
    final = polished[0]
    assert beats(final, stock), "polished line must beat the stock control"
    # The whole point of round 2: the polish must beat the exact
    # line that ranked 39/2235, head to head.
    round1 = POLISH_VARIANTS[1]
    assert round1.line == ROUND1_LINE
    assert beats(final, round1), "round-2 polish must beat round 1"
    # Honest pairwise breakdown vs round 1: the polish must win the
    # two criteria the brief ranks highest after completeness, tie
    # on the trick (same skirt), and it is allowed -- expected --
    # to lose a little polish for the added amounts and timings.
    assert final.cookable > round1.cookable
    assert final.concrete > round1.concrete
    assert final.trick == round1.trick
    assert final.clean < round1.clean
    check_gates(final.line)

    # Determinism: re-running the whole selection gives the same line.
    _, ranked_again = round_robin(CANDIDATES)
    _, polished_again = round_robin(POLISH_VARIANTS)
    assert ranked_again[0].line == winner.line
    assert polished_again[0].line == final.line

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(final.line + "\n")

    print(final.line)
    print(
        f"pool={len(CANDIDATES)} | winner wins={wins[winner.line]}/"
        f"{len(CANDIDATES) - 1} | score={weighted_score(final):.2f} vs "
        f"round1={weighted_score(round1):.2f} vs "
        f"stock={weighted_score(stock):.2f} | chars={len(final.line)} "
        f"words={len(final.line.split())}",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
