"""Keyword-based columnar transposition cipher."""


def _column_order(keyword: str) -> list[int]:
    if not keyword or any(character.isspace() for character in keyword):
        raise ValueError("columnar keyword must be non-empty and contain no whitespace")
    normalized = keyword.upper()
    return sorted(range(len(normalized)), key=lambda index: (normalized[index], index))


def encrypt_columnar(plaintext: str, keyword: str) -> str:
    """Write plaintext in rows and read columns in keyword order."""
    width = len(_column_order(keyword))
    return "".join(
        plaintext[column::width]
        for column in _column_order(keyword)
    )


def decrypt_columnar(ciphertext: str, keyword: str) -> str:
    """Decrypt an unpadded columnar transposition."""
    order = _column_order(keyword)
    width = len(order)
    full_rows, long_columns = divmod(len(ciphertext), width)
    column_lengths = [full_rows + (column < long_columns) for column in range(width)]

    columns = [""] * width
    offset = 0
    for column in order:
        length = column_lengths[column]
        columns[column] = ciphertext[offset:offset + length]
        offset += length

    rows = []
    for row in range(full_rows + bool(long_columns)):
        rows.extend(columns[column][row] for column in range(width) if row < len(columns[column]))
    return "".join(rows)
