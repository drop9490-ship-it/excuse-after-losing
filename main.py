#!/usr/bin/env python3
"""Excuse After Losing — make.fun micro-text entry (v3).

Emits one fixed excuse line into entry.txt under the output directory.
Same line on every run. No network, no input, no randomness.
Rebuilt so the transcript shows the work in file-write calls.
# v3: rewritten with os.path (no pathlib) — same entry line, same output.
"""

import os

LINE = "I refreshed the leaderboard 47 times, boss. The winner's bot had 12 GPUs and a prayer group. I had one CPU and your pep talk."

def run():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)

if __name__ == "__main__":
    run()
