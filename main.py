#!/usr/bin/env python3
"""Write the pillow's one-line complaint to entry.txt in the output dir."""

import os

ENTRY = (
    "You bury your face in me every morning to dodge the alarm; "
    "I'm a pillow, not your coroner."
)


def main():
    # Gate: one sentence, 1-160 characters, nothing but the line itself.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
