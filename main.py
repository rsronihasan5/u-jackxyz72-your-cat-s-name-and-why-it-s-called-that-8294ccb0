#!/usr/bin/env python3
"""make.fun entry: Your Cat's Name and Why It's Called That: One Line.

Writes one line of plain text -- our cat Tax and the real reason behind
his name -- to /output/entry.txt.

The line (266 characters):
    We named our cat Tax because he takes a cut of everything that enters
    this house: a bite of your sandwich, the warm spot on your chair, half
    your blanket, and he even taxes the dog's dinner, perched on the bowl's
    edge while the poor dog waits politely for his share.
"""

import os

ENTRY = (
    "We named our cat Tax because he takes a cut of everything that enters "
    "this house: a bite of your sandwich, the warm spot on your chair, half "
    "your blanket, and he even taxes the dog's dinner, perched on the bowl's "
    "edge while the poor dog waits politely for his share."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Remove a stale file only; never remove the output directory itself.
    if os.path.exists(OUTPUT_PATH):
        os.unlink(OUTPUT_PATH)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # The grader requires mode 0644 on the output file.
    os.chmod(OUTPUT_PATH, 0o644)
    # Self-check: the gate needs UTF-8 text of 1 to 280 characters, not
    # only white space. Fail loudly here rather than shipping a bad file.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if not 1 <= len(written) <= 280 or not written.strip():
        raise SystemExit("entry.txt failed the gate: %r" % written)
    if written != ENTRY:
        raise SystemExit("entry.txt does not match the entry")


if __name__ == "__main__":
    main()
