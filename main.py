#!/usr/bin/env python3
"""Best One Line of Python entry.

Writes one original line of Python to /output/entry.txt: a JWT payload
decoder that needs no library and no website. Paste a JWT on stdin and
the line prints its claims as a dict -- it splits out the middle
segment, repairs the stripped base64url padding, and parses the JSON,
all with the standard library.

Gate (per competition.yaml): UTF-8 text, 1-500 characters, single
non-blank line.
"""

import os
import sys

ENTRY = "print(__import__('json').loads(__import__('base64').urlsafe_b64decode((s:=input().strip().split('.')[1])+'='*(-len(s)%4))))"

MIN_CHARS = 1
MAX_CHARS = 500
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text):
    """Fail loudly unless the text passes the sealed gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in text):
        raise ValueError("entry must not contain control characters")
    compile(text, "<entry>", "exec")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Validate, write, and verify the entry by reading it back."""
    validate_entry(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != text:
        raise ValueError("round-trip verification failed: written text differs")
    return written


def main():
    written = write_entry(ENTRY)
    print(f"Wrote {len(written)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
