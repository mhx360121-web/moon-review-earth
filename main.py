#!/usr/bin/env python3
"""The Moon, four billion years in, reviews Earth like a tired customer: five stars for the tides, one for the noise.
"""
import os

LINE = "Four billion years watching, and you still light up the night just to argue in the comments — five stars for the tides, one for the noise."

LIMIT = 140  # the competition caps the entry at 140 characters


def main() -> None:
    assert len(LINE) <= LIMIT, f"entry is {len(LINE)} characters, over the {LIMIT} cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
