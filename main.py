#!/usr/bin/env python3
"""Write a one-line excuse for missing the 9 AM call."""

import os


EXCUSE = (
    "Sorry, I joined at 9:00 sharp — to yesterday's meeting link, "
    "where I waited very professionally alone."
)


def write_entry():
    text = EXCUSE.strip()
    assert "\n" not in text
    assert 1 <= len(text) <= 120
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")


if __name__ == "__main__":
    write_entry()

# The gate allows at most 120 characters on a single line.
GATE_LIMIT = 120


def is_within_gate(text):
    cleaned = text.strip()
    if not 1 <= len(cleaned) <= GATE_LIMIT:
        return False
    if "\n" in cleaned or "\r" in cleaned:
        return False
    return True
