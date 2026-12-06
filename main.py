#!/usr/bin/env python3
"""One Line, One Excuse: a single funny sentence excusing another delay
at a game studio.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters, one line.
"""
import os

# The gate counts characters, not bytes, so len() on the str is the check.

LINE = (
    "We delayed the game because the final boss kept crashing the build, "
    "and honestly, after the third time, we started to suspect he was "
    "doing it on purpose."
)


def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, cap is 200"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote entry.txt ({len(line)} chars)")


if __name__ == "__main__":
    main()
