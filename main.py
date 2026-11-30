"""Emit a robot vacuum's dating bio for the make.fun one-line contest.

The fixed sentence turns a dating cliche into a request for cable removal.
Validate the 160-character sentence before writing its exact UTF-8 payload;
the output deliberately has no trailing newline.
"""

import os
from pathlib import Path


ENTRY_TEXT = "Looking for someone who says 'I can fix him' and means getting the phone charger out of my intestines."


def validate_entry(text: str) -> bytes:
    """Enforce the entry limits and return bytes ready to write."""
    if not 1 <= len(text) <= 160:
        raise ValueError("Expected between 1 and 160 characters.")
    if not text.strip():
        raise ValueError("A bio must contain visible text.")
    if any(char in text for char in "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"):
        raise ValueError("The bio must occupy a single line.")
    if not text.endswith(".") or text.count(".") != 1 or any(
        mark in text for mark in "!?"
    ):
        raise ValueError("Use one sentence ending in a single period.")
    return text.encode("utf-8", errors="strict")


def main() -> None:
    """Write the validated bio to the configured output directory."""
    entry_bytes = validate_entry(ENTRY_TEXT)
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(entry_bytes)


if __name__ == "__main__":
    main()
