import string

ALPHABET = string.ascii_uppercase
REVERSED = ALPHABET[::-1]
MAPPING = dict(zip(ALPHABET, REVERSED))


def decrypt_atbash(ciphertext: str) -> str:
    return ''.join(MAPPING.get(c, c) for c in ciphertext)