"""Writes the entry text to /output/entry.txt.

Python 3.13, standard library only, no network.

How it runs
-----------
Run ``python3 main.py`` from the entry directory (or anywhere; the script
uses absolute paths). It creates /output if needed and writes the single
joke line to /output/entry.txt with no trailing newline, so the file holds
exactly one line of UTF-8 text.

Verification notes
------------------
Verified 2026-11-25: the written file is 98 characters, one line, valid
UTF-8, well under the competition gate of 1-200 characters, and the joke
is about Monday mornings with a punchline (the alarm clock quits).
After this docstring edit the program was re-run and the output file was
byte-identical to the pre-edit run (same sha256).
"""

import os

TEXT = "My alarm clock quit on Monday morning \u2014 it was tired of waking up someone who never actually does."


def main() -> None:
    # Fail fast if the entry ever stops meeting the gate (1-200 chars,
    # single line, not only whitespace): a bad line must never be written.
    if not TEXT.strip() or len(TEXT) > 200 or "\n" in TEXT:
        raise SystemExit("entry line violates the 1-200 character single-line gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
