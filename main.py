#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one recipe line (at most 160 characters) to /output/entry.txt:
three cheap ingredients, one small trick, a result that tastes like
fine dining. Pure stdlib, deterministic, no network.
"""

import os
import sys

ENTRY = (
    "Stale bread, eggs, and butter \u2014 brown the butter till nutty, "
    "crisp the torn bread in it, fold in beaten eggs, shower with "
    "flaky salt: a $28 bistro brunch."
)


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 160):
        print(f"entry is {len(text)} chars, must be 1-160", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out_dir}/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
