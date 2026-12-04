#!/usr/bin/env python3
"""Entry point for news-image-20261203.

Validates the pre-drawn news.png (PNG signature, every chunk's CRC,
1024x1024, at most 1 MiB) and copies it to $MAKEFUN_OUTPUT_DIR/entry.png
(default ./out/entry.png). Standard library only; no network.
"""
import binascii
import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "news.png")


def check_png(path):
    with open(path, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        raise SystemExit("news.png is %d bytes, over the 1 MiB limit" % len(data))
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("news.png has no PNG signature")
    pos = 8
    width = height = None
    seen_iend = False
    while pos < len(data):
        if pos + 8 > len(data):
            raise SystemExit("truncated PNG chunk header")
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 12 + length
        if end > len(data):
            raise SystemExit("truncated PNG chunk %r" % ctype)
        stored = struct.unpack(">I", data[end - 4:end])[0]
        actual = binascii.crc32(ctype + data[pos + 8:pos + 8 + length]) & 0xFFFFFFFF
        if stored != actual:
            raise SystemExit("bad CRC in PNG chunk %r" % ctype)
        if ctype == b"IHDR":
            width, height = struct.unpack(">II", data[pos + 8:pos + 16])
        if ctype == b"IEND":
            seen_iend = True
            if end != len(data):
                raise SystemExit("trailing bytes after IEND")
        pos = end
    if not seen_iend:
        raise SystemExit("no IEND chunk")
    if (width, height) != (1024, 1024):
        raise SystemExit("news.png is %sx%s, expected 1024x1024" % (width, height))
    return len(data)


def main():
    size = check_png(SRC)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "./out")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    print("validated news.png (%d bytes, 1024x1024) -> %s" % (size, dest))


if __name__ == "__main__":
    main()
