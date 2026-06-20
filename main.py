import argparse
import os
import re

from utils.preprocessing import preprocess
from utils.dictionary import load_dictionary, segment_text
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


def is_valid_english(text: str) -> bool:
    words = text.split()
    if not words:
        return False

    valid = sum(1 for word in words if word in ENGLISH_WORDS)
    long_valid = sum(1 for word in words if len(word) > 1 and word in ENGLISH_WORDS)
    return valid / len(words) >= 0.35 or long_valid >= 2


def score_and_segment(text: str):
    clean = text.replace(" ", "")

    if ENGLISH_WORDS:
        segmented = segment_text(clean, ENGLISH_WORDS)
        score = score_english(segmented, ENGLISH_WORDS)
    else:
        segmented = text
        score = 0

    return segmented, score


def format_sentence(text: str) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        return ""

    text = text.lower()
    text = text[0].upper() + text[1:]
    if text[-1] not in ".!?":
        text += "."
    return text


def auto_solve(ciphertext: str, fast: bool = True):
    results = []

    for shift, text in brute_force_caesar(ciphertext):
        seg, score = score_and_segment(text)
        if is_valid_english(seg):
            results.append(("Caesar", f"shift={shift}", seg, score + 5))

    for a, b, text in brute_force_affine(ciphertext):
        seg, score = score_and_segment(text)
        if is_valid_english(seg):
            results.append(("Affine", f"a={a}, b={b}", seg, score))

    atbash = decrypt_atbash(ciphertext)
    seg, score = score_and_segment(atbash)
    if is_valid_english(seg):
        results.append(("Atbash", "-", seg, score))

    letter_count = len(ciphertext.replace(" ", ""))
    if letter_count >= 8:
        max_key_length = 3 if letter_count <= 14 else (2 if fast else 3)
        max_candidates = None if letter_count <= 14 else (40 if fast else 150)
        for key, text in brute_force_vigenere(ciphertext, max_key_length, max_candidates):
            seg, score = score_and_segment(text)
            if is_valid_english(seg):
                results.append(("Vigenere", f"key={key}", seg, score))

    morse = decrypt_morse(ciphertext)
    if morse:
        seg, score = score_and_segment(morse)
        if is_valid_english(seg):
            results.append(("Morse", "-", seg, score))

    bacon = decrypt_baconian(ciphertext)
    if bacon:
        seg, score = score_and_segment(bacon)
        if is_valid_english(seg):
            results.append(("Baconian", "-", seg, score))

    if letter_count >= 20 and not fast:
        try:
            key, plain, score = solve_aristocrat(
                ciphertext,
                ENGLISH_WORDS,
                restarts=25,
                iterations=4000,
            )
            seg, dict_score = score_and_segment(plain)
            results.append(("Aristocrat", "ARISTOCRAT", seg, score + dict_score + 50))
        except Exception as exc:
            print("[Aristocrat Error]", exc)

    results.sort(key=lambda item: item[3], reverse=True)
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

    print(format_sentence(results[0][2]))

    if args.details:
        print("\nTop 5 Results:\n")
        for cipher_type, key, text, score in results[:5]:
            print(f"[{cipher_type}] {key}")
            print(f"Score: {score:.2f}")
            print(format_sentence(text))
            print("-" * 50)


if __name__ == "__main__":
    main()
