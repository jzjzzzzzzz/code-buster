"""Five-by-five Polybius square cipher."""

from ciphers.common import ALPHABET, is_ascii_letter


SQUARE_ALPHABET = ALPHABET.replace("J", "")


def build_square(keyword: str = "") -> str:
    """Return a 25-letter square, optionally reordered by *keyword*."""
    if any(not is_ascii_letter(character) for character in keyword):
        raise ValueError("Polybius keyword may contain only ASCII letters")
    seed = keyword.upper().replace("J", "I") + SQUARE_ALPHABET
    return "".join(dict.fromkeys(seed))


def encrypt_polybius(
    plaintext: str,
    keyword: str = "",
    separator: str = " ",
    word_separator: str = " / ",
) -> str:
    """Encode letters as row-column coordinate pairs from 11 through 55."""
    square = build_square(keyword)
    encoded_words = []
    for word in plaintext.upper().split():
        pairs = []
        for character in word.replace("J", "I"):
            if character not in square:
                raise ValueError(f"unsupported Polybius character: {character!r}")
            index = square.index(character)
            pairs.append(f"{index // 5 + 1}{index % 5 + 1}")
        encoded_words.append(separator.join(pairs))
    return word_separator.join(encoded_words)


def decrypt_polybius(ciphertext: str, keyword: str = "") -> str:
    """Decode row-column coordinate pairs, preserving slash-delimited words."""
    square = build_square(keyword)
    decoded_words = []
    for word in ciphertext.split("/"):
        decoded = []
        for pair in word.split():
            if len(pair) != 2 or any(digit not in "12345" for digit in pair):
                raise ValueError(f"invalid Polybius coordinate: {pair!r}")
            row, column = (int(digit) - 1 for digit in pair)
            decoded.append(square[row * 5 + column])
        decoded_words.append("".join(decoded))
    return " ".join(decoded_words)
