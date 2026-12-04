#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties — v2 entry.

Writes the roast line to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
Gate: UTF-8 text of 1 to 200 characters, a single sentence.
"""
import os
import stat
import sys

ENTRY = (
    "My agent high-fives its own tokenizer for hitting the character limit, "
    "proudly missing that the prompt asked for a single sentence."
)


def check_gate(text: str) -> None:
    """Gate assertions: 1-200 chars, non-blank, exactly one sentence."""
    assert 1 <= len(text) <= 200, f"length {len(text)} outside 1-200"
    assert text.strip(), "entry is only white space"
    enders = sum(text.count(c) for c in ".!?")
    assert enders == 1 and text.endswith("."), "entry must be a single sentence"


def main() -> int:
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
