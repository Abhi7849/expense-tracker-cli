import io, os, sys, tempfile, unittest
from contextlib import redirect_stdout
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from expense_tracker import add, load, summary, main

class TestExpenseTracker(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.f = os.path.join(self.dir, "e.csv")

    def test_add_and_load(self):
        add(self.f, 150, "Food", "lunch", "2026-12-11")
        self.assertEqual(load(self.f), [{"date": "2026-12-11", "amount": "150.00",
                                         "category": "food", "note": "lunch"}])

    def test_summary_by_category_and_month(self):
        add(self.f, 100, "food", "", "2026-12-01")
        add(self.f, 50, "food", "", "2026-12-02")
        add(self.f, 200, "travel", "", "2026-11-15")
        by_cat, total = summary(load(self.f), "2026-12")
        self.assertEqual(by_cat, {"food": 150.0})
        self.assertEqual(total, 150.0)
        self.assertEqual(summary(load(self.f))[1], 350.0)

    def test_rejects_non_positive(self):
        with self.assertRaises(ValueError):
            add(self.f, 0, "food")

    def test_cli_add_list_summary(self):
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(main(["--file", self.f, "add", "99.5", "books",
                                   "novel", "--date", "2026-12-11"]), 0)
            self.assertEqual(main(["--file", self.f, "list"]), 0)
            self.assertEqual(main(["--file", self.f, "summary",
                                   "--month", "2026-12"]), 0)
        text = out.getvalue()
        self.assertIn("books", text)
        self.assertIn("TOTAL", text)
        self.assertIn("99.50", text)

if __name__ == "__main__":
    unittest.main()
