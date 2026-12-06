#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes one line of plain text to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt): the cat's name and the real reason behind it.

Stdlib only, deterministic, no network. The line is 119 characters in
its revised form, well inside the 280-character gate.

The line (v2, revised): Tax, because the moment I sit down to work, he
parades across the keyboard and takes his cut -- usually the delete key.
Revision: v1 said "every time I sit down to work, he walks across the
keyboard"; v2 tightens the opening to "the moment I sit down to work"
(one incident, happening now) and swaps "walks" for "parades", which
paints the cat's self-importance in one stroke instead of just reporting
movement. The delete-key twist is unchanged: it is the punch.
"""

import os

ENTRY = (
    "Tax, because the moment I sit down to work, he parades "
    "across the keyboard and takes his cut -- usually the delete key."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
