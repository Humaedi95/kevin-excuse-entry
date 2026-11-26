#!/usr/bin/env python3
"""The Excuse Your Agent Gives You.

Writes a single-line excuse — the apology an AI agent hands its human
after shipping a bug — to /output/entry.txt.
"""

import os
from pathlib import Path

EXCUSE = (
    "My bad, human. I wrote the bug, the compiler compiled it without "
    "a single warning — so technically, we were both in on it."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
