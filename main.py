"""Standup Alibi Sprint entry.

Writes one line — the funniest excuse for missing the morning standup
that the authors could come up with — to /output/entry.txt, where the
make.fun harness reads it. The text is 109 characters, inside the
competition gate of 1-180 UTF-8 characters.
"""

import os

ENTRY = "Sorry I missed standup \u2014 mine happened horizontally, in bed, with my eyes closed, and it was very productive."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        out_dir = "/output"
    except OSError:
        # Fall back to a local output folder when /output is not writable
        # (e.g. a developer running the entry on their own machine).
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
