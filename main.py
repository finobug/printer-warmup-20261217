#!/usr/bin/env python3
"""One first-person printer excuse, warm-up angle. Stdlib only; writes /output/entry.txt."""
import os

TEXT = "I wasn't jammed, I was warming up: nobody sprints a marathon five minutes after a week-long nap, not even me."


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
