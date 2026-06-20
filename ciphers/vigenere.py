import string
from itertools import product
from utils.scoring import frequency_score

ALPHABET = string.ascii_uppercase


def decrypt_vigenere(ciphertext: str, key: str) -> str:
    result = ""
    key_indices = [ALPHABET.index(k) for k in key]
    key_position = 0
    for c in ciphertext:
        if c in ALPHABET:
            shift = key_indices[key_position % len(key)]
            result += ALPHABET[(ALPHABET.index(c) - shift) % 26]
            key_position += 1
        else:
            result += c
    return result


def brute_force_vigenere(ciphertext: str, max_key_length: int = 3, max_candidates: int | None = 100):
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
