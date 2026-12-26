#!/usr/bin/env python3
"""Write the wordless hamster-vs-croissant entry image to /output/entry.png.

The gag: a tiny hamster in a red rescue harness leans back and hauls a
rope tied around a giant bakery croissant balanced on a rolling pin,
leaving a trail of crumbs across a cozy kitchen counter. No text at all;
the strain and the tiny-versus-giant scale carry the joke.
"""

import os
import shutil

MAX_BYTES = 1048576  # 1 MiB gate limit
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate_entry(path: str) -> None:
    """Fail loudly if the bundled image would break the format gate."""
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise ValueError(f"entry.png must be 1..{MAX_BYTES} bytes, got {size}")
    with open(path, "rb") as fh:
        if fh.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            raise ValueError("entry.png is not a PNG file")


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    validate_entry(source)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
