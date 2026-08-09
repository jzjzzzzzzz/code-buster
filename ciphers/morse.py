import re


MORSE_CODE = {
    '.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D', '.': 'E',
    '..-.': 'F', '--.': 'G', '....': 'H', '..': 'I', '.---': 'J',
    '-.-': 'K', '.-..': 'L', '--': 'M', '-.': 'N', '---': 'O',
    '.--.': 'P', '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T',
    '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X', '-.--': 'Y',
    '--..': 'Z',
    '-----': '0', '.----': '1', '..---': '2', '...--': '3', '....-': '4',
    '.....': '5', '-....': '6', '--...': '7', '---..': '8', '----.': '9',
    '.-.-.-': '.', '--..--': ',', '..--..': '?', '.----.': "'",
    '-.-.--': '!', '-..-.': '/', '-.--.': '(', '-.--.-': ')',
    '.-...': '&', '---...': ':', '-.-.-.': ';', '-...-': '=',
    '.-.-.': '+', '-....-': '-', '..--.-': '_', '.-..-.': '"',
    '...-..-': '$', '.--.-.': '@',
}
TEXT_TO_MORSE = {character: code for code, character in MORSE_CODE.items()}


def encrypt_morse(
    plaintext: str,
    letter_separator: str = " ",
    word_separator: str = " / ",
) -> str:
    """Encode text as International Morse code.

    Unsupported non-whitespace characters raise ``ValueError`` instead of being
    silently discarded.
    """
    encoded_words = []
    for word in re.findall(r"\S+", plaintext.upper()):
        try:
            encoded_words.append(letter_separator.join(TEXT_TO_MORSE[character] for character in word))
        except KeyError as exc:
            raise ValueError(f"unsupported Morse character: {exc.args[0]!r}") from None
    return word_separator.join(encoded_words)


def decrypt_morse(ciphertext: str) -> str:
    """Decode International Morse with slash or wide-space word separators."""
    if '.' not in ciphertext and '-' not in ciphertext:
        return ""

    words = re.split(r"\s*/\s*|\s{3,}", ciphertext.strip())
    decoded_words = []
    for word in words:
        letters = word.split()
        decoded_letters = [MORSE_CODE.get(letter, '?') for letter in letters]
        decoded_words.append(''.join(decoded_letters))
    return ' '.join(decoded_words)
