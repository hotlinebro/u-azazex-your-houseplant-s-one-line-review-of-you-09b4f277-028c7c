#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun entry.

Writes one line (the houseplant's own one-line review of its caretaker)
to /output/entry.txt. Deterministic, no network, no secrets, no files
outside this repo.
"""

import os

ENTRY = (
    "I rated my human one leaf out of five. The sunlight is great, "
    "the watering is a rumor, and he only notices me when I start "
    "dying dramatically."
)


def main():
    # Gate check, mirroring RULES.txt: entry must be 1-199 chars, not
    # only whitespace. Fail loudly instead of writing an invalid entry.
    stripped = ENTRY.strip()
    if not 1 <= len(stripped) <= 199:
        raise SystemExit(
            "entry is %d chars after strip, must be 1-199" % len(stripped)
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
