#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — entry for @syukuran.

Writes a single sentence (1-280 chars, one line) to entry.txt in
OUTPUT_DIR (default /output, as the make.fun gate expects).
"""

import os
import re
import sys

# Tightened after the first run (123 chars): cut "for so long that" and
# "which is" so the stare lands faster and "rent" hits as the last word.
LINE = (
    "I opened the fridge at midnight and stared until the baking soda, "
    "its oldest tenant, asked me for rent."
)


def validate(line: str) -> None:
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "\n" not in line, "must be a single line"
    assert 1 <= len(line) <= 280, f"length {len(line)} outside 1-280"
    assert line.strip(), "not only whitespace"
    # One sentence: exactly one terminal punctuation mark, at the end.
    terminals = re.findall(r"[.!?]", line)
    assert terminals == ["."], f"expected one sentence, found {terminals}"
    assert line.endswith("."), "sentence must end with a period"


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {path}: {len(LINE)} chars")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
