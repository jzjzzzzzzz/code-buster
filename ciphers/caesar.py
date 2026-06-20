import string

ALPHABET = string.ascii_uppercase


def decrypt_caesar(ciphertext: str, shift: int) -> str:
    result = ""
    for c in ciphertext:
        if c in ALPHABET:
            result += ALPHABET[(ALPHABET.index(c) - shift) % 26]
        else:
            result += c
    return result


def brute_force_caesar(ciphertext: str):
    for shift in range(26):
        yield shift, decrypt_caesar(ciphertext, shift)