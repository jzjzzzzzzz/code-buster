from collections.abc import Iterator

from ciphers.common import shift_letter


def encrypt_caesar(plaintext: str, shift: int) -> str:
    """Encrypt text with a Caesar shift."""
    return "".join(shift_letter(character, shift) for character in plaintext)


def decrypt_caesar(ciphertext: str, shift: int) -> str:
    """Decrypt text shifted by *shift*, preserving case and punctuation."""
    return "".join(shift_letter(character, -shift) for character in ciphertext)


def brute_force_caesar(ciphertext: str) -> Iterator[tuple[int, str]]:
    for shift in range(26):
        yield shift, decrypt_caesar(ciphertext, shift)
