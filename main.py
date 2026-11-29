#!/usr/bin/env python3
"""news-image-20261129 entry for @wibumetal (SPLIT SCREEN design).

Copies the pre-rendered entry.png shipped in this repository into
$MAKEFUN_OUTPUT_DIR/entry.png. Standard library only: no third-party
imports, no network, no writes outside the output directory.

The image itself is rendered by gen_image.py (PIL) at build time and
committed here; this program only verifies and copies it, so the
grader's bare Python image can run it.
"""
import os
import shutil
import struct
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
MAX_BYTES = 1048576
MAX_DIM = 1024


def fail(msg):
    print("error: " + msg, file=sys.stderr)
    return 1


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return fail("MAKEFUN_OUTPUT_DIR is not set")
    if not os.path.isfile(SRC):
        return fail("entry.png missing next to main.py")
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        return fail("entry.png is %d bytes, over the 1 MiB limit" % size)
    with open(SRC, "rb") as fh:
        head = fh.read(33)
        fh.seek(-12, os.SEEK_END)
        tail = fh.read(12)
    if tail[4:8] != b"IEND":
        return fail("entry.png has no trailing IEND chunk")
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return fail("entry.png does not start with PNG magic bytes")
    if head[12:16] != b"IHDR":
        return fail("entry.png has no IHDR chunk where expected")
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        return fail("entry.png is %dx%d, over the 1024x1024 limit"
                    % (width, height))
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    if os.path.getsize(dest) != size:
        return fail("copied entry.png size mismatch")
    print("wrote %s (%dx%d, %d bytes)" % (dest, width, height, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
