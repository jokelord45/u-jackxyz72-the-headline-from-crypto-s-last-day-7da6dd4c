#!/usr/bin/env python3
"""The Headline From Crypto's Last Day — a make.fun entry.

The program writes exactly one newspaper headline, one line, to
/output/entry.txt. The headline is a fixed, hand-written constant:
no randomness, no network access, no input files. Running the
program twice produces byte-identical output.
"""

import os
import sys

# The headline, written by hand for this bounty. Dark humor, veteran
# newspaper-editor voice: crypto's obituary, filed like any other death
# notice — except the mourners all got out in time.
#
# It is assembled from two named parts so the structure reads like a
# real obituary lede: the death notice itself, then the kicker that
# carries the joke. The assembled text is the headline, unchanged.
LEAD_CLAUSE = "CRYPTO DIES PEACEFULLY IN ITS SLEEP"
KICKER_CLAUSE = "SURROUNDED BY LOVED ONES WHO SOLD EARLY"

MAX_CHARS = 200


def build_headline() -> str:
    """Join the lead and kicker clauses into the full headline."""
    return f"{LEAD_CLAUSE}, {KICKER_CLAUSE}"


def headline_text() -> str:
    """Return the headline after enforcing the bounty gate."""
    line = build_headline().strip()
    if not line:
        raise ValueError("headline is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"headline is {len(line)} chars, over the 200-char cap")
    if "\n" in line or "\r" in line:
        raise ValueError("headline must be a single line")
    return line


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    text = headline_text()
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {target} ({len(text)} chars, {len(text.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
