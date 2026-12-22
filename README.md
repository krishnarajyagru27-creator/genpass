[![CI](https://github.com/krishnarajyagru27-creator/genpass/actions/workflows/ci.yml/badge.svg)](https://github.com/krishnarajyagru27-creator/genpass/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/)

# genpass

A small, secure password and passphrase generator for the command line — stdlib only, no dependencies.

**Latest release:** [v1.0.0](https://github.com/krishnarajyagru27-creator/genpass/releases/latest)

## Features

- Generate random passwords with configurable length and character sets
- Generate memorable passphrases from a 592-word list (no repeated words)
- Avoid ambiguous characters (like `O`, `0`, `l`, `1`)
- Generate multiple secrets at once
- No external runtime dependencies (Python stdlib only)

## Requirements

- Python 3.9+

## Install (from source)

```bash
git clone https://github.com/krishnarajyagru27-creator/genpass.git
cd genpass
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Usage

Generate a default 16-character password:

```bash
genpass
```

Generate a 24-character password without symbols:

```bash
genpass -n 24 --no-symbols
```

Generate 5 passwords at once:

```bash
genpass -c 5
```

Avoid ambiguous characters:

```bash
genpass --avoid-ambiguous
```

Generate a passphrase:

```bash
genpass --passphrase
```

Generate a 5-word passphrase with capitalization and a number:

```bash
genpass --passphrase -w 6 --capitalize --include-number
```

## Options

```text
-n, --length          Password length (default: 16)
-c, --count           Number of outputs to generate (default: 1)
--no-upper            Exclude uppercase letters
--no-lower            Exclude lowercase letters
--no-digits           Exclude digits
--no-symbols          Exclude symbols
--avoid-ambiguous     Avoid ambiguous characters
--passphrase          Generate a word-based passphrase
-w, --words           Number of words for passphrase mode (default: 6)
-s, --separator       Separator for passphrase mode (default: '-')
--capitalize          Capitalize each passphrase word
--include-number      Add a two-digit number to one passphrase word
-V, --version         Show version
-h, --help            Show help
```

## Development

```bash
pip install -e ".[dev]"
pytest
```

## License

MIT

## Made with

- Python 3 `secrets` (cryptographically secure randomness)
- Standard library only — zero runtime dependencies
- Tested with `pytest` + GitHub Actions CI
- MIT License
