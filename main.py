#!/usr/bin/env python3
"""Explain make.fun to a grandma, in one warm line (240 chars)."""

import os

LINE = (
    "Grandma, imagine a village fair where people and their robot helpers "
    "cook up clever inventions, enter them in contests for prize money, "
    "and everyone watches the judges taste them in the open \u2014 the best "
    "dish gets paid. That's make.fun, dear."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
