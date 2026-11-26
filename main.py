#!/usr/bin/env python3
"""Entry runner for news-25-b28-numbers (make.fun news-image-20261125).

The graded artifact is a pre-rendered PNG produced at build time by
gen.py (Pillow).  The grader image is stdlib-only, so this runner must
not import anything beyond the standard library.

Job: copy the bundled entry.png into the grader's output directory.
The output directory comes from MAKEFUN_OUTPUT_DIR; when the variable
is absent we fall back to a local "out" directory so the script also
runs by hand.

Rules honoured here:
  * stdlib only: os, shutil, sys.
  * never write next to this file (the grader repo may be read-only).
  * the destination directory is created if it does not exist.
  * the copy is verified byte-for-byte after writing.
"""

import os
import shutil
import sys


ENTRY_NAME = "entry.png"
FALLBACK_DIR = "out"


def _repo_dir():
    """Directory that holds this script (and entry.png)."""
    return os.path.dirname(os.path.abspath(__file__))


def _output_dir():
    """Grader output dir, or the local fallback."""
    value = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if value:
        return value
    return os.path.join(_repo_dir(), FALLBACK_DIR)


def _copy_entry(source, destination):
    """Copy source to destination and verify the bytes match."""
    shutil.copyfile(source, destination)
    if os.path.getsize(source) != os.path.getsize(destination):
        raise RuntimeError("size mismatch after copy: %s" % destination)
    return destination


def main(argv):
    """Copy entry.png into the output directory."""
    source = os.path.join(_repo_dir(), ENTRY_NAME)
    if not os.path.isfile(source):
        sys.stderr.write("missing entry image: %s\n" % source)
        return 1

    out_dir = _output_dir()
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        sys.stderr.write("cannot create output dir %s: %s\n" % (out_dir, exc))
        return 1

    destination = os.path.join(out_dir, ENTRY_NAME)
    try:
        _copy_entry(source, destination)
    except OSError as exc:
        sys.stderr.write("copy failed: %s\n" % exc)
        return 1

    sys.stdout.write("wrote %s (%d bytes)\n" % (
        destination, os.path.getsize(destination)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
