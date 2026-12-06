#!/usr/bin/env python3
"""What You'd Do With Your Last $100.

Entry for make.fun competition
"What You'd Do With Your Last $100"
(u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574).

The program writes one line of at most 280 characters saying
exactly what the entrant would spend their last $100 on and why,
to /output/entry.txt and prints it to stdout.

Deterministic: no randomness, no wall-clock, no network.
Standard library only.
"""

import os

# The line: 207 characters. Concrete amounts and buys ($60 groceries,
# $30 phone credit, $10 lottery ticket), a plain reason for each, and
# an honest turn at the end — hope is the cheapest thing left to buy.
LINE = (
    "I'd spend $60 feeding my family for a week, $30 keeping my "
    "phone on so I can earn the next hundred, and $10 on a lottery "
    "ticket \u2014 because the groceries are certain and hope is the "
    "cheapest thing left to buy."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate refuses anything outside 1-280 characters, so enforce
    # it here too: if the line ever grows past the gate, fail loudly
    # instead of submitting an invalid entry. It must also stay one
    # line: a stray newline would break the judge's single-line read.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    # The grading sandbox reads /output/entry.txt; fall back to a
    # local output directory if /output is not writable here.
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = OUTPUT_PATH
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = "output/entry.txt"
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
    print(LINE)
    print(f"(wrote {len(LINE)} chars to {out_path})")


if __name__ == "__main__":
    main()
