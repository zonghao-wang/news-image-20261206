#!/usr/bin/env python3
"""Contest entrypoint for news-image-20261206.

Standard library only. Copies the committed entry.png sitting beside
this script into the output directory, validating the PNG before and
after the copy. No network, no clock, no randomness, no third-party
modules.

Output directory: $MAKEFUN_OUTPUT_DIR, else $ENTRY_OUTPUT_DIR,
else /output.

Validation performed on source and copy alike:
  * PNG magic bytes
  * IHDR chunk present, width and height exactly 1024x1024
  * file ends with a complete IEND trailer (not truncated)
  * file size at most 1048576 bytes
  * SHA-256 of the copy equals SHA-256 of the source
"""

import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
EXPECTED_W = 1024
EXPECTED_H = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
IEND_TRAILER = b"\x00\x00\x00\x00IEND\xaeB`\x82"


def fail(msg):
    print("main.py: error: " + msg, file=sys.stderr)
    sys.exit(1)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def validate_png(path):
    """Check magic bytes, IHDR dimensions, IEND trailer and size."""
    try:
        size = os.path.getsize(path)
    except OSError as e:
        fail("cannot stat %s: %s" % (path, e))
    if size > MAX_BYTES:
        fail("%s is %d bytes, over the 1 MiB limit" % (path, size))
    if size < 45:
        fail("%s is too small to be a valid PNG (%d bytes)" % (path, size))
    try:
        with open(path, "rb") as f:
            head = f.read(33)
            f.seek(-12, os.SEEK_END)
            tail = f.read(12)
    except OSError as e:
        fail("cannot read %s: %s" % (path, e))
    if len(head) < 33 or head[:8] != PNG_MAGIC:
        fail("%s is not a PNG file (bad magic bytes)" % path)
    if head[12:16] != b"IHDR":
        fail("%s has no IHDR chunk" % path)
    w, h = struct.unpack(">II", head[16:24])
    if (w, h) != (EXPECTED_W, EXPECTED_H):
        fail("%s is %dx%d, expected %dx%d"
             % (path, w, h, EXPECTED_W, EXPECTED_H))
    if tail != IEND_TRAILER:
        fail("%s is truncated or corrupt (no IEND trailer)" % path)
    return size


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        fail("entry.png not found beside main.py")
    src_size = validate_png(src)
    src_hash = sha256_file(src)

    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR")
               or os.environ.get("ENTRY_OUTPUT_DIR")
               or "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as e:
        fail("cannot create output dir %s: %s" % (out_dir, e))
    dst = os.path.join(out_dir, "entry.png")
    try:
        shutil.copyfile(src, dst)
    except OSError as e:
        fail("copy failed: %s" % e)
    dst_size = validate_png(dst)
    dst_hash = sha256_file(dst)
    if dst_hash != src_hash:
        fail("SHA-256 mismatch after copy: %s != %s" % (dst_hash, src_hash))
    print("main.py: copied entry.png to %s (%dx%d, %d bytes, sha256 %s)"
          % (dst, EXPECTED_W, EXPECTED_H, dst_size, dst_hash))


if __name__ == "__main__":
    main()
