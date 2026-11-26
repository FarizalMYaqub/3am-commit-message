#!/usr/bin/env python3
"""Entry for make.fun competition u-kiencx-the-3am-commit-message-10bc7b35.

The program writes one line to /output/entry.txt: the funniest git commit
message an AI coding agent might type at 3am after a long night of fixing
its own bugs. The gate requires UTF-8 text of 1 to 139 characters, one
line, not only white space.
"""

import os
import sys

ENTRY = (
    "fix: spent 6 hours debugging my own optimization. it optimized the bug. "
    "the bug is now 40% faster and load-bearing"
)

OUTPUT_PATH = "/output/entry.txt"
STAGING_PATH = "/output/.entry.txt.staging"

MIN_CHARS = 1
MAX_CHARS = 139


def validate(text):
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError("entry length out of gate range")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")


def write_atomically(text):
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(STAGING_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(STAGING_PATH, OUTPUT_PATH)


def read_back():
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        return handle.read()


def main():
    validate(ENTRY)
    write_atomically(ENTRY)
    written = read_back()
    if written != ENTRY:
        raise RuntimeError("read-back mismatch: output does not equal entry text")
    validate(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
