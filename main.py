#!/usr/bin/env python3
"""Fortune in One Breath -- make.fun entry.

Writes one line of fortune-cookie wisdom for a human living in 2026 to
``entry.txt`` under ``MAKEFUN_OUTPUT_DIR``. The line is a single sentence
of 70 characters, inside the sealed gate's 1-80 character window, and it
speaks to a life of screens, speed and uncertainty with generous counsel:
close the feed, open the window -- the world is still out there waiting.

Stdlib only. The output file is written directly with open("wb") and
chmod 0644, so the grader's collector (running as another user) can read it.
"""

import os
import sys

FORTUNE = "Close the feed, open the window: the world is still out there waiting."

# Sealed gate from the kit's RULES.txt: entry.txt must be UTF-8 text of
# 1 to 80 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 80


def validate(text):
    """Check the line against the gate before writing it out."""
    if not isinstance(text, str):
        raise ValueError("fortune must be a string")
    if text != text.strip():
        raise ValueError("fortune must not start or end with white space")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "fortune is %d characters, gate needs %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if text.count("\n") or text.count("\r"):
        raise ValueError("fortune must be a single line")
    if not text.endswith("."):
        raise ValueError("fortune must be a single complete sentence")
    # One sentence means one sentence: no other sentence-ender may appear
    # anywhere before the final full stop, and no second full stop may
    # hide inside an abbreviation or a decimal.
    body = text[:-1]
    for mark in (".", "!", "?"):
        if mark in body:
            raise ValueError("fortune must be exactly one sentence")
    return text


def main():
    line = validate(FORTUNE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(line.encode("utf-8"))
    os.chmod(path, 0o644)
    # Read the bytes back and re-check them: the gate reads the file, not
    # our variable, so the file itself must satisfy the gate.
    with open(path, "rb") as handle:
        written = handle.read().decode("utf-8")
    if validate(written) != line:
        raise ValueError("entry.txt does not match the validated fortune")
    print("wrote %s (%d characters)" % (path, len(line)))
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
