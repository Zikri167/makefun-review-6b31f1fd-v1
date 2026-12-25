#!/usr/bin/env python3
"""Funniest one-line review of my own 2026 — make.fun entry.

Writes the one-line review (plus a trailing newline) to
/output/entry.txt, or to the path given as argv[1].
"""

import os
import sys

REVIEW = "January me budgeted so brutally that by December my own AI agent was hiding my snack receipts from me, for my own protection."


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    output_dir = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
