#!/usr/bin/env python3
"""One Line, One Laugh — make.fun entry.

Writes one original funny line to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when set).
Python 3 standard library only. Deterministic: the same line
every run, byte for byte.
"""

import os

# Original line, written for this entry: the houseplants hear about
# the holiday and suddenly they are the ambitious ones.
LINE = (
    "I told my houseplants I'm going on holiday, and now they're the "
    "only ones in this house with a growth plan."
)


def validate(line: str) -> str:
    """Check the entry line before writing: non-empty, one line, <= 140 chars."""
    line = line.strip()
    assert line, "entry line must not be empty"
    assert not line.isspace(), "entry line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert len(line) <= 140, f"entry too long: {len(line)} characters (limit 140)"
    return line


def main() -> int:
    line = validate(LINE.strip())
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} characters to {out_dir}/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
