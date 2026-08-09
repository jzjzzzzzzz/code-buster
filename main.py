import argparse
from dataclasses import asdict, dataclass
import os
import re

from utils.preprocessing import preprocess
from utils.dictionary import is_usable_word, load_dictionary, segment_text
from utils.scoring import score_english

from ciphers.caesar import brute_force_caesar
from ciphers.affine import brute_force_affine
from ciphers.atbash import decrypt_atbash
from ciphers.vigenere import brute_force_vigenere
from ciphers.morse import decrypt_morse
from ciphers.baconian import decrypt_baconian
from ciphers.aristocrat import solve_aristocrat


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DICT_PATH = os.path.join(BASE_DIR, "wordlists", "english_words.txt")

ENGLISH_WORDS = load_dictionary(DICT_PATH)


@dataclass(frozen=True, slots=True)
class SolverResult:
    cipher: str
    key: str
    text: str
    score: float

    def to_dict(self) -> dict[str, str | float]:
        return asdict(self)


def is_valid_english(text: str) -> bool:
    words = text.split()
    if not words:
        return False

    valid = sum(1 for word in words if is_usable_word(word, ENGLISH_WORDS))
    if len(words) == 1:
        return valid == 1
    return valid >= 2 and valid / len(words) >= 0.35


def score_and_segment(text: str):
    clean = text.replace(" ", "")

    if ENGLISH_WORDS:
        segmented = segment_text(clean, ENGLISH_WORDS)
        score = score_english(segmented, ENGLISH_WORDS)
    else:
        segmented = text
        score = 0

    return segmented, score


def add_candidate(
    results: list[SolverResult],
    cipher: str,
    key: str,
    text: str,
    bonus: float = 0,
) -> None:
    segmented, score = score_and_segment(text)
    if is_valid_english(segmented):
        results.append(SolverResult(cipher, key, segmented, score + bonus))


def format_sentence(text: str) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        return ""

    text = text.lower()
    text = text[0].upper() + text[1:]
    if text[-1] not in ".!?":
        text += "."
    return text


def auto_solve(ciphertext: str, fast: bool = True) -> list[SolverResult]:
    results: list[SolverResult] = []

    for shift, text in brute_force_caesar(ciphertext):
        add_candidate(results, "Caesar", f"shift={shift}", text, bonus=5)

    for a, b, text in brute_force_affine(ciphertext):
        add_candidate(results, "Affine", f"a={a}, b={b}", text)

    atbash = decrypt_atbash(ciphertext)
    add_candidate(results, "Atbash", "-", atbash)

    letter_count = len(ciphertext.replace(" ", ""))
    if letter_count >= 8:
        max_key_length = 3 if letter_count <= 14 else (2 if fast else 3)
        max_candidates = None if letter_count <= 14 else (40 if fast else 150)
        for key, text in brute_force_vigenere(ciphertext, max_key_length, max_candidates):
            add_candidate(results, "Vigenere", f"key={key}", text)

    morse = decrypt_morse(ciphertext)
    if morse:
        add_candidate(results, "Morse", "-", morse)

    bacon = decrypt_baconian(ciphertext)
    if bacon:
        add_candidate(results, "Baconian", "-", bacon)

    if letter_count >= 20 and not fast:
        try:
            key, plain, score = solve_aristocrat(
                ciphertext,
                ENGLISH_WORDS,
                restarts=25,
                iterations=4000,
            )
            seg, dict_score = score_and_segment(plain)
            results.append(SolverResult("Aristocrat", key, seg, score + dict_score + 50))
        except Exception as exc:
            print("[Aristocrat Error]", exc)

    results.sort(key=lambda item: item.score, reverse=True)
    return results


def main():
    parser = argparse.ArgumentParser(description="Decode common Codebusters ciphers.")
    parser.add_argument("ciphertext", nargs="*", help="ciphertext to decode")
    parser.add_argument("--full", action="store_true", help="include slower Aristocrat search")
    parser.add_argument("--details", action="store_true", help="show top ranked candidates")
    args = parser.parse_args()

    if args.ciphertext:
        cipher = " ".join(args.ciphertext)
    else:
        print("Codebusters Decoder")
        print("=" * 50)
        cipher = input("Enter ciphertext:\n> ")

    cipher = preprocess(cipher)
    if not cipher.strip():
        print("Empty input.")
        return

    results = auto_solve(cipher, fast=not args.full)
    if not results:
        print("No likely sentence found.")
        return

    print(format_sentence(results[0].text))

    if args.details:
        print("\nTop 5 Results:\n")
        for result in results[:5]:
            print(f"[{result.cipher}] {result.key}")
            print(f"Score: {result.score:.2f}")
            print(format_sentence(result.text))
            print("-" * 50)


if __name__ == "__main__":
    main()
