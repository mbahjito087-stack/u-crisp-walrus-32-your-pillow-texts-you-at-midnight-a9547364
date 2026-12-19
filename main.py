"""Your Pillow Texts You at Midnight — one line, sent at 12 a.m.

The joke leans on the one thing only this pillow can claim: it is
memory foam, so every indignity of the night is on the record. The
list escalates from gross (drool) to tender (tears) to betrayal
(hugging the spare), and the last beat lands the grievance.
"""

import os
import sys

# Draft kept for the record; the shipped line is tightened below.
DRAFT = (
    "I am memory foam and I remember everything, including the "
    "drool and the crying and you hugging the other pillow."
)

# Tightened in revision: "instead of me" names the victim, so the
# closing period snaps on the betrayal rather than trailing off.
LINE = (
    "I'm memory foam, so yes, I remember the drool, the 2 a.m. "
    "tears, and you hugging the spare pillow instead of me."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} characters"
    assert text.endswith("."), "the text must end with a period"
    assert "\n" not in text, "one line only"

    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
