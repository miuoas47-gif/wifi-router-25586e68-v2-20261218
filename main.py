#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes a single-line router confession to entry.txt in the output
directory ($OUTPUT_DIR, else $MAKEFUN_OUTPUT_DIR, else /output).
Stdlib only, no network, no arguments, deterministic.
"""
import os
from pathlib import Path

LINE = (
    "I don't drop at midnight from overload — your 47 open tabs "
    "unionized, and I'm honoring their demand for weekends off."
)


def main() -> None:
    out_dir = Path(
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
