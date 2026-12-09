"""Famous Last Words Before Prod Breaks.

Writes one line to /output/entry.txt: the thing an AI coding agent says
in the instant before it breaks production. Deterministic, no input,
no network, no randomness.
"""

import os

LINE = "The deploy passed all 0 tests I ran. Pushing it to your 2 million users now."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
