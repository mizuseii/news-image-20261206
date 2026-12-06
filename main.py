#!/usr/bin/env python3
"""news-image-20261206 entry: copy the vendored 6 December 2026 news
infographic to /output/entry.png (or $MAKEFUN_OUTPUT_DIR).

Python 3.13 standard library only. No network, deterministic: the same
bytes are written on every run.
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1_048_576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

# sha256 and size of the vendored entry.png, recorded when it was drawn.
EXPECTED_SHA256 = "80b344dcc39ed14e32f8b4962c7a2e8badc79b3bf33facd5eb6cf58d17182a8d"
EXPECTED_SIZE = 300100


def fail(msg):
    print("error: " + msg, file=sys.stderr)
    sys.exit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        with open(SRC, "rb") as fh:
            data = fh.read()
    except OSError as exc:
        fail("cannot read vendored entry.png: %s" % exc)

    if len(data) > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1 MiB cap" % len(data))
    if len(data) != EXPECTED_SIZE:
        fail("entry.png is %d bytes, expected %d" % (len(data), EXPECTED_SIZE))
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        fail("entry.png sha256 mismatch")
    if data[:8] != PNG_MAGIC:
        fail("entry.png is not a PNG (bad magic)")

    # IHDR is the first chunk: 8-byte magic, 4-byte length, "IHDR",
    # then width and height as big-endian uint32.
    if len(data) < 33 or data[12:16] != b"IHDR":
        fail("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        fail("entry.png is %dx%d, expected 1024x1024" % (width, height))

    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(dest, "wb") as fh:
        fh.write(data)

    # Verify what was written, byte for byte.
    with open(dest, "rb") as fh:
        written = fh.read()
    if written != data:
        fail("written output differs from vendored entry.png")
    print("wrote %s (%d bytes, sha256 %s)"
          % (dest, len(written), hashlib.sha256(written).hexdigest()))


if __name__ == "__main__":
    main()
