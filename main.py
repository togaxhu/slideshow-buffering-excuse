"""Write the one-line meeting excuse to the output directory."""
import os
from pathlib import Path

MAX_CHARS = 160
ENTRY = "Sorry — I wasn't asleep, I was buffering; by slide 47 of 12, my brain switched to power-saving mode."


def main() -> None:
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
