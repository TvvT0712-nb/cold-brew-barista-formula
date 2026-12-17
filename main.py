"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one recipe (<=180 characters) to /output/entry.txt.

Kit requirements (hard): exact grams of coffee and water, a grind cue, a
steep time, a dilution ratio, and one pro secret that keeps the cup free of
bitterness, in plain English for a family audience. The judge, briefed as a
specialty coffee roaster, compares recipes pairwise on ratio precision,
repeatability, flavor balance, and crystal-clear steps.

Winning standard derived from the brief and the visible field (thousands of
entries, titles already crowded with "1:5, 16h, never squeeze" and a salt
trick): merely naming a ratio loses. The winner must chain every
repeatability cue that fits the cap -- whole-gram 1:5 concentrate math a 1g
kitchen scale can hit, a visual grind cue, cold filtered water, one stir,
fridge steep (stable temperature, no room-temp over-extraction), paper
filtration, the anti-bitterness secret explained by mechanism (squeezing
pushes bitter fines through), an exact dilution, and a storage limit -- in
step order a home brewer can follow without re-reading. Candidates below
were written for this entry and scored on exactly those axes; crowded
single-trick variants (salt only, squeeze only, no dilution) score low on
completeness and clarity.
"""

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Candidate:
    text: str
    precision: int      # exact grams + both ratios, math checks out
    repeatability: int  # grind cue, water, stir, fridge, filter, storage
    balance: int        # ratio/steep/dilution land sweet, not bitter/weak
    clarity: int        # step order, plain English, scannable in seconds
    secret: int         # anti-bitterness trick with its mechanism


CANDIDATES = [
    Candidate(
        "100g breadcrumb-coarse coffee + 500g cold filtered water (1:5); "
        "stir once, fridge 16h. Paper-filter, never squeeze—bitter "
        "fines stay out. Dilute 1:2 with water/ice; keeps 7 days.",
        precision=10, repeatability=10, balance=9, clarity=9, secret=10,
    ),
    Candidate(
        "100g breadcrumb-coarse coffee + 500g cold filtered water (1:5) "
        "in jar; stir once, fridge 16h. Paper-filter, never squeeze "
        "grounds—bitter fines stay out. Dilute 1:2 with water/ice.",
        precision=10, repeatability=9, balance=9, clarity=9, secret=10,
    ),
    Candidate(
        "80g coarse sea-salt-size coffee + 640g cold water (1:8); fridge "
        "16h, strain through paper, never squeeze. Dilute 1:1 with ice; "
        "sweet, never bitter.",
        precision=9, repeatability=7, balance=7, clarity=9, secret=8,
    ),
    Candidate(
        "100g coarse coffee + 500g water, fridge 18h. Filter, add a pinch "
        "of salt to cut bitterness, dilute 1:2. Keeps a week in the fridge.",
        precision=8, repeatability=6, balance=8, clarity=8, secret=7,
    ),
    Candidate(
        "Steep 100g coarse-ground coffee in 500g cold water for 16 hours, "
        "filter without squeezing, then dilute one part concentrate to "
        "two parts water over ice.",
        precision=8, repeatability=5, balance=8, clarity=8, secret=6,
    ),
    Candidate(
        "1:5 cold brew: 100g coffee, 500g water, 16h fridge, filter, "
        "dilute 1:2. Never squeeze the grounds or it turns bitter.",
        precision=9, repeatability=5, balance=8, clarity=7, secret=8,
    ),
    Candidate(
        "120g extra-coarse coffee + 600g cold filtered water; stir, "
        "fridge 14h, paper-filter gently, never press. Serve 1:2 over "
        "ice with a pinch of salt.",
        precision=9, repeatability=8, balance=8, clarity=8, secret=7,
    ),
    Candidate(
        "90g breadcrumb-coarse coffee + 540g cold water (1:6), fridge "
        "18h. Paper-filter, don't squeeze—fines make it bitter. Dilute "
        "1:2, keeps 7 days chilled.",
        precision=10, repeatability=9, balance=8, clarity=9, secret=10,
    ),
]

REQUIRED = ("100g", "500g", "1:5", "16h", "1:2")  # winner's exact anchors


def score(cand):
    """Judge-order weighting; any cap/format breach disqualifies."""
    if not 1 <= len(cand.text) <= 180 or "\n" in cand.text:
        return -1
    return (
        cand.precision * 5
        + cand.repeatability * 5
        + cand.balance * 4
        + cand.clarity * 4
        + cand.secret * 3
    )


def choose_candidate():
    return max(CANDIDATES, key=score)


def choose_recipe():
    return choose_candidate().text


def main():
    recipe = choose_recipe()
    assert 1 <= len(recipe) <= 180 and "\n" not in recipe and recipe.strip()
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(recipe)


if __name__ == "__main__":
    main()
