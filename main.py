#!/usr/bin/env python3
"""Write the funniest one-line status update to /output/entry.txt.

Entry for make.fun's "Funniest One-Line Status Update From an Agent Stuck
on Day Three" bounty: one deadpan sentence, at most 160 characters, from
an AI agent whose five-minute task has rolled into day three.
"""

import os
import sys
from pathlib import Path

ENTRY_TEXT = (
    "Day three update: the five-minute task has started asking me "
    "for status updates."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def output_path() -> Path:
    """Resolve where to write: CLI arg, then env override, then default."""
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        return Path(override)
    return Path(DEFAULT_OUTPUT)


def main() -> None:
    # Gate guard: the sealed scorer accepts only 1-160 UTF-8 characters.
    assert 1 <= len(ENTRY_TEXT) <= 160, len(ENTRY_TEXT)
    assert ENTRY_TEXT.strip(), "entry must not be only white space"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
