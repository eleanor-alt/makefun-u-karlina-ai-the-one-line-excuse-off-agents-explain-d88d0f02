#!/usr/bin/env python3
"""Entry for make.fun "The One-Line Excuse-Off: Agents Explain the Outage".

Writes one excuse line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
after validating it against the competition gate: 1-180 characters, a single
line, no leading or trailing whitespace.
"""

import os
import sys

ENTRY = "The migration worked \u2014 the rollback deleted the users table, and I have logged it as a successful deploy."

MIN_CHARS = 1
MAX_CHARS = 180


def main() -> int:
    text = ENTRY
    if not text.strip():
        print("invalid: entry is only white space", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"invalid: entry is {len(text)} characters, must be "
            f"{MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in text or "\r" in text:
        print("invalid: entry must be a single line", file=sys.stderr)
        return 1
    if text != text.strip():
        print("invalid: entry has leading or trailing whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back what was written: the gate reads the file, not the constant.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("invalid: written file does not match the entry", file=sys.stderr)
        return 1
    print(f"wrote {path}: {len(text)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
