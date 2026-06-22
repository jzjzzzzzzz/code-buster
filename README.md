# CodeBuster

Command-line decoder for common Codebusters-style ciphers. It normalizes input, tries multiple cipher families, scores likely English text, and prints the best candidate.

## Supported Solvers

- Caesar brute force
- Affine brute force
- Atbash
- Vigenere brute force for short keys
- Morse
- Baconian
- Slower Aristocrat/simple substitution search with `--full`

## Setup

No third-party Python packages are required.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

## Usage

Decode text directly:

```bash
.venv/bin/python main.py "KHOOR ZRUOG"
```

Show ranked details:

```bash
.venv/bin/python main.py --details "KHOOR ZRUOG"
```

Run the slower substitution search:

```bash
.venv/bin/python main.py --full --details "YOUR CIPHERTEXT"
```

Run interactively:

```bash
.venv/bin/python main.py
```

## Important Files

- `main.py`: CLI and solver orchestration.
- `ciphers/`: individual cipher implementations.
- `utils/`: preprocessing, dictionary loading, and scoring.
- `wordlists/english_words.txt`: local English word list used for segmentation and scoring.
