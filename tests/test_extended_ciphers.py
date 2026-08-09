import unittest

from ciphers.keyword import decrypt_keyword, encrypt_keyword, keyed_alphabet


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


if __name__ == "__main__":
    unittest.main()
