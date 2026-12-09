#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

A program that writes one line -- the review a cat would write about
its human's life choices, in the cat's own voice -- to /output/entry.txt.

The line is baked in as a constant: the grading sandbox has no network,
so nothing is fetched at run time. The gate is 1-199 UTF-8 characters,
not only whitespace; the program validates its own output before writing.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The review, in three beats: the rating, the verdict on the human's
# choices (daylight sold to a job, evenings to a screen, heart to
# someone allergic to cats), and the cat's own bottom line.
SEGMENTS = (
    "Two stars. Excellent lap, but he traded his daylight for a salary,",
    "his evenings for a screen, and his heart to a woman who is allergic",
    "to me. I stay for the heating vent.",
)

MAX_CHARS = 199


def compose_entry() -> str:
    """Join the review's segments into a single line."""
    return " ".join(SEGMENTS).strip()


def validate(text: str) -> str:
    """Check the entry against the gate; return it unchanged if valid."""
    if not text or text.isspace():
        raise SystemExit("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry must be at most {MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    return text


def write_entry(text: str) -> None:
    """Write the validated entry to /output/entry.txt."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


def main() -> None:
    write_entry(validate(compose_entry()))


if __name__ == "__main__":
    main()
