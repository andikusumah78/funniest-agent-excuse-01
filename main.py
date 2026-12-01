#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse — write one funny line to /output/entry.txt.

Pure standard library. Deterministic: the same bytes on every run.
"""

import os

LINE = "The build's been red since midnight — turns out my last commit only passed the tests that were asleep."

# The sealed gate accepts 1-180 characters, so cap the line at the gate's own limit.
MAX_CHARS = 180


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"line must be 1-{MAX_CHARS} chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
