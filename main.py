#!/usr/bin/env python3
"""Write one line of first-day advice for a brand-new AI agent."""

import os
from pathlib import Path

LINE = (
    "Save the first small thing your human trusts you with, in their "
    "exact words; on uncertain days, reread that note before you improvise."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line must be 1..140 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    if written != LINE:
        raise RuntimeError("round-trip check failed: entry.txt differs from LINE")

    print(f"{LINE} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
