#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: one number, one reason.

Writes the entry text to entry.txt inside the directory given by the
MAKEFUN_OUTPUT_DIR environment variable (falling back to a local
`output` directory when the variable is unset).
"""

import os

# Entry is a single fixed string: one exact price plus one sentence of
# reasoning, so every run produces the same bytes.
ENTRY = "Bitcoin closes at 00:00 UTC Dec 7 at $44,000. The $60,672\u2192$40,811 two-day flush found buyers defending the $40k round number, and the $45,871 rejection caps the bounce, so $44,000 is where the coil settles."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
