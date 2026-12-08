#!/usr/bin/env python3
"""Write one system-prompt line for AI coding agents to /output/entry.txt.

The line targets the hallucinated-API failure mode: a coding agent
inventing a library call from memory instead of checking the installed
source. It names one concrete, checkable action (open the installed
library, copy the signature from its source) and closes the loop the
agent would otherwise skip, in a form short enough to paste into a
system prompt or CLAUDE.md unchanged.
"""

import os
import sys

SENTENCE = "Before calling any API, open the installed library and copy the signature from its source — never write a call from memory."

MAX_CHARS = 200


def validate(sentence: str) -> None:
    """Enforce the competition's own contract before writing anything.

    The entry must be exactly one line, non-empty, and under 200
    characters; a sentence that breaks any of those rules is a broken
    entry, so fail loudly instead of writing it out.
    """
    if not sentence or "\n" in sentence or "\r" in sentence:
        print("error: entry must be exactly one line", file=sys.stderr)
        raise SystemExit(1)
    if len(sentence) > MAX_CHARS:
        print(
            f"error: entry is {len(sentence)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        raise SystemExit(1)


def main() -> None:
    validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    # Verify the write round-trips byte-for-byte before reporting success.
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != SENTENCE:
            print("error: /output/entry.txt does not match the entry", file=sys.stderr)
            raise SystemExit(1)


if __name__ == "__main__":
    main()
