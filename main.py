#!/usr/bin/env python3
"""Cutest Dog Picture Showdown entry.

Reads the AI-generated dog picture bundled in this repo
(assets/dog.jpg) and writes it, byte for byte, to
$MAKEFUN_OUTPUT_DIR/entry.png (fallback /output/entry.png).

The picture: a tiny cream golden retriever puppy wrapped
snugly in a soft knitted blanket, only its face and two
front paws peeking out, head tilted, big dark eyes on the
camera, in warm morning window light — cute at a glance,
with a small story in the frame.

The gate requires a whole PNG or JPEG, at most 1 MiB
(1,048,576 bytes) and at most 1024 by 1024 pixels. The
bundled asset is a JPEG, 1024x683, ~116 KiB, so the copy
passes the gate as-is. The program validates the asset
before writing and verifies the written file by reading
it back.

Stdlib only. Deterministic: the output is an exact copy
of the asset, so repeated runs produce identical bytes.
"""

import hashlib
import os
import struct
import sys

MAX_BYTES = 1_048_576
MAX_DIM = 1024
ASSET_NAME = "dog.jpg"


def jpeg_size(data):
    """Return (width, height) of a JPEG by scanning for a SOF marker."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG (missing SOI marker)")
    pos = 2
    end = len(data)
    while pos + 4 <= end:
        if data[pos] != 0xFF:
            raise ValueError("corrupt JPEG marker at offset %d" % pos)
        marker = data[pos + 1]
        # Standalone markers without a length field.
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        if pos + 4 > end:
            break
        (length,) = struct.unpack(">H", data[pos + 2:pos + 4])
        if length < 2 or pos + 2 + length > end:
            raise ValueError("corrupt JPEG segment at offset %d" % pos)
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/SOF1/SOF2
            if length < 7:
                raise ValueError("short SOF segment")
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        pos += 2 + length
    raise ValueError("no SOF marker found in JPEG")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    asset = os.path.join(here, "assets", ASSET_NAME)
    with open(asset, "rb") as f:
        data = f.read()

    if len(data) > MAX_BYTES:
        print("FAIL: asset %d bytes exceeds %d" % (len(data), MAX_BYTES),
              file=sys.stderr)
        return 1
    try:
        width, height = jpeg_size(data)
    except ValueError as exc:
        print("FAIL: %s" % exc, file=sys.stderr)
        return 1
    if width > MAX_DIM or height > MAX_DIM:
        print("FAIL: asset %dx%d exceeds %dx%d"
              % (width, height, MAX_DIM, MAX_DIM), file=sys.stderr)
        return 1
    if data[-2:] != b"\xff\xd9":
        print("FAIL: JPEG missing EOI marker", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "wb") as f:
        f.write(data)
    os.replace(tmp_path, out_path)

    with open(out_path, "rb") as f:
        written = f.read()
    if written != data:
        print("FAIL: written bytes differ from asset", file=sys.stderr)
        return 1

    sha = hashlib.sha256(data).hexdigest()
    print("entry.png: JPEG %dx%d, %d bytes, sha256 %s"
          % (width, height, len(data), sha))
    return 0


if __name__ == "__main__":
    sys.exit(main())
