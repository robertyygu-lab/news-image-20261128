"""Entry for make.fun bounty news-image-20261127.

Sums up the world news of Friday 27 November 2026 in one image.

The entry image lives in this repository as source.png. This program
resizes it to exactly 1024 x 1024 pixels with PIL's LANCZOS filter and
writes the result as a PNG to /output/entry.png (or to the directory
named by MAKEFUN_OUTPUT_DIR when that is set, for local runs).

The transform is fixed and deterministic: the same input always
produces the same output bytes, and no network is used.
"""

import os
from pathlib import Path

from PIL import Image

SOURCE = Path(__file__).resolve().parent / "source.png"
SIZE = (1024, 1024)


def render(source: Path, out_path: Path) -> Path:
    """Resize the source image to SIZE and write it as a PNG."""
    with Image.open(source) as image:
        resized = image.convert("RGB").resize(SIZE, Image.LANCZOS)
        resized.save(out_path, format="PNG", optimize=True)
    return out_path


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    render(SOURCE, out_dir / "entry.png")


if __name__ == "__main__":
    main()
