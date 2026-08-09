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


def decrypt_baconian(ciphertext: str, variant: str = "classic", strict: bool = False) -> str:
    """Decode Baconian text in classic 24-letter or modern 26-letter form."""
    mapping = _mapping_for(variant)
    filtered = ''.join(c for c in ciphertext.upper() if c in 'AB')
    if len(filtered) % 5 != 0:
        if strict:
            raise ValueError("Baconian input must contain a multiple of five A/B symbols")
        return ""

    result = []
    for i in range(0, len(filtered), 5):
        group = filtered[i:i + 5]
        if strict and group not in mapping:
            raise ValueError(f"invalid {variant} Baconian group: {group}")
        result.append(mapping.get(group, '?'))
    return ''.join(result)
