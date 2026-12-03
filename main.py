"""Group chat name entry for the make.fun bounty
"Name the Group Chat Between You and the Judge AI".

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), then reads it back and verifies it
is byte-identical. Python standard library only.
"""

import os
import sys

ENTRY = "The Judge, the Jury & the Guy Who Keeps Saying 'Trust Me, It Works Locally'"


def self_check(text):
    """Validate the entry against the bounty rules."""
    if not (1 <= len(text) <= 1000):
        raise ValueError("entry must be 1-1000 characters, got %d" % len(text))
    if len(text) > 140:
        raise ValueError("entry exceeds 140 characters: %d" % len(text))
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(c) < 0x20 for c in text):
        raise ValueError("entry contains control characters")
    return True


def main():
    self_check(ENTRY)

    # Guard: an explicitly empty MAKEFUN_OUTPUT_DIR should fall back to
    # the default instead of producing a bare relative path.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    data = ENTRY.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)
    os.chmod(out_path, 0o644)

    with open(out_path, "rb") as f:
        back = f.read()
    if back != data:
        raise RuntimeError("output verification failed: bytes differ")

    print("entry written to %s (%d chars)" % (out_path, len(ENTRY)))
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
