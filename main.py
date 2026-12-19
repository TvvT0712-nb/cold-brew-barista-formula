"""Cold-brew concentrate formula (revision 77).

Writes the winning recipe, at most 180 characters, to
``/output/entry.txt`` (override with ``ENTRY_OUT``).

Why this recipe: a short hot bloom opens extraction, then a
quantified 4C quench plus ice stops the heat at once so the
18h refrigerated steep stays cold and slow. Every variable a
home brewer can actually control is pinned down -- roast
(Ag55), grind (900um, sifted below 300um), water (150ppm,
40 alkalinity), bean age (4-7d), ratio (1:5), one stir at 8h,
a two-sided taste gate before straining (sour? +4h,
bitter? -4h), two-stage filtration (150>20um), brim-full
storage at 4C for 7d, serving strength (1.30% TDS on coffee
ice so melt cannot dilute it), and a dosed finishing touch
(salt .1g/250ml) instead of an unquantified pinch.

Candidates below keep earlier revisions as controls; the
scorer rewards quantified, correctly ordered steps and
rejects anything over the character limit outright.
"""

import os
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Candidate:
    text: str
    note: str


CANDIDATES = [
    Candidate(
        "100g Ag55 900um,sift300;150ppm/40alk,4-7d:bloom 100g 95C 45s"
        "+200g4C+200g ice(1:5).Seal 4C,stir@8h,18h;sour?+4h,bitter?-4h."
        "150>20um.Brim4C,7d;1.30%TDS on coffee ice;salt .1g/250ml.",
        "revision 77: 4C quench water quantified",
    ),
    Candidate(
        "100g Ag55 900um,sift300;150ppm/40alk,4-7d:bloom 100g 95C 45s"
        "+200g+200g ice(1:5).Seal 4C,stir@8h,18h;sour?+4h,bitter?-4h."
        "150>20um.Brim4C,7d;1.30%TDS on coffee cubes;salt .1g/250ml.",
        "revision 76 control: quench water temp unspecified",
    ),
    Candidate(
        "100g Ag55 900um,sift300;150ppm/40alk,4-7d:bloom 100g 95C 45s"
        "+200g+200g ice(1:5).Seal 4C,stir@8h,18h;sour?+4h,bitter?-4h."
        "Mesh>paper.Brim,7d;1.30%TDS on coffee cubes;salt .1g/250ml.",
        "revision 75 control: vague mesh/paper, no storage temp",
    ),
    Candidate(
        "100g med-roast 900um,sift;150ppm/40alk,4-7d:bloom 100g 95C 45s"
        "+200g+200g ice(1:5).Seal 4C,stir@8h,18h;sour?+4h,bitter-4h."
        "Mesh>paper.Brim,7d;1.30%TDS on coffee cubes;salt .1g/250ml.",
        "revision 74 control: vague med-roast and sift",
    ),
    Candidate(
        "100g med-roast coarse,sift;150ppm/40alk,4-7d:bloom 100g 95C 45s"
        "+200g+200g ice(1:5).Seal 4C,stir@8h,18h;sour+4h,bitter-4h."
        "Mesh>paper.Brim,7d;1.30%TDS on coffee cubes;salt .1g/250ml.",
        "revision 73: coffee-cube serve holds TDS against melt",
    ),
    Candidate(
        "100g med-roast coarse,sift;150ppm/40alk,4-7d:bloom 100g 95C 45s"
        "+200g+200g ice(1:5),stir.Seal 4C,stir@8h,18h;sour?+4h,"
        "bitter?-4h.Mesh>wet paper.Brim,7d;to 1.30%TDS;"
        "0.1g salt/250ml.",
        "revision 72 control: alkalinity water, plain-ice serve",
    ),
    Candidate(
        "100g med-roast coarse,sift;150ppm,4-7d:bloom 100g 95C 45s"
        "+200g cold+200g ice(1:5),stir.Seal 4C,stir@8h,18h;sour?+4h,"
        "bitter?-4h.Mesh>wet paper.Brim,7d;to 1.30%TDS;"
        "0.1g salt/250ml.",
        "revision 71 control: TDS-only water spec",
    ),
    Candidate(
        "100g coarse,sift;150ppm,4-7d beans:bloom 100g 95C 45s"
        "+200g cold+200g ice(1:5),stir.Seal 4C 18h;sour?+4h."
        "Mesh>wet paper,no press.Brim,7d;dilute 1.30%TDS;"
        "secret:pinch salt/glass.",
        "revision 69 control: no roast, one-sided gate",
    ),
    Candidate(
        "100g med coarse,sift;150ppm,4-7d:bloom 100g 95C 45s"
        "+200g cold+200g ice(1:5),stir,again 2h.Seal 4C 18h;"
        "sour?+4h.Mesh>wet paper,no press.Brim,7d;to 1.30%TDS;"
        "secret:pinch salt/glass.",
        "restir variant: agitation schedule, no bitter gate",
    ),
    Candidate(
        "100g beans+500g water, stir. Seal, chill overnight. Filter. "
        "Cut with water on ice.",
        "vague control",
    ),
    Candidate(
        "100g medium-roast,coarse,sift fines,beans 4-7d rested;"
        "150ppm water:bloom 100g 95C 45s+200g cold+200g ice(1:5),"
        "stir,no dry pockets.Seal 4C 18h;sour?+4h,bitter?-4h.Mesh>wet paper,"
        "no press.Brim-full,7d;dilute to 1.30% TDS over cut cubes;"
        "secret:pinch salt/glass.",
        "full wording but over the 180 limit",
    ),
]

