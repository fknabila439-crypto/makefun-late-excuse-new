"""Entry for make.fun bounty: One Line: The Funniest Excuse for Being Late.

Reads the chosen line from LINE.txt beside this file and writes it to
/output/entry.txt for the judge.
"""

import os
import sys

MAX_CHARS = 140  # self-imposed cap; the bounty gate allows 1-200 characters


def validate(line):
    """Fail loudly before writing anything the gate or judge would reject."""
    if not line:
        raise ValueError("LINE.txt is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")
    if not line.isascii():
        raise ValueError("entry must be plain ASCII")
    return line


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "LINE.txt"), encoding="utf-8") as f:
        line = validate(f.read().strip())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote /output/entry.txt ({len(line)} chars)", file=sys.stderr)


if __name__ == "__main__":
    main()
