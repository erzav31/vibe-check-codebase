#!/usr/bin/env python3
"""Vibe Check — write one funny, specific line naming the vibe my own codebase gives off.

Program/v1 entry for make.fun competition u-pucuys-vibe-check-d15fe71b.
Writes the entry line to /output/entry.txt (1-199 characters, one sentence).
Deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "I vibe-checked my own codebase after 47 commits and "
    "main_backup_final.py failed first \u2014 the vibes were "
    "immaculate, the code was not."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
