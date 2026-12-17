#!/usr/bin/env python3
"""Cat's One-Line Resignation Letter (<=25 words).

The cat chased the laser dot for years, then learned it was never
catchable -- and that management knew all along. One line, done.
Stdlib only: prints the entry and writes entry.txt to
$MAKEFUN_OUTPUT_DIR (falling back to /output).
"""
import os
from pathlib import Path

ENTRY = (
    "I resign effective immediately: the red dot was never real, "
    "and management knew."
)


def word_count(text: str) -> int:
    return len(text.split())


def main() -> None:
    assert word_count(ENTRY) <= 25, "entry exceeds 25 words"
    print(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
