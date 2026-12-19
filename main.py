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


def write_entry(target: Path) -> None:
    """Create the output directory and write the entry line to it."""
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


def main() -> None:
    try:
        write_entry(output_dir())
    except OSError:
        # The configured or system output path may be unavailable in a
        # local checkout, so fall back to a directory beside the entry.
        write_entry(Path("./output"))


if __name__ == "__main__":
    main()
