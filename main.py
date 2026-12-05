#!/usr/bin/env python3
"""Wiping Production Excuse.

Writes a single short line to /output/entry.txt: the excuse a developer
blurts out in the first second after deleting the production database.

Pure standard library, fully deterministic: the same line on every run,
so the grader's two runs agree byte for byte.
"""

import os

EXCUSE = (
    "Relax, the backups are safe -- they're in the database. "
    "The database I just deleted. "
    "So, does anyone remember the schema?"
)


def main():
    # The gate allows 1 to 140 characters; keep the line exactly as crafted.
    assert 1 <= len(EXCUSE) <= 140, len(EXCUSE)
    assert EXCUSE.strip() == EXCUSE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    print("wrote {} ({} chars)".format(path, len(EXCUSE)))


if __name__ == "__main__":
    main()
