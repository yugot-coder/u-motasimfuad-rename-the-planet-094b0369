#!/usr/bin/env python3
"""Rename the Planet — make.fun entry.

Prints the one-line entry to stdout and writes the same text to
/output/entry.txt, which is what the program/v1 harness gates on
(UTF-8 text, 1-200 characters, one line). Standard library only.
"""

import os
import sys

ENTRY = (
    "Jupiter is now Eternal Monday \u2014 its Great Red Spot storm "
    "has raged for 300 years and never once called in sick."
)

# Gate: entry is one line of 1-200 characters, never just whitespace.
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
assert 1 <= len(ENTRY) < 200 and ENTRY.strip(), len(ENTRY)


def main() -> int:
    # The harness reads /output/entry.txt; write the exact text, no
    # trailing newline, so the gated file is byte-identical to stdout.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Stdout still carries the entry; the sandbox mounts /output.
        pass
    sys.stdout.write(ENTRY)
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
