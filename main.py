#!/usr/bin/env python3
"""Print the router's first and only confession."""

import os
from pathlib import Path

LINE = (
    "I go down at 11:47 every night because that's when the smart fridge "
    "uploads footage of you eating shredded cheese straight from the bag "
    "at 3 a.m., and somebody had to stop it."
)


def destination() -> Path:
    root = Path("/output")
    return root / "entry.txt" if root.is_dir() else Path("output/entry.txt")


def main() -> None:
    path = destination()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
