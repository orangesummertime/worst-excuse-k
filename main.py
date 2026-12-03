#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Entry for make.fun bounty
u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707.
Writes one funny one-line excuse, up to 280 characters, to
/output/entry.txt (per the bounty gate).
"""

import os

LINE = (
    "I read all three paragraphs twice, drafted a heartfelt reply in my "
    "head, and then my thumb \u2014 a ruthless editor \u2014 cut 400 words "
    "down to the director's cut: k."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
