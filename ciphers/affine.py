from math import gcd
import string

ALPHABET = string.ascii_uppercase


def mod_inverse(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None


def decrypt_affine(ciphertext, a, b):
    inv_a = mod_inverse(a, 26)
    if inv_a is None:
        return ""
    result = ""
    for c in ciphertext:
        if c in ALPHABET:
            x = ALPHABET.index(c)
            result += ALPHABET[(inv_a * (x - b)) % 26]
        else:
            result += c
    return result


def brute_force_affine(ciphertext):
    for a in range(1, 26):
        if gcd(a, 26) == 1:
            for b in range(26):
                yield a, b, decrypt_affine(ciphertext, a, b)