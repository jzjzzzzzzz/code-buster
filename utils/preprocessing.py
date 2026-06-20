"""
utils/preprocessing.py

Text preprocessing utilities for the Codebusters Decoder.
"""

import re


def preprocess(text: str) -> str:
    """
    Normalize ciphertext for decoding.

    - Converts text to uppercase.
    - Keeps alphabetic characters and spaces.
    - Preserves Morse code symbols (., -, /).
    - Preserves Baconian symbols (A, B).
    - Removes all other punctuation.

    Args:
        text (str): Raw input ciphertext.

    Returns:
        str: Cleaned and normalized text.
    """
    if not text:
        return ""

    # Convert to uppercase
    text = text.upper()

    # Keep letters, spaces, and Morse/Baconian symbols
    text = re.sub(r"[^A-Z\s\.\-\/]", "", text)

    # Replace multiple spaces with a single space
    text = re.sub(r"\s+", " ", text).strip()

    return text