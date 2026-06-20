BACONIAN = {
    'AAAAA': 'A', 'AAAAB': 'B', 'AAABA': 'C', 'AAABB': 'D',
    'AABAA': 'E', 'AABAB': 'F', 'AABBA': 'G', 'AABBB': 'H',
    'ABAAA': 'I', 'ABAAB': 'K', 'ABABA': 'L', 'ABABB': 'M',
    'ABBAA': 'N', 'ABBAB': 'O', 'ABBBA': 'P', 'ABBBB': 'Q',
    'BAAAA': 'R', 'BAAAB': 'S', 'BAABA': 'T', 'BAABB': 'U',
    'BABAA': 'W', 'BABAB': 'X', 'BABBA': 'Y', 'BABBB': 'Z'
}


def decrypt_baconian(ciphertext: str) -> str:
    filtered = ''.join(c for c in ciphertext.upper() if c in 'AB')
    if len(filtered) % 5 != 0:
        return ""
    result = ""
    for i in range(0, len(filtered), 5):
        result += BACONIAN.get(filtered[i:i + 5], '?')
    return result