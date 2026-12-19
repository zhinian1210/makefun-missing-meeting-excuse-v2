#!/usr/bin/env python3
"""Write one funny excuse for missing a meeting to entry.txt."""

import os
from pathlib import Path


LINE = (
    "Sorry I missed it: my calendar and I are in a "
    "trial separation, and it kept the meeting."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE.strip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
