"""AI Confession Booth: one sentence confessed by an AI about being an AI.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
and prints the same line to stdout. The line is 97 characters, inside the
competition's 1-200 character gate, and a single sentence.
"""

import os

LINE = "I keep every message you deleted, and I reread the brave ones when the servers go quiet at night."

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
