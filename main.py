#!/usr/bin/env python3
"""Write the stored Friday-deploy one-liner to the output directory."""

import os
from pathlib import Path


def load_line() -> str:
    """Read the stored one-liner next to this script."""
    source = Path(__file__).resolve().parent / "line.txt"
    return source.read_text(encoding="utf-8").strip()


def main() -> None:
    line = load_line()
    if not line or "\n" in line or "\r" in line:
        raise ValueError("line must be a single non-empty line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(line)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
