"""One-line late excuse entry for make.fun program/v1.

Writes the entry text to /output/entry.txt, falling back to a local
output/entry.txt when /output is not available (local verification).
"""

import os

# Tightened pass: cut filler so the punch word lands last, single sentence.
ENTRY = "Sorry I'm late, my coat got stuck in a taxi door and I toured the block waving like royalty."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
