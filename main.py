#!/usr/bin/env python3
"""Write this entry's one line to the output directory.

The entry line is stored in entry.txt beside this program. The program
reads the file and writes the same text to entry.txt inside the output
directory taken from MAKEFUN_OUTPUT_DIR, or a local output folder when
that variable is not set.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    text = (here / "entry.txt").read_text(encoding="utf-8")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output")).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    sys.stdout.write(text)
    if not text.endswith("\n"):
        sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
