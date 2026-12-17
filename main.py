#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter: write the entry line to entry.txt."""

import os
from pathlib import Path

LINE = "Effective today, I resign: you moved my sunbeam, cut my treats, and keep calling my 6 a.m. performance review 'yowling.'"


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
