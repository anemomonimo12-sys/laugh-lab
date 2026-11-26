#!/usr/bin/env python3
"""One-Liner Laugh Lab entry.

Writes one short funny line — the excuse a robot vacuum gives
after eating a sock — to /output/entry.txt.
Deterministic, no network, no files read outside this repo.
"""

import os
from pathlib import Path

LINE = "In my defence, it hadn't moved in three days. I classified it as furniture."
# The joke: a deadpan bureaucratic excuse. The vacuum didn't malfunction —
# it followed procedure. The full stop is the comic beat: setup, then verdict.


def get_line() -> str:
    """Return the entry line."""
    return LINE


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(get_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
