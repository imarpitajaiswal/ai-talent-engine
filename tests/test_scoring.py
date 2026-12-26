import unittest
from app.agent.scoring import validate_scores, aggregate_scores

class ScoringTests(unittest.TestCase):
    def test_mean(self):
        first = {"technical_depth": 2, "communication": 4, "problem_solving": 6}
        second = {"technical_depth": 8, "communication": 6, "problem_solving": 4}
        self.assertEqual(aggregate_scores([first, second]), {"technical_depth":5, "communication":5, "problem_solving":5})
    def test_invalid(self):
        for value in (True, float("nan"), float("inf"), -1, 11, "8"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                validate_scores({"technical_depth":value,"communication":5,"problem_solving":5})
    def test_empty(self):
        with self.assertRaises(ValueError):
            aggregate_scores([])
