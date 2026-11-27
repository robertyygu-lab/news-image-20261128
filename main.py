#!/usr/bin/env python3
"""Copy entry.png to the output directory for the make.fun news-image bounty.

Standard library only. No network access. The program validates the
image before copying, then verifies the copy with SHA-256 and exits
non-zero if anything is wrong.
"""

import hashlib
import os
import shutil
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = os.path.join(output_dir, "entry.png")

    if not os.path.isfile(source):
        return fail("entry.png not found next to main.py")

    with open(source, "rb") as handle:
        header = handle.read(8)
    if header != PNG_SIGNATURE:
        return fail("entry.png is not a PNG file")

    size = os.path.getsize(source)
    if size <= 0:
        return fail("entry.png is empty")
    if size > MAX_BYTES:
        return fail("entry.png is %d bytes, over the 1 MiB limit" % size)

    expected = sha256_of(source)

    os.makedirs(output_dir, exist_ok=True)
    shutil.copyfile(source, target)

    actual = sha256_of(target)
    if actual != expected:
        return fail("SHA-256 mismatch after copy")

    print("wrote %s (%d bytes, sha256 %s)" % (target, size, actual))
    return 0


if __name__ == "__main__":
    sys.exit(main())
