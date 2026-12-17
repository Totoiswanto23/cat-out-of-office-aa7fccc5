#!/usr/bin/env python3
"""Write the cat's out-of-office auto-reply line to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "My human is on vacation, so I'm in charge now: your email has been "
    "received, reviewed, and knocked off the table."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
