#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun bounty entry.

Writes a single line — one thing a CAPTCHA challenge says to a human
proving they are not a robot — to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Deterministic: the same bytes on every run.
"""

import os
from pathlib import Path

LINE = "Select all images with a bicycle. Incorrect. Interesting. The bicycles were never the test."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Exact bytes, no trailing newline: the gate counts 1-200 characters.
    (out_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
