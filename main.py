#!/usr/bin/env python3
"""Entry for "Your Session Has Expired: The One-Line Version That Hurts".

Writes the one-line entry (183 characters, verified by measurement) to
entry.txt in the output directory named by MAKEFUN_OUTPUT_DIR, falling
back to /output. Push replacement selected 2026-12-12: this text beat
the previous entry head-to-head in the fallback panel (see bracket log).
"""

import os
import stat

ENTRY = (
    "We timed you out while you were reading our own 9-page terms, "
    "binned your filled-in tax return, changed your password's rules, "
    "and sent the login code to an email you deleted in 2019."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
