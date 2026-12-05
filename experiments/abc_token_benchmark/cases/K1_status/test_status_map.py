import unittest
from status_map import canonical_status

class CanonicalStatusTests(unittest.TestCase):
    def test_known_status(self):
        self.assertEqual(canonical_status("failed"), "failed")
    def test_case_whitespace(self):
        self.assertEqual(canonical_status("  SUCCEEDED \t"), "succeeded")
    def test_aliases(self):
        self.assertEqual(canonical_status("Waiting"), "blocked")
        self.assertEqual(canonical_status(" ERROR "), "failed")
    def test_unknown_rejected(self):
        with self.assertRaises(ValueError):
            canonical_status("completed")
    def test_non_string_rejected(self):
        with self.assertRaises(ValueError):
            canonical_status(None)

if __name__ == "__main__":
    unittest.main()
