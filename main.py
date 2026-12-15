#!/usr/bin/env python3
"""The text a fridge sends its owner at 3 a.m.

Dry, slightly needy, and painfully observant: it has counted the
hopeful door-openings, it knows nothing new has spawned, and it
can name the exact contents being avoided. The lowercase "u up?"
opening makes the appliance sound like a lonely ex.
"""

import os

TEXT = (
    "u up? you've opened me three times hoping new food spawned — "
    "it's still a lemon half, nine sauces, and the soup you're avoiding."
)
LIMIT = 160  # gate: 1-160 chars, newline included


def deliver(message):
    """Validate the line, drop it in the output folder, echo it."""
    if "\n" in message or not message.strip():
        raise SystemExit("fridge text must be one non-empty line")
    if len(message) > LIMIT:
        raise SystemExit(f"text runs {len(message)} chars, limit {LIMIT}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(message + "\n")
    print(message)


if __name__ == "__main__":
    deliver(TEXT)
