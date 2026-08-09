"""Rail fence transposition cipher."""


def _rail_pattern(length: int, rails: int) -> list[int]:
    if rails < 2:
        raise ValueError("rails must be at least 2")
    cycle = 2 * rails - 2
    return [min(position % cycle, cycle - position % cycle) for position in range(length)]


def encrypt_rail_fence(plaintext: str, rails: int) -> str:
    """Write text in a zigzag and read each rail from top to bottom."""
    pattern = _rail_pattern(len(plaintext), rails)
    rows = [[] for _ in range(rails)]
    for character, rail in zip(plaintext, pattern):
        rows[rail].append(character)
    return "".join("".join(row) for row in rows)


def decrypt_rail_fence(ciphertext: str, rails: int) -> str:
    """Reconstruct text encrypted by :func:`encrypt_rail_fence`."""
    pattern = _rail_pattern(len(ciphertext), rails)
    counts = [pattern.count(rail) for rail in range(rails)]

    rail_contents = []
    offset = 0
    for count in counts:
        rail_contents.append(iter(ciphertext[offset:offset + count]))
        offset += count

    return "".join(next(rail_contents[rail]) for rail in pattern)
