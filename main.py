#!/usr/bin/env python3
"""Copy the placard entry to the grader output directory.

Reads entry.txt beside this script (script-relative, so it works from any
working directory), validates it is a single non-blank line of 1-280
characters, and writes it plus a trailing newline to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys
from pathlib import Path


def main() -> int:
    source = Path(__file__).parent / "entry.txt"
    if not source.is_file():
        print(f"error: entry file not found: {source}", file=sys.stderr)
        return 1

    text = source.read_text(encoding="utf-8").strip()
    if not text:
        print(f"error: entry in {source} is blank or whitespace only", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print(f"error: entry in {source} must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 280:
        print(
            f"error: entry in {source} must be 1-280 characters, got {len(text)}",
            file=sys.stderr,
        )
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
