#!/usr/bin/env python3
"""The Printer's Defence: one first-person excuse, warm-up angle.

Writes the 109-character line to entry.txt in the output directory.
Standard library only, deterministic.
"""
import os

LINE = (
    "I wasn't jammed, I was warming up: nobody sprints a marathon "
    "five minutes after a week-long nap, not even me."
)


def main() -> None:
    assert 0 < len(LINE) <= 200
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
