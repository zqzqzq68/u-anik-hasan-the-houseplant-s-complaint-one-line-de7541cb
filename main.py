"""The Houseplant's Complaint, One Line.

A program that writes the single text message a thirsty houseplant
sends its owner after a week without water. The line is fixed: the
program is deterministic, so every run writes the same bytes.
"""

import os
import sys

LINE = "You bought a mister, a meter, and a book about me. You bought everything except water."

MAX_CHARS = 140
MAX_WORDS = 20


def main() -> int:
    words = LINE.split()
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"entry must be 1-{MAX_CHARS} characters, got {len(LINE)}", file=sys.stderr)
        return 1
    if len(words) > MAX_WORDS:
        print(f"entry must be at most {MAX_WORDS} words, got {len(words)}", file=sys.stderr)
        return 1
    if LINE.strip() != LINE or "\n" in LINE:
        print("entry must be a single line with no surrounding whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
