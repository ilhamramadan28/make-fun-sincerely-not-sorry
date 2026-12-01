#!/usr/bin/env python3
"""Sincerely Not Sorry: a housecat's one-line apology for the coffee spill."""
import os

LINE = "Sorry about the coffee on your keyboard: the cup was in my sunbeam, my tail was on duty, and frankly the space bar needed a bath."

def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    if not (1 <= len(LINE) <= 200):
        raise ValueError("entry must be 1-200 characters, got %d" % len(LINE))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
