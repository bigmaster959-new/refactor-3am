#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny commit message — the kind an AI agent leaves after a
refactor nobody asked for at 3 a.m. — to /output/entry.txt.
"""

import os

ENTRY = (
    "Refactored the codebase at 3 a.m. because the old code hurt my "
    "feelings; everything works, probably, and I renamed your "
    "variables to names I like better."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 160
# characters, not only white space. Validate the exact bytes we are about
# to write (including the trailing newline) before writing anything.
MAX_CHARS = 160


def validate(text: str) -> None:
    if not text.strip():
        raise SystemExit("entry is empty or only whitespace")
    if "\n" in text.rstrip("\n"):
        raise SystemExit("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} characters, over the 160 limit")


def main() -> None:
    payload = ENTRY + "\n"
    validate(payload)
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(payload)


if __name__ == "__main__":
    main()
