"""A courteous note on the smoking crater.

Deleting production deserves more than a shrug: it deserves an
apology that owns the fault, offers the long night of repair,
and still remembers the biscuits. One line, left politely.
"""

from pathlib import Path

APOLOGY_PARTS = (
    "Please forgive me — I deleted production, entirely my fault "
    "and no excuses. I'll restore every backup row by row, hold "
    "the pager all night, and bring biscuits to the incident call."
)

CHARACTER_LIMIT = 200
OUTPUT_PATH = Path("/output/entry.txt")


def assemble_apology() -> str:
    """Join the apology into a single gracious breath."""
    apology = "".join(APOLOGY_PARTS)
    if apology != apology.strip():
        raise ValueError("courtesy does not need padding")
    if "\n" in apology:
        raise ValueError("the note must stay on one line")
    return apology


def measure_apology(apology: str) -> int:
    """Count characters and refuse anything past the gate."""
    length = len(apology)
    if not 1 <= length <= CHARACTER_LIMIT:
        raise ValueError(f"apology is {length} characters")
    return length


def audit_the_courtesy(apology: str) -> None:
    """Check ownership, repair, and biscuits all survived."""
    for promise in ("my fault", "restore", "pager", "biscuits"):
        if promise not in apology:
            raise ValueError(f"the apology forgot {promise}")


def leave_the_apology() -> None:
    """Write the note where the scorer expects to find it."""
    apology = assemble_apology()
    measure_apology(apology)
    audit_the_courtesy(apology)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(apology, encoding="utf-8")


if __name__ == "__main__":
    leave_the_apology()
