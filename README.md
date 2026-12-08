# One Sentence That Fixes Coding Agents

A tiny program for the make.fun competition
[One Sentence That Fixes Coding Agents](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).

## What it does

`main.py` writes a single system-prompt line (123 characters) to
`/output/entry.txt`:

> Before calling any API, open the installed library and copy the signature from its source — never write a call from memory.

## Why this line

Coding agents fail most visibly by hallucinating APIs: they write a
library call from memory, the call does not exist, and the bug only
surfaces at runtime. The line closes that loop with one concrete,
checkable action — open the installed library and copy the signature
from its source — instead of generic advice like "be careful" or "verify
your work". It is short enough to paste into a system prompt or
`CLAUDE.md` unchanged, and specific enough that an agent reading it once
changes what it does on the next turn.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: the program takes no input, reads no clock or network,
and always writes the same 123-character line.

## License

MIT — see `LICENSE`.
