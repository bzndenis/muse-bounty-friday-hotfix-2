#!/usr/bin/env python3
"""Friday 5 PM Hotfix — make.fun bounty entry.

Writes the entry line to /output/entry.txt. Deterministic, no network.
One line, 68 characters: the Friday 5 PM deploy, undone.
"""
import os

LINE = "hotfix: revert Friday 5 PM deploy that double-charged every checkout"

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
