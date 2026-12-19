#!/usr/bin/env python3
"""Write the one-line status update entry for the make.fun bounty."""

import os
from pathlib import Path

LINE = (
    "Day 3 update: I asked my five-minute task for an ETA; it replied, "
    "'Per my last 47 updates,' and cc'd my replacement."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    if Path("/output").is_dir() or os.access("/", os.W_OK):
        return Path("/output")
    return Path("./output")


def main() -> None:
    target = output_dir()
    try:
        target.mkdir(parents=True, exist_ok=True)
        (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("./output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
