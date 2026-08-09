"""Shared helpers for classical alphabet ciphers."""

import string


ALPHABET = string.ascii_uppercase
ALPHABET_SIZE = len(ALPHABET)


def is_ascii_letter(character: str) -> bool:
    """Return whether *character* is an ASCII letter."""
    return len(character) == 1 and character.upper() in ALPHABET


def letter_index(character: str) -> int:
    """Return a zero-based, case-independent alphabet index."""
    if not is_ascii_letter(character):
        raise ValueError(f"not an ASCII letter: {character!r}")
    return ord(character.upper()) - ord("A")


def shift_letter(character: str, shift: int) -> str:
    """Shift one ASCII letter while preserving its original case."""
    if not is_ascii_letter(character):
        return character

    base = ord("A") if character.isupper() else ord("a")
    return chr(base + (ord(character) - base + shift) % ALPHABET_SIZE)
