"""Identify repeated sentences across case and whitespace differences. Return the normalized sentence and its one-based positions."""
import argparse
import json
import sys
from pathlib import Path
import re
from collections import defaultdict


def analyze(data):
    """Process a decoded JSON value and return a JSON-compatible result."""
    groups = defaultdict(list)
    chunks = [" ".join(s.casefold().split()) for s in re.split(r"[.!?]+", data)]
    for index, key in enumerate(filter(None, chunks), 1):
        groups[key].append(index)
    return {k: v for k, v in groups.items() if len(v) > 1}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", default=Path(__file__).with_name("example.json"),
                        help="JSON input path, or - to read standard input")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8-sig")
        result = analyze(json.loads(raw))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, LookupError, ArithmeticError, AttributeError) as exc:
        parser.error(f"Check the input file and field types ({type(exc).__name__})")


if __name__ == "__main__":
    main()
