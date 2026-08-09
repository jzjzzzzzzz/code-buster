from ciphers.common import ALPHABET_SIZE, is_ascii_letter, letter_index


def transform_atbash(text: str) -> str:
    """Apply the reciprocal Atbash transformation while preserving case."""
    transformed = []
    for character in text:
        if not is_ascii_letter(character):
            transformed.append(character)
            continue
        base = ord("A") if character.isupper() else ord("a")
        transformed.append(chr(base + ALPHABET_SIZE - 1 - letter_index(character)))
    return "".join(transformed)


def encrypt_atbash(plaintext: str) -> str:
    return transform_atbash(plaintext)


def decrypt_atbash(ciphertext: str) -> str:
    return transform_atbash(ciphertext)
