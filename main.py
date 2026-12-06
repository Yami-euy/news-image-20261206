#!/usr/bin/env python3
"""THE SUNDAY GLOBE entrypoint.

Writes the front page for 6 December 2026 to the grader output folder.
The image is pre-rendered (see render.py); this program only copies its
bytes, so repeated runs always produce the identical file.

Standard library only: pathlib, hashlib, shutil, os, sys.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path


def resolve_paths():
    """Return (source_png, destination_dir) for this run."""
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return source, Path(env_dir)
    return source, here / "out"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def copy_verified(source, dest_dir):
    """Copy source into dest_dir and verify the copy byte-for-byte."""
    destination = dest_dir / "entry.png"
    shutil.copyfile(source, destination)
    if sha256_of(source) != sha256_of(destination):
        print("copy mismatch: %s" % destination, file=sys.stderr)
        return None
    return destination


def main():
    source, dest_dir = resolve_paths()
    if not source.is_file():
        print("missing source: %s" % source, file=sys.stderr)
        return 1
    if not os.environ.get("MAKEFUN_OUTPUT_DIR"):
        dest_dir.mkdir(parents=True, exist_ok=True)
    destination = copy_verified(source, dest_dir)
    if destination is None:
        return 1
    print("entry.png written to %s (%d bytes)"
          % (destination, destination.stat().st_size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
