"""Notebooks 15 and 16. Seating drills for one player or a reader and a friend."""
import argparse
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


def ask(words, *senses):
    phrase = " ".join(words[key] for key in ("question.polar", *senses))
    return phrase.capitalize() + "?"


def rounds():
    """Yield starting chairs, spoken question, reply and ending chairs, speaker first."""
    words = vocabulary()
    yes = words["answer.yes"].capitalize() + "."
    no = words["answer.no"].capitalize() + "."
    me, you = "person.speaker", "person.listener"
    swap = ask(words, "exchange.seats", "person.inclusive", "seating.place")
    # A stays the reference point for a request to sit. The spare chair is B or C.
    for relation, empty, occupied in (("position.beside", "B", "C"),
                                      ("position.opposite", "C", "B")):
        for mover, anchor, start, end in ((me, you, occupied + "A", empty + "A"),
                                         (you, me, "A" + occupied, "A" + empty)):
            question = ask(words, "posture.sit", mover, relation, anchor)
            yield start, question, yes, end
            yield start, question, no, start
            yield start, swap, yes, start[::-1]
            yield start, swap, no, start


def basket_rounds():
    """Answer as host. A guest stands by one of two places and asks about either."""
    words = vocabulary()
    for a, b in (("open", "saved"), ("saved", "occupied"), ("occupied", "open")):
        for guest, other in (("A", "B"), ("B", "A")):
            scene = f"A {a}, B {b}. Guest by {guest}."
            for location, target in (("position.here", guest), ("position.there", other)):
                state = a if target == "A" else b
                # The host in this drill offers any open seat and keeps a saved one.
                for subject, yes in (("person.indefinite", state == "occupied"),
                                     ("person.speaker", state == "open")):
                    question = ask(words, "posture.sit", subject, location)
                    reply = words["answer.yes" if yes else "answer.no"].capitalize() + "."
                    yield scene, question, target, reply


def play_basket():
    print("You host. For mena answer whether anyone is sitting. For mi offer open seats only.")
    print("Enter the place and your reply, e.g. B Ia or A Ke.")
    turns = list(basket_rounds())
    shuffle(turns)
    score = 0
    for scene, question, target, reply in turns:
        guess = input(f"{scene}  {question}  ").strip().lower().removesuffix(".").split()
        if guess == [target.lower(), reply[:-1].lower()]:
            score += 1
            print("Right!")
        else:
            print(f"Place {target}. {reply}")
    print(f"{score} of {len(turns)} correct.")


def play_chairs():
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


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--basket", action="store_true", help="host the saved-seat drill")
    if parser.parse_args().basket:
        play_basket()
    else:
        play_chairs()
