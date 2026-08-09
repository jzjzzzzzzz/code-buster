from collections.abc import Iterator
from itertools import product

from ciphers.common import ALPHABET, is_ascii_letter, letter_index, shift_letter
from utils.scoring import frequency_score


def normalize_key(key: str) -> str:
    """Return an uppercase Vigenere key or raise for invalid input."""
    if not key or any(not is_ascii_letter(character) for character in key):
        raise ValueError("Vigenere key must contain one or more ASCII letters")
    return key.upper()


def _transform_vigenere(text: str, key: str, direction: int) -> str:
    normalized_key = normalize_key(key)
    key_indices = [letter_index(character) for character in normalized_key]
    key_position = 0
    result = []
    for character in text:
        if is_ascii_letter(character):
            shift = key_indices[key_position % len(normalized_key)]
            result.append(shift_letter(character, direction * shift))
            key_position += 1
        else:
            result.append(character)
    return "".join(result)


def encrypt_vigenere(plaintext: str, key: str) -> str:
    """Encrypt Vigenere text while preserving case and non-letters."""
    return _transform_vigenere(plaintext, key, 1)


def decrypt_vigenere(ciphertext: str, key: str) -> str:
    """Decrypt Vigenere text while preserving case and non-letters."""
    return _transform_vigenere(ciphertext, key, -1)


def brute_force_vigenere(
    ciphertext: str,
    max_key_length: int = 3,
    max_candidates: int | None = 100,
) -> Iterator[tuple[str, str]]:
    if max_key_length < 1:
        raise ValueError("max_key_length must be at least 1")
    if max_candidates is not None and max_candidates < 1:
        raise ValueError("max_candidates must be positive or None")

    candidates = []
    for length in range(1, max_key_length + 1):
        for key_tuple in product(ALPHABET, repeat=length):
            key = ''.join(key_tuple)
            decrypted = decrypt_vigenere(ciphertext, key)
            if max_candidates is None:
                yield key, decrypted
                continue
            candidates.append((frequency_score(decrypted), key, decrypted))

    if max_candidates is None:
        return

    candidates.sort(reverse=True, key=lambda item: item[0])
    for _, key, decrypted in candidates[:max_candidates]:
        yield key, decrypted
