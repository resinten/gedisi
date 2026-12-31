"""Notebook 15. A short seating drill for one player or a reader and a friend."""
import csv
from pathlib import Path
from random import shuffle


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


def rounds():
    """Yield starting chairs, spoken question, reply and ending chairs, speaker first."""
    words = vocabulary()

    def ask(*senses):
        phrase = " ".join(words[key] for key in ("question.polar", *senses))
        return phrase.capitalize() + "?"

    yes = words["answer.yes"].capitalize() + "."
    no = words["answer.no"].capitalize() + "."
    me, you = "person.speaker", "person.listener"
    swap = ask("exchange.seats", "person.inclusive", "seating.place")
    # A stays the reference point for a request to sit. The spare chair is B or C.
    for relation, empty, occupied in (("position.beside", "B", "C"),
                                      ("position.opposite", "C", "B")):
        for mover, anchor, start, end in ((me, you, occupied + "A", empty + "A"),
                                         (you, me, "A" + occupied, "A" + empty)):
            question = ask("posture.sit", mover, relation, anchor)
            yield start, question, yes, end
            yield start, question, no, start
            yield start, swap, yes, start[::-1]
            yield start, swap, no, start


if __name__ == "__main__":
    print("B is beside A. C faces A across the table. Reset before each turn.")
    print("Write the speaker's chair first, then the listener's. BA means speaker B, listener A.")
    turns = list(rounds())
    shuffle(turns)
    score = 0
    for start, question, reply, end in turns:
        guess = input(f"Start {start}   {question}   {reply}   End? ").strip().upper()
        if guess == end:
            print("Right!")
            score += 1
        else:
            print(f"Speaker {end[0]}, listener {end[1]}.")
    print(f"{score} of {len(turns)} correct.")
