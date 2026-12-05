import unittest
from task_summary import summarize

class TaskSummaryTests(unittest.TestCase):
    def test_three_distinct_canonical(self):
        rows = [{"task_id": "a", "outcome": "succeeded"},
                {"task_id": "b", "outcome": "failed"},
                {"task_id": "c", "outcome": "blocked"}]
        self.assertEqual(summarize(rows), {"succeeded": 1, "failed": 1, "blocked": 1})
    def test_latest_wins(self):
        rows = [{"task_id": "a", "outcome": "blocked"},
                {"task_id": "b", "outcome": "failed"},
                {"task_id": "a", "outcome": "succeeded"}]
        self.assertEqual(summarize(rows), {"succeeded": 1, "failed": 1, "blocked": 0})
    def test_canonicalize_status(self):
        self.assertEqual(summarize([{"task_id": "a", "outcome": " SUCCEEDED "}]),
                         {"succeeded": 1, "failed": 0, "blocked": 0})
    def test_unknown_rejected(self):
        with self.assertRaises(ValueError):
            summarize([{"task_id": "a", "outcome": "done"}])
    def test_missing_id_rejected(self):
        with self.assertRaises(ValueError):
            summarize([{"outcome": "blocked"}])
    def test_invalid_row_rejected(self):
        with self.assertRaises(ValueError):
            summarize([None])

if __name__ == "__main__":
    unittest.main()