LIMIT = 180

# (points, substrings of which any one earns the points), checked
# against the lowercased text. Quantified specs outscore vague
# equivalents because each vague control simply misses the row.
CHECKS = [
    (30, ("bloom 100g 95c 45s",)),                    # hot bloom, timed
    (30, ("+200g4c+200g ice", "+200g+200g ice",
          "+200g cold+200g ice")),                    # quench + ice
    (20, ("+200g4c+200g ice",)),                      # quench temp pinned
    (30, ("ag55",)),                                  # roast quantified
    (25, ("med-roast",)),                             # ...or named, weaker
    (25, ("900um",)),                                 # grind quantified
    (20, ("sift300",)),                               # fines cutoff
    (20, ("sift",)),                                  # sifting at all
    (25, ("150ppm",)),                                # water hardness
    (25, ("40alk",)),                                 # water alkalinity
    (20, ("4-7d",)),                                  # bean age window
    (20, ("stir@8h",)),                               # one mid-steep stir
    (12, ("again 2h",)),                              # extra agitation
    (25, ("bitter?-4h", "bitter-4h")),                # bitter side of gate
    (20, ("mesh>wet paper", "mesh>paper", "150>20um")),  # two-stage filter
    (25, ("150>20um",)),                              # filter pores pinned
    (20, ("brim,7d", "brim-full,7d", "brim4c,7d")),   # brim-full storage
    (15, ("brim4c,7d",)),                             # storage temp pinned
    (10, ("no press", "no squeeze")),                 # don't squeeze grounds
    (30, ("1.30%tds",)),                              # serving strength
    (25, ("coffee cubes", "coffee ice")),             # melt-proof serve
    (25, ("0.1g salt/250ml", "salt .1g/250ml")),      # salt dosed
    (15, ("pinch salt/glass",)),                      # salt, unquantified
    (10, ("no dry",)),                                # no dry pockets
]

CUES = ("coarse", "stir", "seal", "4c", "18h", "secret")


def _ratio_points(text):
    """100g coffee to 500g total water, stated as 1:5."""
    grams = re.findall(r"(?<![\d.])(\d+)g", text)
    water = sum(int(g) for g in grams[1:])
    ok = grams[:1] == ["100"] and water == 500 and "1:5" in text
    return 20 if ok else 0


def _gate_points(low):
    """The taste gate must come before straining, not after."""
    marker = next((m for m in ("mesh", "150>20um") if m in low), None)
    if "sour" not in low or marker is None:
        return 0
    return 20 if low.index("sour") < low.index(marker) else -20


def _clarity_points(text):
    """Readable structure: real words, spaces, sentence breaks."""
    words = len(re.findall(r"[A-Za-z]{3,}", text))
    breaks = text.count(".") + text.count(";")
    return words + text.count(" ") + 3 * breaks


def score_breakdown(text):
    """Per-component points, so a loss is explainable, not magic.

    Returns ``{"over_limit": -1}`` for text past the limit;
    otherwise cues / quantified specs / ratio / gate order /
    clarity, whose sum is the score.
    """
    if len(text) > LIMIT:
        return {"over_limit": -1}
    low = text.lower()
    return {
        "cues": sum(10 for cue in CUES if cue in low),
        "specs": sum(points for points, needles in CHECKS
                     if any(needle in low for needle in needles)),
        "ratio": _ratio_points(text),
        "gate_order": _gate_points(low),
        "clarity": _clarity_points(text),
    }


def score(text):
    """Higher is better; over the limit scores -1, full stop."""
    return sum(score_breakdown(text).values())


def winner():
    """Best candidate; ties keep the earliest (newest revision)."""
    best = max(CANDIDATES, key=lambda c: score(c.text))
    assert len(best.text) <= LIMIT, "winner must fit the limit"
    return best


def main():
    best = winner()
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w") as f:
        f.write(best.text)
    print(best.text)
    print(len(best.text), "chars, score", score(best.text), "-", best.note)
    print("breakdown:", score_breakdown(best.text))
    for c in sorted(CANDIDATES, key=lambda c: -score(c.text)):
        print(score(c.text), len(c.text), c.note)


if __name__ == "__main__":
    main()
