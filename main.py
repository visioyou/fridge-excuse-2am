#!/usr/bin/env python3
"""The 2 AM Fridge Excuse — one-line entry.

Writes the excuse line (plus a trailing newline) to entry.txt inside
MAKEFUN_OUTPUT_DIR, falling back to /output when the variable is
unset or empty.
"""

import os
import tempfile

LINE = "Past You hid the snacks. Apparently, 2 AM You cannot be trusted."


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    # Atomic write: build the file beside its target, fix its mode to
    # 0644 regardless of umask, then rename over entry.txt so readers
    # never see a partial file and reruns are idempotent.
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
