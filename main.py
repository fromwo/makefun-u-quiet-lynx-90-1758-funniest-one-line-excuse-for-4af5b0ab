#!/usr/bin/env python3
"""Write one funny excuse for being late to <output_dir>/entry.txt.

Output: exactly one line, UTF-8, 1-200 characters, not all whitespace.
Output dir defaults to /output; override locally with MAKEFUN_OUTPUT_DIR.
Deterministic: fixed text, no randomness, no network, no model calls.
"""

import os
from pathlib import Path

EXCUSE = "A goose blocked my driveway and refused to move until I applauded its dance routine."

def main() -> None:
    assert 1 <= len(EXCUSE) <= 200 and EXCUSE.strip(), "excuse must be 1-200 chars"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
