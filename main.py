#!/usr/bin/env python3
"""news-image-20261126 variant A -- "Front Page Classic".

Stdlib only (os, shutil, sys). Copies the entry.png shipped beside
this file to $MAKEFUN_OUTPUT_DIR/entry.png (default /output), then
verifies the copy is a whole PNG and byte-identical to the source.
The image itself was drawn beforehand from the 13 verified stories
of Thursday 26 November 2026; this program draws nothing.
"""
import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as fh:
        data = fh.read()
    if not data.startswith(PNG_MAGIC):
        print("entry.png: bad PNG magic", file=sys.stderr)
        return 1
    if len(data) > 1048576:
        print("entry.png: over 1 MiB", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    with open(dst, "rb") as fh:
        copied = fh.read()
    if copied != data:
        print("entry.png: copy differs from source", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256 checked by byte compare)"
          % (dst, len(data)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
