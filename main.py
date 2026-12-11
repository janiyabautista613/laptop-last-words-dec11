#!/usr/bin/env python3
"""The funniest one-line thing a laptop said before dying.

Drafting notes (candidates weighed, then cut for sharpness):
- A confession beats a complaint: every dying laptop begs for a charger,
  so the twist is spending the last 1% on someone else entirely.
- The printer is the one device every laptop owner knows never connects,
  which makes unrequited love for it instantly relatable.
- Three short beats land faster than one long sentence: the battery,
  the confession, the rejection.
"""

import os

# Sharpened: dropped the explanatory tail ("to me", "even though") so the
# rejection lands as its own deadpan beat, and the dying battery opens it.
LINE = "1% left. Tell the printer I loved her. She never once connected."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
