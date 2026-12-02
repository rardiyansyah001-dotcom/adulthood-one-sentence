#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a single original one-sentence product review of being an adult
to /output/entry.txt. Deterministic: the same sentence every run, no
randomness, no network, no input files.
"""

import os

SENTENCE = (
    "Two stars: adulthood is paying full price for groceries, "
    "then eating dinner standing up over the sink."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    # The grader collects outputs as another user: make only the file
    # this program itself created readable (never chmod /output itself).
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
