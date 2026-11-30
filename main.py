#!/usr/bin/env python3
"""Dog showdown entry runner.

Takes the picture this repo ships — a golden puppy bundled
as assets/dog.jpg — and places an exact copy of it at
$MAKEFUN_OUTPUT_DIR/entry.png, falling back to /output when
that variable is unset.

What the picture shows: a cream golden retriever puppy,
barely bigger than the blanket it is wrapped in, face and
front paws poking out of soft knitting, head cocked to one
side, dark eyes fixed on the viewer, morning sun coming
through a window on the left.

The sealed gate only accepts a complete PNG or JPEG no
larger than 1 MiB (1,048,576 bytes) and no wider or taller
than 1024 pixels. Our asset is a JPEG of 1024 by 683 at
about 116 KiB, comfortably inside those caps. Before
anything is written the asset is checked end to end, and
after the write the file on disk is read back and compared
byte for byte, so a run either lands an exact copy or
fails loudly instead of landing something half-written.

Only the standard library is used. Because the output is
a verbatim copy of a fixed asset, every run lands the
same bytes — run it twice and the two outputs match
exactly.
"""

import hashlib
import os
import struct
import sys
from pathlib import Path

SIZE_LIMIT = 1_048_576
DIM_LIMIT = 1024
IMAGE_FILE = "dog.jpg"

JPEG_SOI = b"\xff\xd8"
JPEG_EOI = b"\xff\xd9"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def _jpeg_dimensions(blob):
    """Width and height of a JPEG blob, from its first SOF segment."""
    if not blob.startswith(JPEG_SOI):
        raise ValueError("missing JPEG start marker")
    cursor = 2
    total = len(blob)
    while cursor + 4 <= total:
        if blob[cursor] != 0xFF:
            raise ValueError("bad marker at byte %d" % cursor)
        code = blob[cursor + 1]
        if code == 0xD9:  # end of image before any frame header
            break
        if code == 0xD8 or 0xD0 <= code <= 0xD7:
            cursor += 2
            continue
        (seg_len,) = struct.unpack_from(">H", blob, cursor + 2)
        if seg_len < 2 or cursor + 2 + seg_len > total:
            raise ValueError("truncated segment at byte %d" % cursor)
        if code in (0xC0, 0xC1, 0xC2):
            if seg_len < 7:
                raise ValueError("frame header too short")
            height, width = struct.unpack_from(">HH", blob, cursor + 5)
            return width, height
        cursor += 2 + seg_len
    raise ValueError("no frame header in JPEG")


def _png_dimensions(blob):
    """Width and height of a PNG blob, from its IHDR chunk."""
    if not blob.startswith(PNG_MAGIC):
        raise ValueError("missing PNG signature")
    if len(blob) < 24 or blob[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR chunk")
    width, height = struct.unpack_from(">II", blob, 16)
    return width, height


def inspect(blob):
    """Return (kind, width, height) for a JPEG or PNG blob."""
    if blob.startswith(JPEG_SOI):
        if not blob.endswith(JPEG_EOI):
            raise ValueError("JPEG is missing its end marker")
        return "JPEG", *_jpeg_dimensions(blob)
    if blob.startswith(PNG_MAGIC):
        return "PNG", *_png_dimensions(blob)
    raise ValueError("asset is neither JPEG nor PNG")


def run():
    asset_path = Path(__file__).resolve().parent / "assets" / IMAGE_FILE
    blob = asset_path.read_bytes()

    if len(blob) > SIZE_LIMIT:
        print("FAIL: picture is %d bytes, over the %d cap"
              % (len(blob), SIZE_LIMIT), file=sys.stderr)
        return 1
    try:
        kind, width, height = inspect(blob)
    except ValueError as problem:
        print("FAIL: %s" % problem, file=sys.stderr)
        return 1
    if width > DIM_LIMIT or height > DIM_LIMIT:
        print("FAIL: picture is %dx%d, over the %dx%d cap"
              % (width, height, DIM_LIMIT, DIM_LIMIT), file=sys.stderr)
        return 1

    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    staging = target.with_suffix(".png.tmp")
    staging.write_bytes(blob)
    os.replace(staging, target)

    if target.read_bytes() != blob:
        print("FAIL: entry on disk differs from the asset",
              file=sys.stderr)
        return 1

    digest = hashlib.sha256(blob).hexdigest()
    print("entry.png: %s %dx%d, %d bytes, sha256 %s"
          % (kind, width, height, len(blob), digest))
    return 0


if __name__ == "__main__":
    sys.exit(run())
