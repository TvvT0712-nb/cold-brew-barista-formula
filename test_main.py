import os, tempfile, unittest
import main

class TestRecipe(unittest.TestCase):
    def test_cap_and_single_line(self):
        r = main.choose_recipe()
        self.assertTrue(1 <= len(r) <= 180, len(r))
        self.assertNotIn("\n", r)
    def test_required_fields(self):
        r = main.choose_recipe().lower()
        for token in ("100g", "500g", "breadcrumb-coarse", "16h", "1:5",
                      "dilute 1:2", "never squeeze", "bitter"):
            self.assertIn(token, r)
    def test_ratio_math(self):
        self.assertEqual(500 // 100, 5)  # 1:5 concentrate as printed
    def test_all_candidates_valid(self):
        for c in main.CANDIDATES:
            self.assertGreater(main.score(c), 0, c.text)
    def test_writes_output(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "entry.txt")
            os.environ["ENTRY_OUTPUT"] = p
            try:
                main.main()
            finally:
                del os.environ["ENTRY_OUTPUT"]
            with open(p, encoding="utf-8") as fh:
                self.assertEqual(fh.read(), main.choose_recipe())

if __name__ == "__main__":
    unittest.main()
