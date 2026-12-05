import unittest

from outcome_counter import count_outcomes


class OutcomeCounterTests(unittest.TestCase):
    def test_canonical_values(self):
        self.assertEqual(count_outcomes(["failed", "blocked", "succeeded"]),
                         {"succeeded": 1, "failed": 1, "blocked": 1})

    def test_mixed_case(self):
        self.assertEqual(count_outcomes(["SUCCEEDED", "Blocked", "failed"]),
                         {"succeeded": 1, "failed": 1, "blocked": 1})

    def test_whitespace(self):
        self.assertEqual(count_outcomes([" succeeded ", "\tFAILED\n", " blocked"]),
                         {"succeeded": 1, "failed": 1, "blocked": 1})

    def test_unknown_status_rejected(self):
        with self.assertRaises(ValueError):
            count_outcomes(["completed"])

    def test_non_string_rejected(self):
        with self.assertRaises(ValueError):
            count_outcomes([None])


if __name__ == "__main__":
    unittest.main()
