MORSE_CODE = {
    '.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D', '.': 'E',
    '..-.': 'F', '--.': 'G', '....': 'H', '..': 'I', '.---': 'J',
    '-.-': 'K', '.-..': 'L', '--': 'M', '-.': 'N', '---': 'O',
    '.--.': 'P', '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T',
    '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X', '-.--': 'Y',
    '--..': 'Z'
}


def decrypt_morse(ciphertext: str) -> str:
    if '.' not in ciphertext and '-' not in ciphertext:
        return ""
    words = ciphertext.split(' / ')
    decoded_words = []
    for word in words:
        letters = word.split()
        decoded_letters = [MORSE_CODE.get(l, '') for l in letters]
        decoded_words.append(''.join(decoded_letters))
    return ' '.join(decoded_words)