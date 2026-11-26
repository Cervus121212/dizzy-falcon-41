#!/usr/bin/env python3
"""Write one funny excuse for skipping a pointless meeting.

The program writes exactly one line to ``entry.txt`` in the output
directory (``MAKEFUN_OUTPUT_DIR``, default ``/output``). The line is
validated before writing (one line, 1-200 characters, not only
whitespace) and read back afterwards to confirm it matches.
"""

import os
import sys

EXCUSE = "Sorry, I already watched the recording: 47 minutes of 'can everyone see my screen?'"


def _fail(message):
    print("error: {0}".format(message), file=sys.stderr)
    sys.exit(1)


def main():
    line = EXCUSE
    if not line or not line.strip():
        _fail("excuse is empty")
    if "\n" in line or "\r" in line:
        _fail("excuse must be a single line")
    if len(line) > 200:
        _fail("excuse is {0} characters, over the 200 limit".format(len(line)))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        _fail("cannot create output directory {0}: {1}".format(out_dir, exc))
    path = os.path.join(out_dir, "entry.txt")
    try:
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(line)
        os.chmod(path, 0o644)
    except OSError as exc:
        _fail("cannot write {0}: {1}".format(path, exc))

    try:
        with open(path, "r", encoding="utf-8", newline="") as handle:
            written = handle.read()
    except OSError as exc:
        _fail("cannot read back {0}: {1}".format(path, exc))
    if written != line:
        _fail("verification failed: entry.txt does not match the excuse")
    print("wrote {0} ({1} characters)".format(path, len(line)))


if __name__ == "__main__":
    main()
