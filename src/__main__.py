"""Command-line entry point for the greeting example (EX-3 in SPEC.md): python -m src NAME."""

import sys

from src.greeting import greet

USAGE_ERROR = 2


def main(argv: list[str], out=sys.stdout, err=sys.stderr) -> int:
    """Print a greeting for the name in argv; return the exit status. Streams are injectable."""
    try:
        print(greet(" ".join(argv)), file=out)
    except ValueError as exc:
        print(f"error: {exc}. Usage: python -m src NAME", file=err)
        return USAGE_ERROR
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
