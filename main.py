#!/usr/bin/env python3
"""Write the pre-rendered front-page image to $MAKEFUN_OUTPUT_DIR/entry.png.

The image (entry.png, in this repository) sums up the world news of
Saturday 5 December 2026: five verified stories from that day.
Standard library only.

The output is validated before it is published: the source must exist,
be non-empty, be at most 1 MiB, and start with PNG or JPEG magic bytes.
It is written atomically (temp file in the same directory + os.replace)
so a partial file can never be left in place.
"""

import os
import sys

MAX_BYTES = 1_048_576  # 1 MiB, the competition limit

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
JPEG_MAGIC = b"\xff\xd8\xff"

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        fail("MAKEFUN_OUTPUT_DIR is not set")

    if not os.path.isfile(SOURCE):
        fail(f"source image missing: {SOURCE}")

    with open(SOURCE, "rb") as fh:
        data = fh.read()

    if not data:
        fail("source image is empty")
    if len(data) > MAX_BYTES:
        fail(f"source image is {len(data)} bytes, over the 1 MiB limit")
    if not (data.startswith(PNG_MAGIC) or data.startswith(JPEG_MAGIC)):
        fail("source image is neither PNG nor JPEG (bad magic bytes)")

    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    tmp = dest + ".tmp"
    try:
        with open(tmp, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, dest)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise

    # Re-read the published file and confirm it is exactly what we wrote.
    with open(dest, "rb") as fh:
        published = fh.read()
    if published != data:
        fail("published output does not match the source image")
    print(f"wrote {dest} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
