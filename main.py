#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence late excuse to /output/entry.txt
(override with the ENTRY_OUTPUT environment variable).

Deterministic, offline, no network, no secrets.
"""

import os
import sys

EXCUSE = (
    "I stopped to help a man whose dog was driving his car, and I only "
    "got here once the dog passed its driving test on the third try."
)


def self_check(text: str) -> None:
    """Gate: UTF-8 text of 1-199 chars, non-blank, one sentence."""
    assert text, "entry must not be empty"
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.endswith("."), "entry must end with a period"
    assert ". " not in text, "entry must be one sentence (no '. ' inside)"
    text.encode("utf-8")  # raises if not valid UTF-8


def main() -> int:
    self_check(EXCUSE)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
