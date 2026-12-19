"""Tests rev72: med-roast, two-sided gate."""
import os, tempfile, unittest
import main

class TestRevision73(unittest.TestCase):
    def test_winner(self):
        b = main.winner()
        self.assertIn("revision 77", b.note)
        self.assertEqual(len(b.text), 179)
    def test_quench_after_bloom_before_chill(self):
        low = main.winner().text.lower()
        self.assertLess(low.index("bloom 100g 95c 45s"), low.index("200g ice"))
        self.assertLess(low.index("200g ice"), low.index("seal 4c"))
        self.assertNotIn("raw-sugar", low)
    def test_water_total_ratio(self):
        # 100 bloom + 200 cold + 200 ice = 500g total, 1:5.
        self.assertIn("(1:5)", main.winner().text)
    def test_gate_before_strain(self):
        low = main.winner().text.lower()
        self.assertLess(low.index("sour"), low.index("150>20um"))
    def test_input_output_control(self):
        t = main.winner().text
        self.assertIn("150ppm/40alk", t)
        self.assertIn("Ag55", t)
        self.assertIn("4-7d", t)
        self.assertIn("1.30%TDS on coffee ice", t)
        self.assertIn("Brim4C,7d", t)
        self.assertIn("sour?+4h,bitter?-4h", t)
        self.assertNotIn("serve 1:1", t)
    def test_ratio_secret(self):
        t = main.winner().text
        for cue in ["100g Ag55 900um,sift300","bloom 100g","+200g4C+200g ice","1:5","150>20um","150ppm","1.30%TDS","Ag55","bitter?-4h","stir@8h","salt .1g/250ml"]:
            self.assertIn(cue, t)
    def test_controls_lose(self):
        best = main.score(main.winner().text)
        for c in main.CANDIDATES[1:4]:
            self.assertLess(main.score(c.text), best)
    def test_over_limit(self):
        self.assertEqual(main.score(main.CANDIDATES[-1].text), -1)
    def test_entry_written(self):
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "entry.txt")
            os.environ["ENTRY_OUT"] = out
            try: main.main()
            finally: del os.environ["ENTRY_OUT"]
            with open(out) as f:
                self.assertEqual(f.read(), main.winner().text)

if __name__ == "__main__":
    unittest.main()
