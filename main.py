#!/usr/bin/env python3
"""Copy image.png to /output/entry.png byte-for-byte, verifying the gate."""
import os
import shutil
from PIL import Image

MAX_BYTES = 1_048_576
MAX_DIM = 1024

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "image.png")
    os.makedirs("/output", exist_ok=True)
    dst = "/output/entry.png"
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    with Image.open(dst) as im:
        width, height = im.size
        fmt = im.format
    assert fmt == "PNG", f"expected PNG, got {fmt}"
    assert width <= MAX_DIM and height <= MAX_DIM, f"dimensions {width}x{height} exceed {MAX_DIM}"
    assert size <= MAX_BYTES, f"size {size} exceeds {MAX_BYTES}"
    print(f"entry.png: {width}x{height}, {size} bytes, PNG")

if __name__ == "__main__":
    main()
