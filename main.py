#!/usr/bin/env python3
"""Wi-Fi router excuse for the make.fun one-liner bounty.

Joke mechanics: the router hears the passive-aggressive office phrase
'per my last email', treats it as an evacuation order, and drops the
call -- the only HR-approved exit available to network hardware.
"""

import os
from pathlib import Path

# The finalized entry sentence; wording is locked, only code evolves.
ENTRY = (
    "Sorry, I panicked: your boss said 'per my last email' and I chose "
    "the only HR-approved exit - dropping the call."
)
MAX_CHARS = 160
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def normalize(text: str) -> str:
    """Collapse runs of whitespace so length checks measure the real line."""
    return " ".join(text.split())


def validate(text: str) -> str:
    """Return the cleaned entry, or raise with a precise reason.

    The bounty wants exactly one line within the character budget, so
    both constraints are checked here before anything is written.
    """
    cleaned = normalize(text)
    if not cleaned:
        raise ValueError("entry is empty after whitespace normalization")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must stay on a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in cleaned):
        raise ValueError("entry contains control characters")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(cleaned)} chars, over the {MAX_CHARS}-char limit"
        )
    return cleaned


def build_entry() -> str:
    """Assemble and validate the final one-liner."""
    return validate(ENTRY)


def write_entry(line: str) -> Path:
    """Persist the entry under MAKEFUN_OUTPUT_DIR and return its path."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / OUTPUT_FILENAME
    target.write_text(line + "\n", encoding="utf-8")
    return target


def main() -> None:
    line = build_entry()
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
