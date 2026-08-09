"""Keyword substitution cipher."""

from ciphers.common import ALPHABET, is_ascii_letter


def keyed_alphabet(keyword: str) -> str:
    """Build a substitution alphabet from a de-duplicated keyword."""
    if not keyword or any(not is_ascii_letter(character) for character in keyword):
        raise ValueError("keyword must contain one or more ASCII letters")

    ordered_letters = dict.fromkeys(keyword.upper() + ALPHABET)
    return "".join(ordered_letters)


def _translate(text: str, source: str, target: str) -> str:
    table = str.maketrans(source + source.lower(), target + target.lower())
    return text.translate(table)


def encrypt_keyword(plaintext: str, keyword: str) -> str:
    """Encrypt text using a keyed substitution alphabet."""
    return _translate(plaintext, ALPHABET, keyed_alphabet(keyword))


def decrypt_keyword(ciphertext: str, keyword: str) -> str:
    """Decrypt text using a keyed substitution alphabet."""
    return _translate(ciphertext, keyed_alphabet(keyword), ALPHABET)
