import unittest

from ciphers.affine import decrypt_affine, encrypt_affine
from ciphers.atbash import decrypt_atbash, encrypt_atbash
from ciphers.baconian import decrypt_baconian, encrypt_baconian
from ciphers.caesar import decrypt_caesar, encrypt_caesar
from ciphers.morse import decrypt_morse, encrypt_morse
from ciphers.vigenere import decrypt_vigenere, encrypt_vigenere


class CipherDecoderTests(unittest.TestCase):
    def test_caesar(self):
        self.assertEqual(decrypt_caesar("KHOOR ZRUOG", 3), "HELLO WORLD")

    def test_caesar_preserves_case_and_punctuation(self):
        self.assertEqual(decrypt_caesar("Khoor, Zruog!", 3), "Hello, World!")

    def test_caesar_round_trip(self):
        plaintext = "Meet me at 9!"
        encrypted = encrypt_caesar(plaintext, 29)
        self.assertEqual(encrypted, "Phhw ph dw 9!")
        self.assertEqual(decrypt_caesar(encrypted, 29), plaintext)

    def test_affine(self):
        self.assertEqual(decrypt_affine("IHHWVC SWFRCP", 5, 8), "AFFINE CIPHER")

    def test_affine_round_trip_preserves_case(self):
        plaintext = "Affine Cipher!"
        encrypted = encrypt_affine(plaintext, 5, 8)
        self.assertEqual(encrypted, "Ihhwvc Swfrcp!")
        self.assertEqual(decrypt_affine(encrypted, 5, 8), plaintext)

    def test_affine_rejects_non_invertible_key(self):
        with self.assertRaises(ValueError):
            encrypt_affine("TEST", 2, 3)
        self.assertEqual(decrypt_affine("TEST", 2, 3), "")

    def test_atbash(self):
        self.assertEqual(decrypt_atbash("SVOOL DLIOW"), "HELLO WORLD")

    def test_atbash_is_reciprocal_and_preserves_case(self):
        plaintext = "Hello, World!"
        encrypted = encrypt_atbash(plaintext)
        self.assertEqual(encrypted, "Svool, Dliow!")
        self.assertEqual(decrypt_atbash(encrypted), plaintext)

    def test_vigenere(self):
        self.assertEqual(decrypt_vigenere("LXFOPVEFRNHR", "LEMON"), "ATTACKATDAWN")

    def test_vigenere_preserves_case_and_skips_punctuation(self):
        self.assertEqual(decrypt_vigenere("Lxfopv, ef rnhr!", "lemon"), "Attack, at dawn!")

    def test_vigenere_rejects_invalid_keys(self):
        for key in ("", "A B", "123"):
            with self.subTest(key=key), self.assertRaises(ValueError):
                decrypt_vigenere("TEST", key)

    def test_vigenere_round_trip(self):
        plaintext = "Attack, at dawn!"
        encrypted = encrypt_vigenere(plaintext, "LEMON")
        self.assertEqual(encrypted, "Lxfopv, ef rnhr!")
        self.assertEqual(decrypt_vigenere(encrypted, "LEMON"), plaintext)

    def test_morse(self):
        self.assertEqual(decrypt_morse(".... . .-.. .-.. --- / .-- --- .-. .-.. -.."), "HELLO WORLD")

    def test_morse_decodes_numbers_and_punctuation(self):
        self.assertEqual(decrypt_morse("-.-. --- -.. . / -... ..- ... - . .-. / ..--- ----- ..--- -.... -.-.--"), "CODE BUSTER 2026!")

    def test_morse_accepts_compact_slashes_and_marks_unknown_tokens(self):
        self.assertEqual(decrypt_morse("... --- .../... ..--"), "SOS S?")

    def test_morse_round_trip(self):
        plaintext = "Code Buster 2026!"
        encrypted = encrypt_morse(plaintext)
        self.assertEqual(decrypt_morse(encrypted), plaintext.upper())

    def test_morse_rejects_unsupported_characters(self):
        with self.assertRaises(ValueError):
            encrypt_morse("HELLO ☃")

    def test_baconian(self):
        self.assertEqual(decrypt_baconian("AABBB AABAA ABABA ABABA ABBAB"), "HELLO")

    def test_baconian_supports_modern_twenty_six_letter_variant(self):
        self.assertEqual(decrypt_baconian("ABAAB BABAB", variant="modern"), "JV")
        self.assertEqual(decrypt_baconian("ABAAB BABAB", variant="classic"), "KX")

    def test_baconian_strict_mode_rejects_bad_groups(self):
        with self.assertRaises(ValueError):
            decrypt_baconian("BBAAA", strict=True)
        with self.assertRaises(ValueError):
            decrypt_baconian("AAAA", strict=True)

    def test_baconian_round_trip_preserves_word_boundaries(self):
        plaintext = "HELLO WORLD"
        encrypted = encrypt_baconian(plaintext)
        self.assertEqual(decrypt_baconian(encrypted, strict=True), plaintext)

    def test_classic_baconian_combines_i_j_and_u_v(self):
        encrypted = encrypt_baconian("JIVE")
        self.assertEqual(decrypt_baconian(encrypted), "IIUE")
        modern = encrypt_baconian("JIVE", variant="modern")
        self.assertEqual(decrypt_baconian(modern, variant="modern"), "JIVE")


if __name__ == "__main__":
    unittest.main()
