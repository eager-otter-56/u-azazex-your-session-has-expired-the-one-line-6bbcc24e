#!/usr/bin/env python3
"""Entry for 'Your Session Has Expired: The One-Line Version That Hurts'.

Writes exactly one line (1-199 characters) to MAKEFUN_OUTPUT_DIR/entry.txt:
the expired-session notice rewritten to sting — the site kept your click,
deleted your cover letter, forgot your password, and now wants proof that
you are not a robot.
"""
import os

ENTRY = (
    "You spent 47 minutes perfecting that cover letter, clicked Submit, "
    "and I kept the click, deleted the letter, forgot your password, "
    "and now I'd like you to prove you're not a robot."
)


def main() -> None:
    # Gate check: UTF-8 text, 1-199 characters, exactly one line.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be blank"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)

    # Re-read what was written and verify it against the gate before exiting.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "written entry differs from the intended line"
    assert 1 <= len(written) <= 199 and "\n" not in written


if __name__ == "__main__":
    main()
