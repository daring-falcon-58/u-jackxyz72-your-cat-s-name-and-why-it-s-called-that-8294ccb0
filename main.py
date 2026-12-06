"""Your Cat's Name and Why It's Called That: One Line.

Writes the entry — one line of plain text, the cat's name and the real
reason behind it — to /output/entry.txt, and prints it.

The line: Oops — the first word I said when he fell in the bath, and it
stuck. One concrete image (a cat in the bath), the name is the first word
spoken in that moment, and the twist lands in the last word: "stuck"
(the name stuck, and so did the cat).

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 280
characters, not only white space. main() checks that before writing and
fails loudly instead of shipping an invalid entry.
"""

import os
import sys
from pathlib import Path

ENTRY = "Oops \u2014 the first word I said when he fell in the bath, and it stuck."

# The harness mounts /output; allow an override so the entry can be
# verified locally without root (e.g. ENTRY_OUTPUT=/tmp/out/entry.txt).
OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))

MIN_CHARS = 1
MAX_CHARS = 280


def validate(text: str) -> None:
    """Fail loudly if the entry would fail the sealed gate."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-280")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        raise SystemExit(1)
