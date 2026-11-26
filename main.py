"""Write the comment-above-the-code entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry is a fixed string: the funniest, painfully honest one-line comment
a developer left above fragile production code -- a load-bearing sleep(1000)
that nobody dares remove. No network, no file reads, no secrets -- the
program's only job is to deliver the entry byte-identically, after
validating that the string it ships is exactly the entry it means to ship.
"""

import os
import sys

ENTRY = "// Yes, the sleep(1000) is load-bearing. Remove it and checkout dies. I measured twice."

# The competition wants one comment line; anything longer stops being a
# comment and starts being a confession. 140 leaves headroom over the 87
# characters the entry actually uses without letting a stray paragraph in.
MAX_ENTRY_CHARS = 140


def validate_entry(text: str) -> str:
    """Check the entry is a single-line // comment, and return it unchanged.

    A comment that is not one line, does not start with ``//``, or carries
    a trailing newline would not be the entry we submitted, so refuse
    loudly instead of shipping something subtly different.
    """
    if not text.strip():
        raise ValueError("entry must not be empty")
    if not text.startswith("//"):
        raise ValueError("entry must start with '//' (it must read as a code comment)")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_ENTRY_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_ENTRY_CHARS} cap")
    return text


def write_entry(text: str, out_dir: str) -> str:
    """Write the validated entry to <out_dir>/entry.txt, byte-identically."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return path


def main() -> int:
    entry = validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(entry, out_dir)
    print(f"wrote {len(entry)} chars to {path}")
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
