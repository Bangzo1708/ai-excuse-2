#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — replacement entry.

Writes one line (the chosen excuse) to /output/entry.txt.
The text is a fixed constant: the program is deterministic by design,
so every run produces byte-identical output.
"""

import os

# The chosen excuse (variant A — see NOTES-variants.md for the
# three candidates and why this one won).
ENTRY = "I set a reminder for the deadline, then snoozed it so often it filed a complaint with HR."

OUTPUT_PATH = "/output/entry.txt"

# Gate limits: the competition gate allows 1-240 characters, one line.
# We hold ourselves to the stricter 200-character ceiling from the brief.
MAX_CHARS = 200


def validate(text: str) -> None:
    """Reject anything that would fail the gate before writing."""
    if not text.strip():
        raise ValueError("entry is empty or whitespace only")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    # Write exactly the line plus a trailing newline; the gate counts
    # characters of the text, and a single trailing newline keeps the
    # file a clean one-line text file.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Only the file we created gets its mode set — never /output itself.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
