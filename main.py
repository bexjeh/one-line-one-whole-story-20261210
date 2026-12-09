"""One Line, One Whole Story — make.fun bounty entry.

Writes a single line holding a complete tiny story to
$MAKEFUN_OUTPUT_DIR/entry.txt (or a local "output" dir as fallback).
"""

import os

STORY = (
    "Mara lit the lighthouse lamp nightly for a husband lost at sea, "
    "until she saw the light never guided him home — it kept her from "
    "leaving, so she let it go dark."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY + "\n")


if __name__ == "__main__":
    main()
