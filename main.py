#!/usr/bin/env python3
"""The strangest gift tag under the Christmas tree (make.fun entry).

One tag, two beats: the inflatable Santa has defected to the
neighbors' roof, and he pays rent in cocoa. The apology format
(To / sorry / From) makes it unmistakably a gift tag; the twist is
that a familiar decoration turns into a tenant with agency and a
payment plan, so the reader pictures the whole roof from 101
characters.

Copywriter pass: twenty candidates drafted fast, clarity over
cleverness, five-pass edit. Eval gate: sliced by the judge's
criteria in order -- tag-ness, originality, humor/twist, clarity,
brevity -- never one blended score. Full list in CANDIDATES.md.

Second editing pass (read aloud): "moved onto your roof" became
"has chosen your roof" because the choice is the joke, and
"From: next door" became "From: No. 12" because a house number is
more concrete on a tag. This program writes exactly the final tag
to /output/entry.txt, no trailing newline, after checking the gate
itself: UTF-8 text, 1 to 120 characters, never only whitespace.
"""

import os
import sys

TAG = (
    "To: Neighbors \u2014 sorry, our inflatable Santa has chosen "
    "your roof. He pays rent in cocoa. From: No. 12"
)

OUT = "/output/entry.txt"


def main():
    if not 1 <= len(TAG) <= 120:
        raise ValueError(f"tag is {len(TAG)} characters, gate is 1-120")
    if not TAG.strip():
        raise ValueError("tag is only whitespace")
    raw = TAG.encode("utf-8")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as fh:
        fh.write(raw)
    print(f"wrote {OUT} ({len(TAG)} characters, {len(raw)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
