#!/usr/bin/env python3
"""Cutest Cat Photo Contest: writes the entry image to entry.png.

The picture is one cream kitten in a wide flower garden at golden hour,
up on its hind legs with both front paws reaching for an orange monarch
butterfly just out of reach, mouth open in mid-play, surrounded by pink,
purple, yellow and white flower beds. The image ships in the repository
as entry.png; this program only validates it against the competition
gate (whole PNG, at most 1 MiB, at most 1024x1024) and copies it to the
output directory.
"""

import os
import shutil
import struct
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def validate_png(path: str) -> tuple[int, int]:
    """Hard gate: whole PNG, at most 1 MiB and 1024x1024 (stdlib only).

    Returns the image dimensions on success.
    """
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB limit")
    with open(path, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG file")
    if header[12:16] != b"IHDR":
        raise SystemExit("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        raise SystemExit(f"entry.png is {width}x{height}, over the 1024x1024 limit")
    return width, height


def main() -> int:
    width, height = validate_png(SOURCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    print(f"wrote {dest}: {width}x{height}, {os.path.getsize(dest)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
