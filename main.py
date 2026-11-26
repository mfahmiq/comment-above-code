"""Write the comment-above-the-code entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry is a fixed string: the funniest, painfully honest one-line comment
a developer left above fragile production code -- a load-bearing sleep(1000)
that nobody dares remove. No network, no file reads, no secrets -- the
program's only job is to deliver the entry byte-identically.
"""

import os

ENTRY = "// Yes, the sleep(1000) is load-bearing. Remove it and checkout dies. I measured twice."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
