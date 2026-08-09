import unittest

from main import SolverResult, auto_solve, is_valid_english


class SolverTests(unittest.TestCase):
    def test_auto_solver_returns_structured_ranked_results(self):
        results = auto_solve("KHOOR ZRUOG")
        self.assertTrue(results)
        self.assertIsInstance(results[0], SolverResult)
        self.assertEqual(results[0].cipher, "Caesar")
        self.assertEqual(results[0].text, "HELLO WORLD")
        self.assertEqual(results[0].to_dict()["key"], "shift=3")

    def test_validation_rejects_one_dictionary_word_among_garbage(self):
        self.assertFalse(is_valid_english("HELLO XYZ QQQ"))
        self.assertTrue(is_valid_english("HELLO BRAVE WORLD"))


if __name__ == "__main__":
    unittest.main()
