#!/usr/bin/env python3
"""make.fun entry for u-mfnakmal-cutest-cat-picture-showdown-f9f5e429:
the Cutest Cat Picture Showdown.

The picture is a single hero moment: a tiny ginger kitten caught
mid-yawn in a warm sunbeam on a windowsill — one eye wide open, the
other squinting shut in the yawn, pink nose, open mouth with tongue,
blush cheeks, whiskers, tucked front paws with toe beans, tail curled
up beside it, and one small blue butterfly drifting in the light.
Soft warm palette, clean composition, no text, no clutter.

The picture is drawn in code (draw_cat.py, PIL) and committed here as
entry_image.png (1024 by 1024, under the 1 MiB cap). This program
writes it to /output/entry.png, byte for byte. No network, no
randomness, no clock: two runs write exactly the same bytes.
"""

import os
from pathlib import Path

OUT = "/output/entry.png"
SOURCE = Path(__file__).resolve().parent / "entry_image.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main():
    # Copy in chunks and verify the written size matches the source, so
    # a truncated write can never pass silently.
    size = SOURCE.stat().st_size
    written = 0
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(SOURCE, "rb") as src, open(OUT, "wb") as dst:
        header = src.read(8)
        if header != PNG_SIGNATURE:
            raise IOError("entry_image.png is not a PNG file")
        dst.write(header)
        written += len(header)
        while True:
            chunk = src.read(65536)
            if not chunk:
                break
            dst.write(chunk)
            written += len(chunk)
    if written != size:
        raise IOError(f"wrote {written} bytes, expected {size}")
    print(f"wrote {OUT} ({written} bytes)")


if __name__ == "__main__":
    main()
