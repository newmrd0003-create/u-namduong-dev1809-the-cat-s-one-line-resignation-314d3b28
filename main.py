#!/usr/bin/env python3
"""The cat resigns, effective today, in a single formal line.

The joke stacks three grievances a cat owner recognises at once:
the relocated sunbeam, the reduced treats, and the dawn wake-up
call reframed as a performance review the human keeps misnaming.
"""

import os
from pathlib import Path

RESIGNATION = (
    "Effective today, I resign: you moved my sunbeam, cut my treats, "
    "and keep calling my 6 a.m. performance review 'yowling.'"
)
WORD_LIMIT = 25
CHAR_LIMIT = 200


def validate(text: str) -> str:
    if text != text.strip():
        raise ValueError("resignation carries no stray whitespace")
    words = text.split()
    if not 1 <= len(words) <= WORD_LIMIT:
        raise ValueError(f"resignation must be 1-{WORD_LIMIT} words")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError(f"resignation must be 1-{CHAR_LIMIT} characters")
    if "\n" in text:
        raise ValueError("resignation must stay on one line")
    return text


def destination() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(chosen) if chosen else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    destination().write_text(validate(RESIGNATION) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
