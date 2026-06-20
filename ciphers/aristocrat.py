"""
ciphers/aristocrat.py

Aristocrat (Simple Substitution Cipher) solver without quadgrams.
Uses hill climbing with English frequency and dictionary scoring.
"""

import random
import string
from typing import Tuple, Set
from collections import Counter

ALPHABET = string.ascii_uppercase

# English letter frequency (percentage)
ENGLISH_FREQ = {
    'E': 12.70, 'T': 9.06, 'A': 8.17, 'O': 7.51, 'I': 6.97,
    'N': 6.75, 'S': 6.33, 'H': 6.09, 'R': 5.99, 'D': 4.25,
    'L': 4.03, 'C': 2.78, 'U': 2.76, 'M': 2.41, 'W': 2.36,
    'F': 2.23, 'G': 2.02, 'Y': 1.97, 'P': 1.93, 'B': 1.49,
    'V': 0.98, 'K': 0.77, 'J': 0.15, 'X': 0.15, 'Q': 0.10, 'Z': 0.07
}


# ===============================
# Utility Functions
# ===============================
def decrypt_with_key(ciphertext: str, key: str) -> str:
    """
    Decrypt ciphertext using a substitution key.
    key: plaintext alphabet corresponding to ciphertext A-Z.
    """
    table = str.maketrans(ALPHABET, key)
    return ciphertext.translate(table)


def random_key() -> str:
    """Generate a random substitution key."""
    letters = list(ALPHABET)
    random.shuffle(letters)
    return ''.join(letters)


def swap_letters(key: str) -> str:
    """Swap two letters in the key to create a neighboring solution."""
    a, b = random.sample(range(26), 2)
    key_list = list(key)
    key_list[a], key_list[b] = key_list[b], key_list[a]
    return ''.join(key_list)


# ===============================
# Scoring Functions
# ===============================
def frequency_score(text: str) -> float:
    """Score text based on similarity to English letter frequencies."""
    letters = [c for c in text if c.isalpha()]
    if not letters:
        return float("-inf")

    counts = Counter(letters)
    length = len(letters)

    score = 0.0
    for letter, expected in ENGLISH_FREQ.items():
        observed = (counts.get(letter, 0) / length) * 100
        score -= abs(observed - expected)

    return score


def dictionary_score(text: str, dictionary: Set[str]) -> float:
    """Score text based on the number of valid English words."""
    words = text.split()
    score = 0.0
    for word in words:
        if word in dictionary:
            score += len(word) ** 2  # Reward longer words more
    return score


def combined_score(text: str, dictionary: Set[str]) -> float:
    """Combine frequency and dictionary scores."""
    return frequency_score(text) + 2 * dictionary_score(text, dictionary)


# ===============================
# Hill Climbing Solver
# ===============================
def hill_climb(ciphertext: str, dictionary: Set[str],
               iterations: int = 5000) -> Tuple[str, str, float]:
    """
    Perform hill climbing to find the best substitution key.
    Returns: (best_key, best_plaintext, best_score)
    """
    current_key = random_key()
    current_plain = decrypt_with_key(ciphertext, current_key)
    current_score = combined_score(current_plain, dictionary)

    best_key = current_key
    best_plain = current_plain
    best_score = current_score

    for _ in range(iterations):
        candidate_key = swap_letters(current_key)
        candidate_plain = decrypt_with_key(ciphertext, candidate_key)
        candidate_score = combined_score(candidate_plain, dictionary)

        if candidate_score > current_score:
            current_key = candidate_key
            current_score = candidate_score

            if candidate_score > best_score:
                best_key = candidate_key
                best_plain = candidate_plain
                best_score = candidate_score

    return best_key, best_plain, best_score


# ===============================
# Public API
# ===============================
def solve_aristocrat(ciphertext: str,
                     dictionary: Set[str],
                     restarts: int = 20,
                     iterations: int = 5000) -> Tuple[str, str, float]:
    """
    Solve an Aristocrat cipher using multiple hill-climbing restarts.

    Args:
        ciphertext (str): The encrypted text.
        dictionary (Set[str]): Set of English words.
        restarts (int): Number of random restarts.
        iterations (int): Iterations per restart.

    Returns:
        Tuple[str, str, float]: (best_key, plaintext, score)
    """
    ciphertext = ciphertext.upper()
    best_overall = ("", "", float("-inf"))

    for i in range(restarts):
        key, plaintext, score = hill_climb(
            ciphertext,
            dictionary,
            iterations
        )

        if score > best_overall[2]:
            best_overall = (key, plaintext, score)

    return best_overall