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

SENTENCE = "Before calling any API, open the installed library and copy the signature from its source — never write a call from memory."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
