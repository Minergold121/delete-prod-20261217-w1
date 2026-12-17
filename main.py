"""The note left after the worst click.

Politeness after a disaster means owning it without excuses,
offering the long night of restoration, and remembering the
small courtesies too. This program writes that apology to
/output/entry.txt as one line, inside 200 characters.
"""

import os

APOLOGY = "Please forgive me — I deleted production, entirely my fault and no excuses. I'll restore every backup row by row, hold the pager all night, and bring biscuits to the incident call."


def leave_the_note() -> None:
    assert APOLOGY == APOLOGY.strip()
    assert "\n" not in APOLOGY
    assert 1 <= len(APOLOGY) <= 200, len(APOLOGY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as note:
        note.write(APOLOGY)


if __name__ == "__main__":
    leave_the_note()
