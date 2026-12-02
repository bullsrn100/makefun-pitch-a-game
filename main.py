"""Pitch a Game in One Line — entry program.

Writes a single one-line game pitch (max 140 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Stdlib only, deterministic, no network.
"""

import os

PITCH = (
    "EMBER ARCHIVE: each night the library burns a book \u2014 "
    "play its story to the ending and smuggle the last page out "
    "before it turns to ash."
)


def main():
    # Gate: the entry must be 1-140 characters of non-whitespace text.
    assert 1 <= len(PITCH) <= 140, f"pitch is {len(PITCH)} chars"
    assert PITCH.strip(), "pitch is only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
