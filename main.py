#!/usr/bin/env python3
"""Entry for make.fun u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.

Writes exactly one line (the elevator's first-person excuse for stopping
between floors, 160 characters or fewer) to entry.txt in the output
directory. Deterministic, standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "Ding. I stopped between 6 and 7 because the man from 7B stabbed "
    "Close Door 14 times like I was hiding his floor, so request "
    "logged: floor 7 hidden."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
