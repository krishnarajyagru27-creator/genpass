from __future__ import annotations

import argparse
import sys

from . import __version__
from .generator import generate_passphrase, generate_password


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="genpass",
        description="Generate secure passwords or passphrases.",
    )
    parser.add_argument(
        "-V", "--version", action="version", version=f"%(prog)s {__version__}"
    )
    parser.add_argument(
        "-n", "--length", type=int, default=16, help="password length (default: 16)"
    )
    parser.add_argument(
        "-c", "--count", type=int, default=1, help="number of passwords to generate"
    )
    parser.add_argument(
        "--no-upper", action="store_true", help="exclude uppercase letters"
    )
    parser.add_argument(
        "--no-lower", action="store_true", help="exclude lowercase letters"
    )
    parser.add_argument(
        "--no-digits", action="store_true", help="exclude digits"
    )
    parser.add_argument(
        "--no-symbols", action="store_true", help="exclude symbols"
    )
    parser.add_argument(
        "--avoid-ambiguous",
        action="store_true",
        help="avoid ambiguous characters like O, 0, l, 1, |",
    )
    parser.add_argument(
        "--passphrase",
        action="store_true",
        help="generate a word-based passphrase instead of a password",
    )
    parser.add_argument(
        "-w",
        "--words",
        type=int,
        default=4,
        help="number of words for passphrase mode (default: 4)",
    )
    parser.add_argument(
        "-s",
        "--separator",
        default="-",
        help="separator for passphrase mode (default: '-')",
    )
    parser.add_argument(
        "--capitalize",
        action="store_true",
        help="capitalize each passphrase word",
    )
    parser.add_argument(
        "--include-number",
        action="store_true",
        help="append a two-digit number to one passphrase word",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.count < 1:
        print("error: --count must be at least 1", file=sys.stderr)
        return 2

    try:
        for _ in range(args.count):
            if args.passphrase:
                print(
                    generate_passphrase(
                        words=args.words,
                        separator=args.separator,
                        capitalize=args.capitalize,
                        include_number=args.include_number,
                    )
                )
            else:
                print(
                    generate_password(
                        length=args.length,
                        use_upper=not args.no_upper,
                        use_lower=not args.no_lower,
                        use_digits=not args.no_digits,
                        use_symbols=not args.no_symbols,
                        avoid_ambiguous=args.avoid_ambiguous,
                    )
                )
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
