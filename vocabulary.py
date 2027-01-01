"""Load Gedisi forms by meaning ID for the practice exercises."""
import csv
from pathlib import Path


def vocabulary():
    path = Path(__file__).parent / "lexicon" / "entries.csv"
    forms = {}
    with path.open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source):
            key = row["sense_id"]
            if key in forms:
                raise ValueError(f"Duplicate sense ID: {key}")
            forms[key] = row["form"]
    return forms


# Only listed bare nouns qualify. Accepting a sense ID keeps derived words
# and proper names out of the prefix slot.
_GENDER_BASES = {"person.general", "person.friend", "title.ruler", "animal.dog"}


def person_or_animal(sense_id: str, gender: str | None = None) -> str:
    """Return the neutral noun by default. Mark gender once if requested."""
    if sense_id not in _GENDER_BASES:
        raise ValueError("Choose an eligible bare noun from the starter dictionary.")
    base = vocabulary()[sense_id]
    if gender is None:
        return base
    if gender == "masculine":
        return "vir" + base.removeprefix("r")
    if gender == "feminine":
        return "vo" + base
    raise ValueError("Use masculine, feminine or None.")
