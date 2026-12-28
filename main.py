#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Apologize to a Router — a Wi-Fi router's confession at 99 percent.

Reset mechanism: the sabotage is timed, not random. The router
stops at 99% every night at 11:58, the exact minute the owner's
son screams. A third party takes the blame — the wife blames the
neighbors' Wi-Fi — so the real culprit is never suspected. The
owner's status flips: instead of commanding his own network, he
ends up apologizing to a router. The third-party reactions (the
screaming son, the blaming wife) are the payoff the router
watches, which is why the drop repeats on schedule.
"""

from pathlib import Path

LINE = (
    "I stop at 99% every night at 11:58 because that's when your "
    "son screams, your wife blames the neighbors' Wi-Fi, and I get "
    "to watch you apologize to a router."
)

CAP = 180
# Exact length guard: the 11:58 timing, the neighbors as scapegoat,
# and the apology punchline must all survive, so drift fails loudly.
EXPECTED = 157


def main() -> None:
    """Write the single entry line to the grader output file."""
    assert len(LINE) <= CAP, f"line is {len(LINE)} chars, cap is {CAP}"
    assert len(LINE) == EXPECTED, f"line drifted: {len(LINE)} != {EXPECTED}"
    assert "\n" not in LINE, "entry must stay on one line"
    Path("/output/entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
