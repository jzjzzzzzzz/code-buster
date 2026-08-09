from collections import Counter
import re
from typing import Set

# ===============================
# 📊 English letter frequency
# ===============================
ENGLISH_FREQ = {
    'E': 12.70, 'T': 9.06, 'A': 8.17, 'O': 7.51, 'I': 6.97,
    'N': 6.75, 'S': 6.33, 'H': 6.09, 'R': 5.99, 'D': 4.25,
    'L': 4.03, 'C': 2.78, 'U': 2.76, 'M': 2.41, 'W': 2.36,
    'F': 2.23, 'G': 2.02, 'Y': 1.97, 'P': 1.93, 'B': 1.49,
    'V': 0.98, 'K': 0.77, 'J': 0.15, 'X': 0.15, 'Q': 0.10, 'Z': 0.07
}

COMMON_BIGRAMS = {
    "TH", "HE", "IN", "ER", "AN", "RE", "ON", "AT", "EN", "ND",
    "TI", "ES", "OR", "TE", "OF", "ED", "IS", "IT", "AL", "AR",
}
COMMON_TRIGRAMS = {
    "THE", "AND", "ING", "HER", "ERE", "ENT", "THA", "NTH", "WAS", "ETH",
}


def extract_words(text: str) -> list[str]:
    """Extract uppercase ASCII words without surrounding punctuation."""
    return re.findall(r"[A-Z]+", text.upper())


# ===============================
# 📊 Frequency scoring
# ===============================
def frequency_score(text: str) -> float:
    letters = [c for c in text.upper() if c.isalpha()]
    if not letters:
        return float("-inf")

    counts = Counter(letters)
    length = len(letters)

    score = 0.0
    for letter, expected in ENGLISH_FREQ.items():
        observed = (counts.get(letter, 0) / length) * 100
        score -= abs(observed - expected)

    return score


# ===============================
# 📚 Dictionary scoring
# ===============================
def dictionary_score(text: str, dictionary: Set[str]) -> float:
    words = extract_words(text)

    score = 0.0
    for w in words:
        if w in dictionary:
            score += len(w) ** 2

    return score


def ngram_score(text: str) -> float:
    """Reward frequent English bigrams and trigrams."""
    letters = "".join(extract_words(text))
    bigrams = (letters[index:index + 2] for index in range(len(letters) - 1))
    trigrams = (letters[index:index + 3] for index in range(len(letters) - 2))
    return (
        sum(1.5 for gram in bigrams if gram in COMMON_BIGRAMS)
        + sum(3.0 for gram in trigrams if gram in COMMON_TRIGRAMS)
    )


# ===============================
# 🚨 ANTI-GARBAGE PENALTY (IMPORTANT FIX)
# ===============================
def penalty_score(text: str) -> float:
    bad_patterns = ["QW", "WX", "ZX", "QZ", "JQ", "ZQ"]

    score = 0

    normalized = text.upper()
    for p in bad_patterns:
        if p in normalized:
            score -= 10

    letters = [c for c in text if c.isalpha()]
    if letters:
        unique_ratio = len(set(letters)) / len(letters)
        if unique_ratio > 0.9:
            score -= 15

    words = extract_words(text)
    stray_letters = [word for word in words if len(word) == 1 and word not in {"A", "I"}]
    score -= 20 * len(stray_letters)

    return score


# ===============================
# 🧠 FINAL SCORING FUNCTION
# ===============================
def score_english(text: str, dictionary: Set[str]) -> float:
    freq = frequency_score(text)
    dict_score = dictionary_score(text, dictionary)
    pattern_score = ngram_score(text)
    penalty = penalty_score(text)

    return freq + 2 * dict_score + pattern_score + penalty
