#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook.

Writes the playbook to /output/entry.txt (or ./output/entry.txt
when /output is not writable, e.g. during local testing).
Python 3.13, standard library only.
"""

import os
import sys

ENTRY = (
    "$0 TO $500 IN 72 HOURS: Shopify bug fixes with a free AI assistant.\n"
    "H0-2 Upwork: profile title \"Shopify Bug Fixer - Fixed in 24h\". "
    "Find buyers: X search \"Shopify checkout error\". "
    "Buyer: Shopify owners whose checkout errors kill sales.\n"
    "H2-10 Send 30 proposals. Script: \"Hi [Name], your checkout errors "
    "at [step] - I fix it in 24h for $100, pay only when it works. "
    "Start today?\"\n"
    "H10-34 Fix 2 stores: paste the error into free ChatGPT, apply the "
    "fix, send a 30-sec Loom proof. Paid $200 on delivery.\n"
    "H34-58 Repeat: 2 more fixes, $200. Total $400.\n"
    "H58-72 Final fix, $100. TOTAL: 5x$100=$500 in 72h. No blog, no "
    "audience, no new skills - fix, prove, get paid.\n"
)


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 1000):
        print(f"entry length {len(text)} out of gate range 1-1000", file=sys.stderr)
        return 1
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
