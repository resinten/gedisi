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
