from collections.abc import Iterator
from math import gcd

from ciphers.common import ALPHABET_SIZE, is_ascii_letter, letter_index


VALID_MULTIPLIERS = tuple(a for a in range(1, ALPHABET_SIZE) if gcd(a, ALPHABET_SIZE) == 1)


def mod_inverse(a: int, modulus: int) -> int | None:
    for x in range(1, modulus):
        if (a * x) % modulus == 1:
            return x
    return None


def _transform_character(character: str, a: int, b: int, decrypt: bool) -> str:
    if not is_ascii_letter(character):
        return character

    index = letter_index(character)
    if decrypt:
        inverse = mod_inverse(a, ALPHABET_SIZE)
        assert inverse is not None
        transformed = inverse * (index - b)
    else:
        transformed = a * index + b

    base = ord("A") if character.isupper() else ord("a")
    return chr(base + transformed % ALPHABET_SIZE)


def encrypt_affine(plaintext: str, a: int, b: int) -> str:
    """Encrypt *plaintext* with the affine key ``(a, b)``."""
    if a not in VALID_MULTIPLIERS:
        raise ValueError(f"a must be coprime with 26; choose one of {VALID_MULTIPLIERS}")
    return "".join(_transform_character(character, a, b, False) for character in plaintext)


def decrypt_affine(ciphertext: str, a: int, b: int) -> str:
    """Decrypt affine ciphertext, or return an empty string for an invalid key."""
    inv_a = mod_inverse(a, ALPHABET_SIZE)
    if inv_a is None:
        return ""
    return "".join(_transform_character(character, a, b, True) for character in ciphertext)


def brute_force_affine(ciphertext: str) -> Iterator[tuple[int, int, str]]:
    for a in VALID_MULTIPLIERS:
        for b in range(ALPHABET_SIZE):
            yield a, b, decrypt_affine(ciphertext, a, b)
