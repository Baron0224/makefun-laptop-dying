"""A last-will joke told by a machine that is about to go dark.

The humour comes from treating a nearly empty battery as if it were
an estate being settled in a solicitor's office. Instead of begging
for power, the laptop calmly names a beneficiary: anyone willing to
arrive with a charger. What they receive is not wealth but the two
least enviable things left in the room, a fan that will not quieten
down and a final sliver of charge that is already slipping away.

Keeping the voice flat and formal matters. A panicky plea would make
the rescue feel urgent, whereas a composed bequest makes the absurd
generosity land harder. The reward is saved for the end of the
sentence so the reader meets the condition first and only then
discovers how worthless the prize actually is.

That structure also steers clear of the more obvious angles for
this prompt, such as romancing the charger or mourning a forest of
open browser tabs. A will is a familiar ritual, so a single line can
borrow its gravity without needing any setup.
"""

import os

LINE = "Whoever brings a charger inherits my screaming fan and final 1%."

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"
MIN_LINE_LENGTH = 1
MAX_LINE_LENGTH = 120


def check_line(line):
    """Refuse to write anything that breaks the one-line format."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must stay on a single line")
    if not MIN_LINE_LENGTH <= len(line) <= MAX_LINE_LENGTH:
        raise ValueError(
            "entry length %d is outside the allowed %d-%d characters"
            % (len(line), MIN_LINE_LENGTH, MAX_LINE_LENGTH)
        )
    return line


def main():
    line = check_line(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    os.chmod(OUTPUT_DIR, 0o755)


if __name__ == "__main__":
    main()
