#!/usr/bin/env python3
"""Write the one-line status update entry."""

import os
from pathlib import Path

LINE = (
    "Day 3 of the five-minute task: I named the progress bar Gerald, "
    "and Gerald just filed for a transfer."
)


def candidate_dirs():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield Path(env_dir)
    yield Path("/output")
    yield Path("./output")


def main():
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(LINE)}")
    last_error = None
    for directory in candidate_dirs():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
            return
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
