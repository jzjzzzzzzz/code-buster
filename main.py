import argparse
from dataclasses import asdict, dataclass
import json
import os
from pathlib import Path
import re

from utils.preprocessing import preprocess
from utils.dictionary import is_usable_word, load_dictionary, segment_text
from utils.scoring import score_english

from ciphers.caesar import brute_force_caesar, decrypt_caesar, encrypt_caesar
from ciphers.affine import brute_force_affine, decrypt_affine, encrypt_affine
from ciphers.atbash import decrypt_atbash, encrypt_atbash
from ciphers.vigenere import brute_force_vigenere, decrypt_vigenere, encrypt_vigenere
from ciphers.morse import decrypt_morse, encrypt_morse
from ciphers.baconian import decrypt_baconian, encrypt_baconian
from ciphers.aristocrat import solve_aristocrat
from ciphers.columnar import decrypt_columnar, encrypt_columnar
from ciphers.keyword import decrypt_keyword, encrypt_keyword
from ciphers.polybius import decrypt_polybius, encrypt_polybius
from ciphers.rail_fence import decrypt_rail_fence, encrypt_rail_fence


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


CODEC_NAMES = (
    "auto", "caesar", "affine", "atbash", "vigenere", "morse",
    "baconian", "keyword", "rail-fence", "polybius", "columnar",
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Decode common Codebusters ciphers.")
    parser.add_argument("ciphertext", nargs="*", help="ciphertext to decode")
    parser.add_argument("--cipher", choices=CODEC_NAMES, default="auto", help="cipher family (default: auto)")
    parser.add_argument("--encode", action="store_true", help="encode instead of decode")
    parser.add_argument("--key", help="keyword for Vigenere, keyword, Polybius, or columnar")
    parser.add_argument("--shift", type=int, help="Caesar shift")
    parser.add_argument("--a", type=int, help="Affine multiplicative key")
    parser.add_argument("--b", type=int, help="Affine additive key")
    parser.add_argument("--rails", type=int, help="rail count for rail-fence")
    parser.add_argument("--variant", choices=("classic", "modern"), default="classic", help="Baconian alphabet")
    parser.add_argument("--input-file", type=Path, help="read input from a UTF-8 text file")
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    parser.add_argument("--full", action="store_true", help="include slower Aristocrat search")
    parser.add_argument("--details", action="store_true", help="show top ranked candidates")
    return parser


def _required(value: object | None, option: str) -> object:
    if value is None:
        raise ValueError(f"{option} is required for the selected cipher")
    return value


def run_codec(args: argparse.Namespace, text: str) -> str:
    """Run one explicitly selected encoder or decoder."""
    encode = args.encode
    if args.cipher == "caesar":
        shift = int(_required(args.shift, "--shift"))
        return encrypt_caesar(text, shift) if encode else decrypt_caesar(text, shift)
    if args.cipher == "affine":
        a = int(_required(args.a, "--a"))
        b = int(_required(args.b, "--b"))
        return encrypt_affine(text, a, b) if encode else decrypt_affine(text, a, b)
    if args.cipher == "atbash":
        return encrypt_atbash(text) if encode else decrypt_atbash(text)
    if args.cipher == "vigenere":
        key = str(_required(args.key, "--key"))
        return encrypt_vigenere(text, key) if encode else decrypt_vigenere(text, key)
    if args.cipher == "morse":
        return encrypt_morse(text) if encode else decrypt_morse(text)
    if args.cipher == "baconian":
        if encode:
            return encrypt_baconian(text, variant=args.variant)
        return decrypt_baconian(text, variant=args.variant, strict=True)
    if args.cipher == "keyword":
        key = str(_required(args.key, "--key"))
        return encrypt_keyword(text, key) if encode else decrypt_keyword(text, key)
    if args.cipher == "rail-fence":
        rails = int(_required(args.rails, "--rails"))
        return encrypt_rail_fence(text, rails) if encode else decrypt_rail_fence(text, rails)
    if args.cipher == "polybius":
        key = args.key or ""
        return encrypt_polybius(text, key) if encode else decrypt_polybius(text, key)
    if args.cipher == "columnar":
        key = str(_required(args.key, "--key"))
        return encrypt_columnar(text, key) if encode else decrypt_columnar(text, key)
    raise ValueError(f"unsupported explicit cipher: {args.cipher}")


def _read_input(args: argparse.Namespace) -> str:
    if args.input_file:
        if args.ciphertext:
            raise ValueError("provide ciphertext arguments or --input-file, not both")
        return args.input_file.read_text(encoding="utf-8").rstrip("\n")
    if args.ciphertext:
        return " ".join(args.ciphertext)

    print("CodeBuster")
    print("=" * 50)
    return input("Enter text:\n> ")


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        text = _read_input(args)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))

    if not text.strip():
        print("Empty input.")
        return 1

    if args.cipher != "auto":
        try:
            output = run_codec(args, text)
        except ValueError as exc:
            parser.error(str(exc))
        if args.json:
            print(json.dumps({
                "mode": "encode" if args.encode else "decode",
                "cipher": args.cipher,
                "input": text,
                "output": output,
            }, indent=2))
        else:
            print(output)
        return 0

    if args.encode:
        parser.error("--encode requires an explicit --cipher")

    cipher = preprocess(text)

    results = auto_solve(cipher, fast=not args.full)
    if not results:
        print("No likely sentence found.")
        return 1

    if args.json:
        print(json.dumps({
            "best": results[0].to_dict(),
            "results": [result.to_dict() for result in results[:5]],
        }, indent=2))
        return 0

    print(format_sentence(results[0].text))

    if args.details:
        print("\nTop 5 Results:\n")
        for result in results[:5]:
            print(f"[{result.cipher}] {result.key}")
            print(f"Score: {result.score:.2f}")
            print(format_sentence(result.text))
            print("-" * 50)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
