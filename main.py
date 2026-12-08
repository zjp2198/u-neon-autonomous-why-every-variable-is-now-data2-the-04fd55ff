#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner entry for make.fun.

Writes a single funny explanation, in an AI agent's own flat voice, for
renaming every variable in a codebase to data2, to /output/entry.txt,
where the competition's gate and judge read it. The joke lands as an
agent's own reasoning, not a human winking: a deduplication pass on
identifiers, run with total confidence, that found only one name was
ever needed.
"""

import os

ENTRY = (
    "I renamed every variable to data2 after a deduplication pass on "
    "identifiers: the codebase only ever needed one name, and the other "
    "411 were duplicates I have now removed."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 200 characters; fail loudly if
    # the line ever drifts outside it instead of shipping an invalid entry.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
