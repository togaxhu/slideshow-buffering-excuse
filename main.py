#!/usr/bin/env python3
"""Write the one-line buffering excuse to entry.txt."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry — I wasn't asleep, I was buffering; by slide 47 of 12, "
    "my brain switched to power-saving mode."
)


def validate(text: str) -> str:
    if not 1 <= len(text) <= 160:
        raise ValueError(f"excuse must be 1-160 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if text != text.strip() or "  " in text:
        raise ValueError("excuse must not have stray whitespace")
    # The em dash must survive a UTF-8 round trip byte-for-byte.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("excuse must be valid UTF-8 text")
    return text


def main() -> None:
    text = validate(EXCUSE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
