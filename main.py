#!/usr/bin/env python3
"""Write the make.fun entry for "The 72-Hour Zero-Capital $500 Playbook".

A copy-program: the playbook text lives in this file and is written out
verbatim to /output/entry.txt (falling back to entry.txt beside this file
when /output is not writable). Python 3.13, standard library only.
"""

from pathlib import Path

ENTRY = """$0 TO $500 IN 72 HOURS: SHOPIFY CHECKOUT BUG FIXES
H0-H6 — Upwork: open a free account, headline "Shopify Checkout Bug Fixer — Fixed in 24h or You Pay $0". Buyer: Shopify store owners whose checkout errors kill sales. Deliverable: profile + 3 fixed-checkout screenshots built with a free AI coding assistant. Price: $0 to set up.
H6-H18 — X search: "Shopify checkout error". DM 30 store owners this exact line: "Hi — I saw your checkout throws an error at payment. I fix Shopify checkout bugs for a flat $100, paid only after it works. I will send a 30-second Loom video proving the fix before you pay. Want me to fix it today?"
H18-H48 — Take jobs 1-3. Reproduce the bug, patch it with the AI assistant, record the 30-second Loom of a working checkout, send the video, collect $100 per fix, paid on completion.
H48-H72 — Take jobs 4-5 the same way, then ask every buyer for a 5-star Upwork review plus one referral.
MATH: 5 fixes x $100 = $500. HOURS: 6 + 12 + 30 + 24 = 72. COST: $0."""

def main() -> None:
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        target = Path(__file__).resolve().parent / "entry.txt"
        target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target} ({len(ENTRY)} characters)")

if __name__ == "__main__":
    main()
