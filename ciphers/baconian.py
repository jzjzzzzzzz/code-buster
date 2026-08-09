import string


BACONIAN_CLASSIC = {
    'AAAAA': 'A', 'AAAAB': 'B', 'AAABA': 'C', 'AAABB': 'D',
    'AABAA': 'E', 'AABAB': 'F', 'AABBA': 'G', 'AABBB': 'H',
    'ABAAA': 'I', 'ABAAB': 'K', 'ABABA': 'L', 'ABABB': 'M',
    'ABBAA': 'N', 'ABBAB': 'O', 'ABBBA': 'P', 'ABBBB': 'Q',
    'BAAAA': 'R', 'BAAAB': 'S', 'BAABA': 'T', 'BAABB': 'U',
    'BABAA': 'W', 'BABAB': 'X', 'BABBA': 'Y', 'BABBB': 'Z'
}
BACONIAN_MODERN = {
    format(index, "05b").translate(str.maketrans("01", "AB")): letter
    for index, letter in enumerate(string.ascii_uppercase)
}
BACONIAN_VARIANTS = {
    "classic": BACONIAN_CLASSIC,
    "modern": BACONIAN_MODERN,
}

# Backwards-compatible name for callers that imported the original table.
BACONIAN = BACONIAN_CLASSIC


def _mapping_for(variant: str) -> dict[str, str]:
    try:
        return BACONIAN_VARIANTS[variant.lower()]
    except KeyError:
        choices = ", ".join(BACONIAN_VARIANTS)
        raise ValueError(f"unknown Baconian variant {variant!r}; choose {choices}") from None


def encrypt_baconian(
    plaintext: str,
    variant: str = "classic",
    separator: str = " ",
    word_separator: str = " / ",
) -> str:
    """Encode plaintext with visible A/B Baconian symbols."""
    mapping = _mapping_for(variant)
    reverse_mapping = {letter: group for group, letter in mapping.items()}
    encoded_words = []

    for word in plaintext.upper().split():
        encoded_letters = []
        for letter in word:
            if variant.lower() == "classic":
                letter = {"J": "I", "V": "U"}.get(letter, letter)
            if letter not in reverse_mapping:
                raise ValueError(f"unsupported Baconian character: {letter!r}")
            encoded_letters.append(reverse_mapping[letter])
        encoded_words.append(separator.join(encoded_letters))
    return word_separator.join(encoded_words)


def _decode_stream(stream: str, mapping: dict[str, str], variant: str, strict: bool) -> str:
    filtered = ''.join(character for character in stream.upper() if character in 'AB')
    if len(filtered) % 5 != 0:
        if strict:
            raise ValueError("Baconian input must contain a multiple of five A/B symbols")
        return ""

    result = []
    for index in range(0, len(filtered), 5):
        group = filtered[index:index + 5]
        if strict and group not in mapping:
            raise ValueError(f"invalid {variant} Baconian group: {group}")
        result.append(mapping.get(group, '?'))
    return ''.join(result)


def decrypt_baconian(ciphertext: str, variant: str = "classic", strict: bool = False) -> str:
    """Decode Baconian text in classic 24-letter or modern 26-letter form."""
    mapping = _mapping_for(variant)
    words = ciphertext.split('/')
    return ' '.join(_decode_stream(word, mapping, variant, strict) for word in words)
