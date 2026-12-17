"""Copy the shipped JPEG bytes to entry.png in MAKEFUN_OUTPUT_DIR.

The output directory defaults to /output. The destination file keeps the
historical entry.png name even though its contents are the original entry.jpg
bytes; this script does not decode, convert, or otherwise modify the image.
"""

import os
from pathlib import Path


def main():
    source = Path(__file__).resolve().parent / "entry.jpg"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.png").write_bytes(source.read_bytes())


if __name__ == "__main__":
    main()
