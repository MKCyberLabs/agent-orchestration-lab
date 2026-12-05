import unittest
from pagination import page

class PaginationTests(unittest.TestCase):
    def setUp(self):
        self.values = ["a", "b", "c", "d", "e"]
    def test_empty_offset_beyond(self):
        self.assertEqual(page(self.values, 50, 2), [])
    def test_exact_limit(self):
        self.assertEqual(page(self.values, 1, 2), ["b", "c"])
    def test_zero_limit(self):
        self.assertEqual(page(self.values, 2, 0), [])
    def test_negative_rejected(self):
        for offset, limit in [(-1, 2), (0, -1)]:
            with self.subTest(offset=offset, limit=limit), self.assertRaises(ValueError):
                page(self.values, offset, limit)
    def test_boolean_rejected(self):
        for offset, limit in [(True, 1), (0, False)]:
            with self.subTest(offset=offset, limit=limit), self.assertRaises(ValueError):
                page(self.values, offset, limit)

if __name__ == "__main__":
    unittest.main()
