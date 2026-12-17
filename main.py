"""Write the router's one-line confession to /output/entry.txt.

Deterministic, standard library only: the same line on every run.

Why this line (judged against the kit criteria, in order):
1. On-subject: it confesses *why* the router dies at the worst moment
   every night -- not a fault, a choice.
2. Specific grudge: the oddly precise 11:47 timing and the begging it
   provokes, delivered deadpan, imply a long history of movie nights.
3. Punchline: "I enjoy being needed" flips a complaint into a
   confession of sadistic pleasure -- the router likes the power.
4. Surprise: the motive is neither a stock grievance (unpaid worker,
   therapist, gossip) nor a threat; being begged is the reward itself.
5. Short: one breath, 105 characters, readable in two seconds, and
   small artifact bytes help the leaderboard tie-break.
"""

import os

# The single confession, split at a natural seam so the exact spacing
# and punctuation stay obvious when read back: the setup ends with the
# trailing space before the quoted begging, and the em dash carries
# spaces on both sides before the punchline.
SETUP = "Every night at 11:47 I die right as you start whispering "
PUNCHLINE = "'please, please, please' \u2014 I enjoy being needed."
LINE = SETUP + PUNCHLINE

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry(text: str) -> None:
    """Write *text* to the entry file exactly: UTF-8, no newline added."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> None:
    write_entry(LINE)


if __name__ == "__main__":
    main()
