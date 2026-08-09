"""
utils/dictionary.py

Dictionary utilities for loading English words and performing
word segmentation for the Codebusters Decoder.
"""

import os
from typing import Set


COMMON_SHORT_WORDS = {
    "A", "I",
    "AM", "AN", "AS", "AT", "BE", "BY", "DO", "GO", "HE", "IF", "IN",
    "IS", "IT", "ME", "MY", "NO", "OF", "ON", "OR", "SO", "TO", "UP",
    "US", "WE",
    "AND", "ANY", "ARE", "ARM", "ART", "BAD", "BAG", "BAR", "BAT", "BED",
    "BEE", "BIG", "BIT", "BOY", "BUS", "BUT", "CAN", "CAR", "CAT", "COW",
    "DAY", "DID", "DOG", "EAR", "EAT", "END", "FAR", "FAT", "FEW", "FIG",
    "FLY", "FOR", "FOX", "FUN", "GET", "GOD", "GOT", "GUM", "HAD", "HAS",
    "HAT", "HEN", "HER", "HIM", "HIS", "HOT", "HOW", "ICE", "ILL", "ITS",
    "JOB", "JOY", "KEY", "LAW", "LEG", "LET", "LIE", "LOG", "LOT", "LOW",
    "MAN", "MAP", "MAY", "MEN", "MOM", "NEW", "NOD", "NOT", "NOW", "ODD",
    "OFF", "OLD", "ONE", "OUR", "OUT", "OWN", "PEN", "PET", "RAN", "RED",
    "RUN", "SAD", "SAW", "SAY", "SEA", "SEE", "SET", "SHE", "SIR", "SIT",
    "SKY", "SUN", "THE", "TIN", "TOP", "TOY", "TRY", "TWO", "USE", "WAR",
    "WAS", "WAY", "WHO", "WHY", "WIN", "YES", "YOU",
}


def is_usable_word(word: str, dictionary: Set[str]) -> bool:
    if len(word) <= 3:
        return word in COMMON_SHORT_WORDS
    return word in dictionary


def load_dictionary(
    filepath: str | os.PathLike[str],
    min_length: int = 1,
    max_length: int | None = None,
) -> Set[str]:
    """
    Load English words from a text file into a set.

    Each line in the file should contain a single word.

    Args:
        filepath (str): Path to the dictionary file.

    Returns:
        Set[str]: A set of uppercase English words.
    """
    if min_length < 1 or (max_length is not None and max_length < min_length):
        raise ValueError("dictionary length bounds are invalid")
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Dictionary file not found: {filepath}")

    words = set()
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            word = line.partition("#")[0].strip().upper()
            within_max = max_length is None or len(word) <= max_length
            if word.isascii() and word.isalpha() and len(word) >= min_length and within_max:
                words.add(word)

    return words


def segment_text(text: str, dictionary: Set[str], max_word_length: int = 20) -> str:
    """
    Segment a continuous string into English words using dynamic programming.

    Args:
        text (str): Input text without spaces.
        dictionary (Set[str]): Set of valid English words.
        max_word_length (int): Maximum length of words to consider.

    Returns:
        str: Segmented text with spaces inserted.
    """
    text = text.upper()
    n = len(text)
    if not text:
        return ""
    if max_word_length < 1:
        raise ValueError("max_word_length must be at least 1")

    # dp[i] = (score, segmentation up to position i). Unknown single letters
    # are allowed with a penalty so useful partial sentences still print cleanly.
    dp = [(float("-inf"), "") for _ in range(n + 1)]
    dp[0] = (0, "")

    for i in range(1, n + 1):
        best_score = float("-inf")
        best_segmentation = ""

        for j in range(max(0, i - max_word_length), i):
            word = text[j:i]
            previous_score, previous_text = dp[j]
            if previous_score == float("-inf"):
                continue

            if is_usable_word(word, dictionary):
                score = previous_score + len(word) ** 2
            elif i - j == 1:
                score = previous_score - 5
            else:
                continue

            segmentation = (previous_text + " " + word).strip()
            if score > best_score:
                best_score = score
                best_segmentation = segmentation

        if best_score != float("-inf"):
            dp[i] = (best_score, best_segmentation)

    if dp[n][0] == float("-inf"):
        return text

    # Join consecutive unknown letters so partially solved text stays readable.
    merged_tokens = []
    unknown_run = []
    for token in dp[n][1].split():
        if len(token) == 1 and not is_usable_word(token, dictionary):
            unknown_run.append(token)
            continue
        if unknown_run:
            merged_tokens.append("".join(unknown_run))
            unknown_run = []
        merged_tokens.append(token)
    if unknown_run:
        merged_tokens.append("".join(unknown_run))
    return " ".join(merged_tokens)
