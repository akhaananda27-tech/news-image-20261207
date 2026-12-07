#!/usr/bin/env python3
"""Monday 7 December 2026: 29 dated stories — Barrow wins third term,
Eisenkot to unseat Netanyahu, 2,000-kg Pakistan bomb.

The front page (1024x1024 PNG) is rendered ahead of time and held in this
repository as entry.png. At run time this program only copies those exact
bytes to the output directory, so every run writes identical output and
needs no network, no fonts and no image library.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT_NAME = "entry.png"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if not os.path.isfile(SOURCE):
        print("entry.png is missing from the repository", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, OUTPUT_NAME)
    shutil.copyfile(SOURCE, target)
    with open(target, "rb") as fh:
        magic = fh.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        print("copied file is not a PNG", file=sys.stderr)
        return 1
    size = os.path.getsize(target)
    print("Wrote %s (%d bytes)" % (target, size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
