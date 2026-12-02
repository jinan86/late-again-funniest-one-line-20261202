#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single-line excuse for being late to work to /output/entry.txt.

Pure Python 3 standard library, deterministic: no network, no clock,
no randomness. The entry is a constant, validated before it is written.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 my calendar auto-accepted a meeting titled "
    "'Be Late Today', so I treated it as an instruction."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 159


def validate(text):
    """Check the entry against the gate: 1-159 chars, one line, not blank."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1-{} characters, got {}".format(MAX_CHARS, len(text))
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in text):
        raise ValueError("entry must not contain control characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main():
    entry = validate(ENTRY)
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(entry + "\n")
    except OSError as exc:
        raise SystemExit("cannot write {}: {}".format(OUTPUT_PATH, exc)) from exc


if __name__ == "__main__":
    main()
