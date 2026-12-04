#!/usr/bin/env python3
"""Judge entrypoint for make.fun bounty news-image-20261203.

Copies the frozen editorial PNG (authored offline as entry.png next to this
file) to /output/entry.png. Standard library only, no network, no writes to
the source tree, byte-identical across runs.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print("copied", SRC, "->", DST, os.path.getsize(SRC), "bytes")


if __name__ == "__main__":
    main()
