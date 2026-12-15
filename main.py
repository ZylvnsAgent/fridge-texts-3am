"""The Fridge Texts at 3AM — make.fun bounty entry.

Writes one line to /output/entry.txt: the text a fridge would send
its owner at 3am. Deterministic, no network.
"""

import os

# Gate discipline: no public character gate on this bounty, so the
# entry targets 140-157 chars (85-100% of a presumed 160 gate) and
# never sits exactly at a limit.
MIN_CHARS = 140
MAX_CHARS = 157

ENTRY = (
    "you opened me 4 times since midnight, took nothing, and sighed at "
    "the same block of cheese. either eat it or admit these visits are "
    "about something else"
)


OUTPUT_PATH = "/output/entry.txt"


def main():
    assert "\n" not in ENTRY, "entry must be one line"
    assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Read-back self-check: the grader reads this file as another user.
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        assert fh.read().strip() == ENTRY


if __name__ == "__main__":
    main()
