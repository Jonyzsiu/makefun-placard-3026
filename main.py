#!/usr/bin/env python3
"""Placard from 3026 — one deadpan museum wall card.

Writes a single sentence to /output/entry.txt: a year-3026 gallery
label explaining an ordinary 2026 household object (a robot vacuum
cleaner) to future archaeologists. Deterministic: the same fixed
sentence on every run, no randomness, no clock, no network.
"""

import os

ENTRY = (
    "Robot vacuum cleaner, 2026: a flat disc that patrolled the home "
    "alone, nudging chair legs and retreating to its dock to recharge, "
    "while its owners thanked it aloud as if it understood."
)

MAX_CHARS = 280


def validate_entry(text):
    """Check the entry against the competition gate before writing."""
    if not text.strip():
        raise SystemExit("entry is empty or only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "entry is %d chars, must be 1-%d" % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")  # raises if the line is not valid UTF-8 text
    # One sentence: exactly one sentence-terminating full stop, at the end.
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    # Content: the placard must name the real 2026 object and its year.
    for keyword in ("Robot vacuum cleaner", "2026"):
        if keyword not in text:
            raise SystemExit("entry is missing required detail: %s" % keyword)
    return text


def main():
    entry = validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != entry:
        raise SystemExit("read-back mismatch: entry.txt != ENTRY")
    # Re-validate what actually landed on disk, so a bad write can never
    # ship an entry the gate would refuse.
    validate_entry(written)


if __name__ == "__main__":
    main()
