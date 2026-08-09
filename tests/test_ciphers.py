import unittest

from ciphers.affine import decrypt_affine
from ciphers.atbash import decrypt_atbash
from ciphers.baconian import decrypt_baconian
from ciphers.caesar import decrypt_caesar
from ciphers.morse import decrypt_morse
from ciphers.vigenere import decrypt_vigenere


class CipherDecoderTests(unittest.TestCase):
    def test_caesar(self):
        self.assertEqual(decrypt_caesar("KHOOR ZRUOG", 3), "HELLO WORLD")

    def test_caesar_preserves_case_and_punctuation(self):
        self.assertEqual(decrypt_caesar("Khoor, Zruog!", 3), "Hello, World!")

    def test_affine(self):
        self.assertEqual(decrypt_affine("IHHWVC SWFRCP", 5, 8), "AFFINE CIPHER")

    def test_atbash(self):
        self.assertEqual(decrypt_atbash("SVOOL DLIOW"), "HELLO WORLD")

    def test_vigenere(self):
        self.assertEqual(decrypt_vigenere("LXFOPVEFRNHR", "LEMON"), "ATTACKATDAWN")

    def test_morse(self):
        self.assertEqual(decrypt_morse(".... . .-.. .-.. --- / .-- --- .-. .-.. -.."), "HELLO WORLD")

    def test_baconian(self):
        self.assertEqual(decrypt_baconian("AABBB AABAA ABABA ABABA ABBAB"), "HELLO")


if __name__ == "__main__":
    unittest.main()
