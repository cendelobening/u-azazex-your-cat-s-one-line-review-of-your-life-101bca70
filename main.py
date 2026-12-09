#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes a single line -- the cat's verdict on its human's life choices --
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Pure standard library, deterministic, no network access.
"""

import os

# The review, as clauses the cat delivers in one breath.
_CLAUSES = [
    "You sold your weekends for a raise",
    "then came home too tired to open my tuna",
    "so I judge you from the fridge: 2 stars, would not purr again.",
]

MAX_CHARS = 199


def compose_line():
    first, rest = _CLAUSES[0], _CLAUSES[1:]
    return ", ".join([first] + rest)


def validate(line):
    """Return the stripped line, or raise if it breaks the entry rules."""
    text = " ".join(line.split())
    if not text:
        raise ValueError("entry line must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry line is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry line must be a single line")
    text.encode("utf-8")  # must be valid UTF-8
    return text


def write_entry(path, line):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    write_entry(path, validate(compose_line()))


if __name__ == "__main__":
    main()
