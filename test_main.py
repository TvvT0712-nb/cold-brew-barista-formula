"""Tests for the revision-77 cold-brew entry."""

import os
import tempfile
import unittest

import main

WINNER = (
    "100g Ag55 900um,sift300;150ppm/40alk,4-7d:bloom 100g 95C 45s"
    "+200g4C+200g ice(1:5).Seal 4C,stir@8h,18h;sour?+4h,bitter?-4h."
    "150>20um.Brim4C,7d;1.30%TDS on coffee ice;salt .1g/250ml."
)


class TestWinner(unittest.TestCase):
    def test_winner_is_revision_77_verbatim(self):
        best = main.winner()
        self.assertEqual(best.text, WINNER)
        self.assertIn("revision 77", best.note)
        self.assertEqual(len(best.text), 179)
        self.assertLessEqual(len(best.text), main.LIMIT)

    def test_quantified_specs_present(self):
        for cue in ("100g Ag55 900um,sift300", "150ppm/40alk", "4-7d",
                    "bloom 100g 95C 45s", "+200g4C+200g ice", "(1:5)",
                    "stir@8h", "sour?+4h,bitter?-4h", "150>20um",
                    "Brim4C,7d", "1.30%TDS on coffee ice",
                    "salt .1g/250ml"):
            self.assertIn(cue, WINNER)

    def test_step_order(self):
        low = WINNER.lower()
        # Bloom, then quench, then sealed steep.
        self.assertLess(low.index("bloom"), low.index("200g ice"))
        self.assertLess(low.index("200g ice"), low.index("seal 4c"))
        # Taste gate before straining.
        self.assertLess(low.index("sour"), low.index("150>20um"))


class TestScoring(unittest.TestCase):
    def test_controls_all_lose(self):
        best = main.score(WINNER)
        for candidate in main.CANDIDATES[1:]:
            self.assertLess(main.score(candidate.text), best,
                            candidate.note)

    def test_over_limit_rejected(self):
        over = main.CANDIDATES[-1].text
        self.assertGreater(len(over), main.LIMIT)
        self.assertEqual(main.score(over), -1)
        self.assertEqual(main.score_breakdown(over), {"over_limit": -1})

    def test_breakdown_sums_to_score(self):
        breakdown = main.score_breakdown(WINNER)
        self.assertEqual(sum(breakdown.values()), main.score(WINNER))
        self.assertGreater(breakdown["specs"], 0)
        self.assertEqual(breakdown["ratio"], 20)
        self.assertEqual(breakdown["gate_order"], 20)

    def test_vague_control_scores_low(self):
        vague = next(c for c in main.CANDIDATES
                     if c.note == "vague control")
        self.assertLess(main.score(vague.text), main.score(WINNER) // 2)


class TestEntryFile(unittest.TestCase):
    def test_main_writes_winner(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "entry.txt")
            os.environ["ENTRY_OUT"] = out
            try:
                main.main()
            finally:
                del os.environ["ENTRY_OUT"]
            with open(out) as f:
                self.assertEqual(f.read(), WINNER)


if __name__ == "__main__":
    unittest.main()
