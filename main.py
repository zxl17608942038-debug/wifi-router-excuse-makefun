#!/usr/bin/env python3
"""Wi-Fi router excuse one-liner for the make.fun bounty.

Revision: the router treats 'per my last email' as a fire alarm and
evacuates the call, which is the most honest HR move in the building.
"""
import os
from pathlib import Path

ENTRY = (
    "Sorry, I panicked: your boss said 'per my last email' and I chose "
    "the only HR-approved exit - dropping the call."
)
MAX_CHARS = 160


def validate(text: str) -> str:
    cleaned = " ".join(text.split())
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must stay on one line")
    if not 1 <= len(cleaned) <= MAX_CHARS:
        raise ValueError(f"entry length {len(cleaned)} outside 1..{MAX_CHARS}")
    return cleaned


def main() -> None:
    line = validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
