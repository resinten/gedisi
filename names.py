"""Notebook 33. A spoken name can bring several people to one parcel."""
from dataclasses import dataclass
from random import choice, sample

from gate import spoken
from gedisi import full_question
from vocabulary import vocabulary


@dataclass(frozen=True)
class Visitor:
    name: str
    call: str
    cloth: str


def practice(name, visitors, parcel):
    """Play the baker. Only matching cloth identifies the prepaid order."""
    words = vocabulary()
    mi, ti = words["person.speaker"], words["person.listener"]
    intro = words["identity.introduce"].capitalize()
    mun = words["person.name"]
    ask = f"{mun.capitalize()} {ti}?"
    call = full_question(words, words["speech.call_name"], mi, words["question.which"], mun)

    def prompt(hint, line):
        while True:
            reply = spoken(input(hint + " > "))
            if reply == ["quit"]:
                return False
            if reply == spoken(line):
                return True
            print(f"Try {line}")

    print("You open the stall. Say the lines aloud. Type quit to stop.")
    print(f"Your introduction • {intro} {mi} {name}.")
    print("Two visitors answer the same call. One bundle is paid for.")
    places = ("left", "right")
    for side, visitor in zip(places, visitors):
        if not prompt(f"Ask the visitor on the {side} for their name", ask):
            return
        print(f"{intro} {mi} {visitor.name}.")
        if not prompt("Ask which name to call", call):
            return
        print(f"{visitor.call}!")
    print(f"The parcel has a {parcel} stripe.")
    for side, visitor in zip(places, visitors):
        print(f"{side.capitalize()} • {visitor.cloth} stripe")
    while True:
        side = input("Which half fits? left / right / quit > ").strip().lower()
        if side == "quit":
            return
        if side in places and visitors[places.index(side)].cloth == parcel:
            break
        print("Keep the bread. Match the stripe.")
    buyer = visitors[places.index(side)]
    if prompt("Call the name that visitor requested", buyer.call):
        print(f"{buyer.name} takes the bread. Tapa!")


if __name__ == "__main__":
    first, second = sample(("red", "blue"), 2)
    pair = (Visitor("Aelir", "Aelir", first), Visitor("Oelir", "Vela", second))
    practice(input("Your name > ").strip() or "Brian", sample(pair, 2), choice(pair).cloth)
