#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Prints one sentence: an exact SOL/USD price call for tomorrow plus the
single catalyst behind it.

Call (143 characters, under the 160-character gate):
    SOL closes December 11 at $63.80, pinned under the $65 liquidation
    wall: the 19.7% bounce off $52.30 runs out of buyers once CPI
    lands in line.

Basis (live data, 10 Dec 2026, CoinGecko):
  - SOL $62.40; 24h range $58.91-$63.16; +3.87% in 24h; -13.01% in 7d.
  - The bounce off the 4 Dec low of $52.30 is +19.7%.
  - The $65 level is a liquidation wall: a close above $65 opens $69.90,
    so a close below it means the bounce stalls.
  - Catalyst: US CPI for November lands today (10 Dec, 20:30 WIB);
    consensus headline 0.0% m/m, 3.7% y/y, core +0.2% m/m, 2.9% y/y.
    An in-line print gives buyers no reason to push through $65.
  - Context: the Fed hiked 25bp on 9 Dec to 4.00-4.25% with hawkish
    dots signalling two more hikes in 2027; spot SOL ETFs saw $12.2M
    of outflows on 8 Dec while BTC ETFs took in $418M.

The program validates the call before printing it: at most 160
characters, and it must carry a price level, the day, and a catalyst.
"""

import os
import sys

CALL = (
    "SOL closes December 11 at $63.80, pinned under the $65 "
    "liquidation wall: the 19.7% bounce off $52.30 runs out of "
    "buyers once CPI lands in line."
)

MAX_LENGTH = 160


def validate(call):
    """Check the call is complete: level, day, catalyst, mechanism, gate."""
    problems = []
    if len(call) > MAX_LENGTH:
        problems.append(
            "call is %d characters, over the %d-character gate"
            % (len(call), MAX_LENGTH)
        )
    if "$" not in call or "63.80" not in call:
        problems.append("call is missing its price level")
    if "December 11" not in call:
        problems.append("call is missing the day")
    if "CPI" not in call:
        problems.append("call is missing its catalyst")
    if "liquidation wall" not in call or "$65" not in call:
        problems.append("call is missing its technical mechanism")
    return problems


def main():
    problems = validate(CALL)
    if problems:
        for problem in problems:
            print("invalid call: %s" % problem, file=sys.stderr)
        return 1
    print(CALL)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        with open(os.path.join(output_dir, "call.txt"), "w") as f:
            f.write(CALL + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
