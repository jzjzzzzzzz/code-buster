import tempfile
import unittest
from pathlib import Path

from utils.dictionary import load_dictionary, segment_text
from utils.preprocessing import preprocess
from utils.scoring import dictionary_score, ngram_score, score_english


class UtilityTests(unittest.TestCase):
    def test_preprocess_normalizes_input(self):
        self.assertEqual(preprocess("  Khoor,\nZruog!  "), "KHOOR ZRUOG")

    def test_dictionary_loads_uppercase_words(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory, "words.txt")
            path.write_text("hello\nworld\n", encoding="utf-8")
            self.assertEqual(load_dictionary(str(path)), {"HELLO", "WORLD"})

    def test_dictionary_loader_filters_comments_and_malformed_entries(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory, "words.txt")
            path.write_text("# heading\ncat\ncan't\nhello # common\n42\nencyclopedia\n", encoding="utf-8")
            self.assertEqual(
                load_dictionary(path, min_length=4, max_length=8),
                {"HELLO"},
            )

    def test_segment_text_finds_best_word_boundaries(self):
        words = {"HELLO", "WORLD", "HELL", "LOW"}
        self.assertEqual(segment_text("HELLOWORLD", words), "HELLO WORLD")

    def test_segment_text_groups_unknown_letter_runs(self):
        self.assertEqual(
            segment_text("HELLOXYZWORLD", {"HELLO", "WORLD"}),
            "HELLO XYZ WORLD",
        )

    def test_english_text_outscores_gibberish(self):
        words = {"THIS", "IS", "ENGLISH", "TEXT"}
        self.assertGreater(
            score_english("THIS IS ENGLISH TEXT", words),
            score_english("QZXW VJKQ ZQZX", words),
        )

    def test_dictionary_scoring_ignores_surrounding_punctuation(self):
        words = {"HELLO", "WORLD"}
        self.assertEqual(dictionary_score("Hello, world!", words), 50)

    def test_ngram_scoring_rewards_common_english_patterns(self):
        self.assertGreater(ngram_score("THE OTHER THING"), ngram_score("QZX JVQ ZXQ"))


if __name__ == "__main__":
    unittest.main()
