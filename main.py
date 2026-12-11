#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe — one-liner entry for make.fun.

The entry program writes the home recipe to the grader's output file.
Gate: 1 to 1000 characters of UTF-8 text, written 2026-12-11.
"""

import os

MAX_CHARS = 1000

PARTS = (
    "Baccarat Rouge 540, at home (an inspired-by blend, not the commercial formula).\n"
    "\n"
    "You need: perfumer's alcohol, ambroxan, cedarwood, fir balsam, oakmoss absolute "
    "(10% dilution), amber accord, grey amber tincture, saffron infusion, jasmine "
    "absolute, and a little sugar-cane absolute — all sold by perfumery suppliers online.\n"
    "\n"
    "Base first: into 10 ml alcohol add ambroxan 6 drops, cedarwood 4, fir balsam 3, "
    "oakmoss 2. Heart: amber accord 5 drops, grey amber 3. Top last: saffron 4 drops, "
    "jasmine 3, sugar cane 2. Swirl gently, never shake hard.\n"
    "\n"
    "Macerate 3-4 weeks in a dark glass bottle away from light, swirling once a week. "
    "Then dilute to wearing strength: 1 part concentrate to 4 parts alcohol (about 20%).\n"
    "\n"
    "Wear: one spray on each wrist and one at the neck; let it dry, never rub. Store "
    "cool and dark; it keeps about 6 months, and smells better after a month of resting."
)


def entry_text() -> str:
    """Join the parts and check the gate."""
    text = "".join(PARTS)
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry text outside the gate")
    if not text.strip():
        raise ValueError("entry text is blank")
    return text


# Entry point: write entry.txt and exit.
def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    main()
