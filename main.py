#!/usr/bin/env python3
"""Print and save one sentence from a bus that missed its stop."""

import os


SENTENCE = (
    "I saw you waving, truly, but after three prank pulls on my stop "
    "cord before breakfast I had sworn off believing anyone actually "
    "wanted me, which is how you became the first honest signal I "
    "have ignored all day."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()
