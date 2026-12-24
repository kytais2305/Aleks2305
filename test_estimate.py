import unittest

from estimate import LineItem, estimate_total, line_total


class EstimateTests(unittest.TestCase):
    def test_line_total(self):
        self.assertEqual(line_total(2, 100), 200)

    def test_estimate_total(self):
        items = [LineItem("Example A", 2, 100), LineItem("Example B", 1, 50)]
        self.assertEqual(estimate_total(items), 250)

    def test_negative_value(self):
        with self.assertRaises(ValueError):
            line_total(-1, 100)

    def test_empty_estimate(self):
        self.assertEqual(estimate_total([]), 0)


if __name__ == "__main__":
    unittest.main()
