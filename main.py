#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Prints the one-line cat hotel review and writes it (no trailing newline)
to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

REVIEW = "Two stars: the bed is divine, the buffet is one flavour, and the staff keeps climbing in for cuddles and calling it turndown service."

# The competition gate: entry.txt must be UTF-8 text of 1 to 159 characters,
# a single line, not only white space. Fail loudly instead of entering
# an invalid line.
if not 1 <= len(REVIEW) <= 159 or REVIEW.strip() == "" or "\n" in REVIEW:
    raise SystemExit(f"invalid review: {len(REVIEW)} chars")

def main():
    print(REVIEW)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)

if __name__ == "__main__":
    main()
