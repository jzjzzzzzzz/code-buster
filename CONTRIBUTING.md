# Contributing

## Development setup

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --editable .
```

## Before opening a pull request

Run the complete standard-library test suite:

```bash
.venv/bin/python -m unittest discover -s tests -v
```

Keep cipher implementations small and focused. Every new encoder or decoder
should include a published example or a round-trip test, invalid-input tests,
and coverage for spaces or punctuation where the cipher supports them.

Commit messages follow the `type: summary` convention used in the repository,
for example `feat: add ...`, `fix: handle ...`, or `docs: explain ...`.
