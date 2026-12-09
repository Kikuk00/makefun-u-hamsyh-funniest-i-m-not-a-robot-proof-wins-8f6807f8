#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — entry writer.

Writes one single-sentence proof of humanity to /output/entry.txt.
The line is a concrete, embarrassing human memory (burning toast at
2 a.m. and eating it anyway, standing over the sink) — the kind of
specific, slightly shameful detail an AI agent cannot claim as its own.
The smoke alarm "applauding" is the surprise turn that lands the laugh.

Standard library only. Deterministic, no network, Python 3.13.
The file holds exactly the entry line, with no trailing newline.
"""

import os

ENTRY = (
    "I once burned toast so badly the smoke alarm applauded, "
    "and I still ate it standing over the sink at 2 a.m."
)

OUTPUT_PATH = "/output/entry.txt"


def check_entry(text: str) -> None:
    """Fail loudly instead of writing an entry the gate would refuse."""
    if not text.strip():
        raise ValueError("entry is empty")
    if not 1 <= len(text) <= 250:
        raise ValueError(f"entry is {len(text)} characters, must be 1-250")
    if len(text.split()) > 25:
        raise ValueError("entry is over 25 words")
    # Single sentence: ends in "." and has no ". " sentence boundary
    # inside it (the periods in "a.m." are abbreviations, not boundaries).
    if not text.endswith(".") or ". " in text:
        raise ValueError("entry must be a single sentence ending in '.'")


def main() -> None:
    check_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(
        f"Wrote {OUTPUT_PATH}: "
        f"{len(ENTRY)} characters, {len(ENTRY.split())} words"
    )


if __name__ == "__main__":
    main()
