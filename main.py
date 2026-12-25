"""A critic's one-line review of the author's own 2026.

The year kept releasing promising trailers — a new year, a
fresh Monday, a payday — yet the actual finale never left
the drafts folder. It is filed there under one word.
"""

import os

# Spoken beats: the hype, the three false starts, the filing.
OPENING = "2026 had great trailers"
FALSE_STARTS = ("New Year", "Monday", "payday")
ENDING = 'but the finale is still sitting in my drafts, titled "almost."'

GATE_MAX = 200  # characters, from the bounty resolution


def review_line() -> str:
    trailers = ", ".join(FALSE_STARTS)
    line = f"{OPENING} — {trailers} — {ENDING}"
    if not 1 <= len(line) <= GATE_MAX:
        raise ValueError(f"line is {len(line)} chars, gate {GATE_MAX}")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(review_line())


if __name__ == "__main__":
    main()
