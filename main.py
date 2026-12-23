#!/usr/bin/env python3
"""One line, the fridge writing a dating profile, to /output/entry.txt.

MAKEFUN_OUTPUT_DIR stands in for /output when running it locally.
"""
import os
from pathlib import Path

LINE = (
    "Single. Opens me at 11:40pm, stares at the same opened ketchup from March, "
    "closes me. He needs someone who'll make him throw it out."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters")


if __name__ == "__main__":
    main()
