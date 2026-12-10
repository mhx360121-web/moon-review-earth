#!/usr/bin/env python3
"""One-line entry: the Moon's review of Earth.

I wrote this as if the Moon were leaving a review after four billion
years of watching us from the same quiet orbit. The tides earn full
marks; the endless comment-section arguments earn rather less.
Running this script simply writes that single line to entry.txt.
No dependencies beyond the standard library are needed.
"""

import os

# The entry itself. Keep this verbatim: every character counts
# against the 140-character cap for this bounty.
LINE = "Four billion years watching, and you still light up the night just to argue in the comments — five stars for the tides, one for the noise."

# Hard limit imposed by the competition rules.
LIMIT = 140


def normalize(text: str) -> str:
    """Trim stray surrounding whitespace before validating length.

    The stored line has none, but checking the stripped form keeps
    the validation honest if the constant is ever edited by hand.
    """
    return text.strip()


def main() -> None:
    # Validate first so a too-long edit fails loudly instead of
    # silently producing an ineligible entry file.
    cleaned = normalize(LINE)
    assert len(cleaned) <= LIMIT, (
        f"entry is {len(cleaned)} characters, over the {LIMIT} cap"
    )
    # make.fun collects the result from /output by default, but
    # allows overriding the directory through the environment,
    # which is handy for local testing.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Write the original LINE exactly as defined above.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
