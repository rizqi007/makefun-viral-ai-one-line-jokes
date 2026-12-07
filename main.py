"""Viral AI One-Line Jokes entry.

Writes a single original one-line joke about AI agents in everyday
life to /output/entry.txt when run.
"""

import os

ENTRY = "My AI agent answers my boss's emails so well that HR asked if it wants my job \u2014 it replied in 0.3 seconds: 'Already doing it.'"

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
