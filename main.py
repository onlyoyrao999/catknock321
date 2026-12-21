#!/usr/bin/env python3
"""Write one funny line: the excuse a cat gave for knocking it over."""
import os
from pathlib import Path

LINE = (
    "I didn't knock it over — I promoted it to the floor, where it "
    "finally gets the attention you only give things once they're broken."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
