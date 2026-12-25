#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Router Gave for Dropping Your Call - one-liner for the make.fun bounty.

The router heard the dreaded phrase and picked the only HR-approved exit.
"""
import os
from pathlib import Path

LINE = "Sorry, I panicked: your boss said 'per my last email' and I chose the only HR-approved exit - dropping the call."
LIMIT = 160


def emit() -> str:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
