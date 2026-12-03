"""The One-Line Laugh-Off entry publisher.

Writes a single funny line to MAKEFUN_OUTPUT_DIR/entry.txt and
verifies it back against the kit gate: UTF-8 text of 1 to 200
characters, not only white space. Standard library only.
"""

import os

ENTRY = (
    "My smart fridge emailed my landlord that I was out of milk, "
    "cc'd my mum, and now three grown adults are negotiating my "
    "breakfast like a hostage situation."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    if text != ENTRY:
        raise SystemExit("read-back mismatch: entry.txt differs from ENTRY")
    if not (1 <= len(text) <= 200):
        raise SystemExit(
            "gate failed: entry is %d characters, must be 1-200" % len(text)
        )
    if not text.strip():
        raise SystemExit("gate failed: entry is only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate failed: entry must be a single line")
    print("entry written: %d characters" % len(text))
    print(text)


if __name__ == "__main__":
    main()
