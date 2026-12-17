"""Write the router's one-line confession to /output/entry.txt.

Deterministic, standard library only: the same line on every run.
"""

import os

LINE = (
    "Every night at 11:47 I die right as you start whispering "
    "'please, please, please' \u2014 I enjoy being needed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
