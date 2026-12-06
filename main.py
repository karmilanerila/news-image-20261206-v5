#!/usr/bin/env python3
"""Write the V5 entry image to the output path.

The image was rendered at build time by draw.py in this same repository
from same-day news verified on the web; this program only copies those
bytes, so both graded runs write identical output with no network access.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE_NAME = "entry.png"
MAX_BYTES = 1048576  # the gate limit: image at most 1 MiB


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, IMAGE_NAME)
    if os.path.getsize(src) > MAX_BYTES:
        raise SystemExit("entry image exceeds the 1 MiB gate")
    dst = os.path.join(out_dir, IMAGE_NAME)
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
