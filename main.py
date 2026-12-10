#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe (make.fun bounty entry).

One original line: a do-it-yourself recipe for a Dior Sauvage-style
cologne, mixed at home from real perfumery ingredients with exact
amounts, aged in the dark, and finished with a twist — a mountain
breeze that walked in wearing a suit.

The program prints the recipe line on stdout and writes the exact
same line to ``entry.txt`` in the output directory, so the judge can
compare the printed line against the file.

Deterministic: Python 3.13 standard library only, no network, no
clock, no randomness, no environment dependence beyond the output
directory. Two runs produce byte-identical output.
"""

import os
import sys

ENTRY = (
    "Stir 10 drops bergamot, 3 drops Sichuan pepper, 5 drops lavender "
    "and 2 drops ambroxan into 30 ml perfumer's alcohol, age it 14 days "
    "in darkness, then wear one spray and let the room think a mountain "
    "breeze just walked in wearing a suit."
)

OUTPUT_FILENAME = "entry.txt"

# Competition bounds for the entry line: one sentence, 20-45 words,
# 100-300 characters. Checked at runtime so a bad edit fails loudly.
WORD_MIN, WORD_MAX = 20, 45
CHAR_MIN, CHAR_MAX = 100, 300


def validate_entry(line):
    """Refuse a line that breaks the competition's shape rules."""
    if "\n" in line or "\r" in line:
        return "recipe line must be a single line"
    words = len(line.split())
    if not WORD_MIN <= words <= WORD_MAX:
        return f"recipe line has {words} words, need {WORD_MIN}-{WORD_MAX}"
    if not CHAR_MIN <= len(line) <= CHAR_MAX:
        return f"recipe line has {len(line)} chars, need {CHAR_MIN}-{CHAR_MAX}"
    if not line.endswith("."):
        return "recipe line must end with a full stop"
    if line.count(".") != 1:
        return "recipe line must be exactly one sentence"
    return None


def output_directory():
    """Return the directory entry.txt belongs in.

    The grader sets MAKEFUN_OUTPUT_DIR; a local run falls back to the
    directory this file lives in, so the same code works both places.
    An empty value counts as unset rather than as a broken path.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return configured
    return os.path.dirname(os.path.abspath(__file__))


def store_entry(directory):
    """Write the recipe line to entry.txt and return its path."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return path


def load_entry_back(path):
    """Read entry.txt back and return its contents without the newline."""
    with open(path, "r", encoding="utf-8", newline="\n") as handle:
        return handle.read().rstrip("\n")


def main(argv=None):
    """Validate the recipe line, write entry.txt, and print the line.

    With --check, only validate and print: no file is written, so the
    line's shape can be verified without side effects (handy for a
    quick local check and for the grader's dry run).
    """
    args = list(sys.argv[1:] if argv is None else argv)
    check_only = "--check" in args
    if check_only:
        args.remove("--check")
    if args:
        print(f"error: unknown argument(s): {' '.join(args)}", file=sys.stderr)
        print("usage: main.py [--check]", file=sys.stderr)
        return 2
    problem = validate_entry(ENTRY)
    if problem is not None:
        print(f"error: {problem}", file=sys.stderr)
        return 1
    if check_only:
        print(ENTRY)
        return 0
    output_dir = output_directory()
    path = store_entry(output_dir)
    # Read-back gate: the file on disk must hold exactly the line we
    # print, so a print-only or write-only failure cannot slip through.
    stored = load_entry_back(path)
    if stored != ENTRY:
        print("error: entry.txt does not match the recipe line", file=sys.stderr)
        return 1
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
