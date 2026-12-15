#!/usr/bin/env python3
"""Write one painfully honest excuse to entry.txt."""

import os

LINE = (
    "Honestly, I rehearsed this excuse to the shampoo bottle for "
    "20 minutes; it believed me, which makes it more forgiving than you."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
