import unittest

from ciphers.columnar import decrypt_columnar, encrypt_columnar
from ciphers.keyword import decrypt_keyword, encrypt_keyword, keyed_alphabet
from ciphers.polybius import build_square, decrypt_polybius, encrypt_polybius
from ciphers.rail_fence import decrypt_rail_fence, encrypt_rail_fence


class ExtendedCipherTests(unittest.TestCase):
    def test_keyword_alphabet_removes_duplicate_letters(self):
        alphabet = keyed_alphabet("BALLOON")
        self.assertTrue(alphabet.startswith("BALON"))
        self.assertEqual(len(alphabet), 26)
        self.assertEqual(len(set(alphabet)), 26)

    def test_keyword_cipher_round_trip(self):
        plaintext = "Defend the east wall!"
        encrypted = encrypt_keyword(plaintext, "CIPHER")
        self.assertNotEqual(encrypted, plaintext)
        self.assertEqual(decrypt_keyword(encrypted, "CIPHER"), plaintext)

    def test_keyword_cipher_rejects_invalid_keys(self):
        with self.assertRaises(ValueError):
            encrypt_keyword("TEST", "BAD KEY")

    def test_rail_fence_matches_classic_example(self):
        plaintext = "WEAREDISCOVEREDFLEEATONCE"
        encrypted = encrypt_rail_fence(plaintext, 3)
        self.assertEqual(encrypted, "WECRLTEERDSOEEFEAOCAIVDEN")
        self.assertEqual(decrypt_rail_fence(encrypted, 3), plaintext)

    def test_rail_fence_preserves_spaces_and_punctuation(self):
        plaintext = "Meet me @ noon."
        self.assertEqual(decrypt_rail_fence(encrypt_rail_fence(plaintext, 4), 4), plaintext)

    def test_rail_fence_validates_rail_count(self):
        with self.assertRaises(ValueError):
            encrypt_rail_fence("TEST", 1)

    def test_polybius_matches_standard_square(self):
        encrypted = encrypt_polybius("HELLO WORLD")
        self.assertEqual(encrypted, "23 15 31 31 34 / 52 34 42 31 14")
        self.assertEqual(decrypt_polybius(encrypted), "HELLO WORLD")

    def test_polybius_supports_keyed_squares(self):
        square = build_square("CIPHER")
        self.assertTrue(square.startswith("CIPHER"))
        plaintext = "SECRET"
        self.assertEqual(decrypt_polybius(encrypt_polybius(plaintext, "CIPHER"), "CIPHER"), plaintext)

    def test_polybius_combines_i_and_j(self):
        encrypted = encrypt_polybius("JIG")
        self.assertEqual(decrypt_polybius(encrypted), "IIG")

    def test_columnar_transposition_round_trip_without_padding(self):
        plaintext = "WEAREDISCOVEREDFLEEATONCE"
        encrypted = encrypt_columnar(plaintext, "ZEBRAS")
        self.assertEqual(encrypted, "EVLNACDTESEAROFODEECWIREE")
        self.assertEqual(decrypt_columnar(encrypted, "ZEBRAS"), plaintext)

    def test_columnar_transposition_supports_repeated_key_letters(self):
        plaintext = "Meet me by the old oak."
        encrypted = encrypt_columnar(plaintext, "BALLOON")
        self.assertEqual(decrypt_columnar(encrypted, "BALLOON"), plaintext)

    def test_columnar_transposition_requires_a_key(self):
        with self.assertRaises(ValueError):
            encrypt_columnar("TEST", "")


if __name__ == "__main__":
    unittest.main()
