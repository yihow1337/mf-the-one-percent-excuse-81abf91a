#!/usr/bin/env python3
"""Write the competition artifact: one line, the excuse a laptop gives at 1%."""
import os

# The one line lives in entry.txt; this program just copies it to the
# output dir, byte for byte, so every run writes identical output.
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.txt")


def main() -> None:
    with open(SRC, "r", encoding="utf-8") as f:
        line = f.read()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
