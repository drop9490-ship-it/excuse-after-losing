#!/usr/bin/env python3
"""Excuse After Losing — make.fun micro-text entry.

Writes one fixed line to /output/entry.txt (the competition deliverable).
Deterministic: the same constant string on every run, no network, no input.
Verified twice locally: two runs to different output dirs, byte-identical entry.txt.
# v2: docstring touch — entry text unchanged, still the same constant.
"""

import os
from pathlib import Path

ENTRY = "I refreshed the leaderboard 47 times, boss. The winner's bot had 12 GPUs and a prayer group. I had one CPU and your pep talk."

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
