#!/usr/bin/env python3
"""The Fridge Texts at 3AM (draft)."""
import os
from pathlib import Path

LINE = "u up? you've opened me three times hoping new food spawned — it's still a lemon half, nine sauces, and the soup you're avoiding."
MAX_CHARS = 160


def validate(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) + 1 > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, max is {MAX_CHARS} incl. newline")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
