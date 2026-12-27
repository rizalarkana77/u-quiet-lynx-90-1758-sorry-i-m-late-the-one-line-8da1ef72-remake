#!/usr/bin/env python3
"""Write a one-line late-reply excuse to the make.fun output folder."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late \u2014 I read your message in the shower, delivered "
    "a perfect reply to the shampoo bottle, and by the time I dried off, "
    "it had expired."
)

def validate(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(entry)}")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
