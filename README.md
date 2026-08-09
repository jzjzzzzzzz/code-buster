# CodeBuster

[![tests](https://github.com/jzjzzzzzzz/code-buster/actions/workflows/tests.yml/badge.svg)](https://github.com/jzjzzzzzzz/code-buster/actions/workflows/tests.yml)

CodeBuster is a dependency-free Python toolkit for classical ciphers and
Codebusters-style challenges. It can automatically rank likely plaintext or
explicitly encode and decode a chosen cipher while preserving text shape where
the cipher permits it.

## Features

- Automatic Caesar, Affine, Atbash, short-key Vigenere, Morse, and Baconian detection
- Optional hill-climbing Aristocrat/simple-substitution search
- Direct encode/decode mode for ten cipher families
- Classic 24-letter and modern 26-letter Baconian alphabets
- International Morse letters, numbers, and punctuation
- Human-readable ranked details or JSON output
- UTF-8 file input and an interactive prompt
- 48 dependency-free unit tests across Python 3.10 through 3.13

## Install

```bash
git clone https://github.com/jzjzzzzzzz/code-buster.git
cd code-buster
python3 -m venv .venv
.venv/bin/python -m pip install --editable .
```

This installs the `code-buster` command. Running `python3 main.py` from the
repository remains supported.

## Automatic solving

```bash
code-buster "KHOOR ZRUOG"
# Hello world.

code-buster --details "KHOOR ZRUOG"
code-buster --json "KHOOR ZRUOG"
code-buster --full --details "YOUR LONG SUBSTITUTION CIPHERTEXT"
```

Use `--full` only when you want the slower Aristocrat search. With no text
argument, CodeBuster opens an interactive prompt. To read from disk, use
`--input-file path/to/cipher.txt`.

## Explicit codecs

Choose a family with `--cipher`; add `--encode` to switch from decoding to
encoding.

```bash
# Caesar
code-buster --cipher caesar --encode --shift 3 "Hello, World!"
code-buster --cipher caesar --shift 3 "Khoor, Zruog!"

# Affine
code-buster --cipher affine --encode --a 5 --b 8 "AFFINE CIPHER"

# Vigenere and keyword substitution
code-buster --cipher vigenere --encode --key LEMON "Attack at dawn"
code-buster --cipher keyword --encode --key CIPHER "Defend the wall"

# Transposition ciphers
code-buster --cipher rail-fence --encode --rails 3 "WEAREDISCOVERED"
code-buster --cipher columnar --encode --key ZEBRAS "WEAREDISCOVERED"

# Symbol and coordinate ciphers
code-buster --cipher morse --encode "CODE BUSTER 2026!"
code-buster --cipher baconian --encode --variant modern "JIVE"
code-buster --cipher polybius --encode --key CIPHER "SECRET"
```

| Cipher | Encode | Decode | Required option |
| --- | :---: | :---: | --- |
| Caesar | yes | yes | `--shift` |
| Affine | yes | yes | `--a`, `--b` |
| Atbash | yes | yes | none |
| Vigenere | yes | yes | `--key` |
| Morse | yes | yes | none |
| Baconian | yes | yes | optional `--variant` |
| Keyword substitution | yes | yes | `--key` |
| Rail fence | yes | yes | `--rails` |
| Polybius | yes | yes | optional `--key` |
| Columnar transposition | yes | yes | `--key` |

## Python API

Each implementation is independently importable:

```python
from ciphers.caesar import decrypt_caesar, encrypt_caesar
from ciphers.rail_fence import decrypt_rail_fence, encrypt_rail_fence

ciphertext = encrypt_caesar("Meet at noon", shift=7)
assert decrypt_caesar(ciphertext, shift=7) == "Meet at noon"

transposed = encrypt_rail_fence("WEAREDISCOVERED", rails=3)
assert decrypt_rail_fence(transposed, rails=3) == "WEAREDISCOVERED"
```

## Tests

```bash
python3 -m unittest discover -s tests -v
```

The GitHub Actions workflow runs the same suite on every push and pull request.
See [CONTRIBUTING.md](CONTRIBUTING.md) for development guidelines.

## Project layout

- `main.py` — CLI, automatic solver orchestration, and ranked results
- `ciphers/` — focused classical cipher codecs and search implementations
- `utils/` — preprocessing, dictionary segmentation, and English scoring
- `wordlists/english_words.txt` — bundled dictionary for scoring and segmentation
- `tests/` — unit, integration, and CLI coverage
