#!/usr/bin/env python3
"""Writes the funniest thing a phone would say to /output/entry.txt.

One line, 1-200 characters, UTF-8, no leading/trailing whitespace,
no trailing newline.
"""

import os

ENTRY = "You've opened me 143 times today to dodge one text. At this point I'm not your phone, I'm your alibi."

assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range"
assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
