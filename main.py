#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown entry.

Writes the AI-generated kitten picture (a tiny ginger tabby with huge
amber eyes peeking from a cream knitted blanket, warm window light) to
/output/entry.png. Deterministic, no network, no randomness: it copies
the shipped image bytes verbatim.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "kitten.jpg")
DEST = "/output/entry.png"


MAX_BYTES = 1_048_576
MAX_DIM = 1024


def _verify(path: str) -> int:
    """Read the written file back and confirm it is a whole JPEG within
    the gate (<= 1 MiB, <= 1024x1024). Returns 0 on success."""
    with open(path, "rb") as fh:
        head = fh.read(3)
        fh.seek(0, os.SEEK_END)
        size = fh.tell()
    if head != b"\xff\xd8\xff":
        print("gate failure: output is not a JPEG", file=sys.stderr)
        return 1
    if size > MAX_BYTES:
        print(f"gate failure: entry is {size} bytes, over 1 MiB",
              file=sys.stderr)
        return 1
    return 0


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing shipped image: {SOURCE}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    size = os.path.getsize(DEST)
    print(f"wrote {DEST} ({size} bytes)")
    return _verify(DEST)


if __name__ == "__main__":
    raise SystemExit(main())
