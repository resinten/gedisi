"""Practice sharing, counting and checking supplies at supper."""
from argparse import ArgumentParser
from dataclasses import dataclass
from itertools import groupby
from random import shuffle

from gate import spoken
from gedisi import LIMIT, full_question, spell
from vocabulary import vocabulary


@dataclass(frozen=True)
class Setting:
    """Place the same number at every seat or put one lot in the middle."""
    seats: int
    count: int
    basis: str

    def __post_init__(self):
        if self.basis not in ("each", "pool"):
            raise ValueError("Specify each or pool. A bare count leaves this open.")
        if type(self.seats) is not int or self.seats < 2:
            raise ValueError("Name at least two places.")
        if type(self.count) is not int or not 0 < self.total < LIMIT:
            raise ValueError("Use a positive total in the field numeral range.")

    @property
    def total(self):
        return self.count * self.seats if self.basis == "each" else self.count

    def request(self, item, *, question=False):
        if item not in ("table.spoon", "table.bowl", "food.bread", "gear.peg"):
            raise ValueError("Choose spoons, bowls, loaves or pegs.")
        w = vocabulary()
        verb = w["desire.want"]
        parts = (w["person.inclusive"], spell(self.count), w[item], w["distribution." + self.basis])
        if question:
            return full_question(w, verb, *parts)
        return " ".join((verb.capitalize(), *parts)) + "."


def rounds():
    """Keep the object fixed. Vary the count and its distribution independently."""
    w = vocabulary()
    for item, label, seats, number in (
        ("table.spoon", "spoons", 2, 1),
        ("table.bowl", "bowls", 3, 1),
        ("food.bread", "loaves", 6, 2),
    ):
        each = Setting(seats, number, "each")
        shared = Setting(seats, number, "pool")
        same_total = Setting(seats, each.total, "pool")
        for goal, other in ((each, same_total), (shared, each), (same_total, shared)):
            where = "at each seat" if goal.basis == "each" else "in the middle"
            scene = f"{seats} diners. Set out {label}. Put {goal.count} {where}."
            for guess in (goal, other):
                answer = (w["answer.yes"].capitalize() + "." if guess == goal else
                          w["answer.no"].capitalize() + ". " + goal.request(item))
                yield scene, guess.request(item, question=True), answer


def _reply(w, yes, *words):
    parts = words if yes else (w["clause.negate"], *words)
    return " ".join(parts).capitalize() + "."


def enough_rounds():
    """Ask about the available supply, one tool or one diner."""
    w = vocabulary()

    enough, works = w["supply.enough"], w["ability.tool"]
    for shorts, ladles in ((2, 1), (3, 1), (3, 0)):
        tools = {"table.spoon": shorts, "table.ladle": ladles}
        for job, needed, basis in (("Serve", "table.ladle", "pool"),
                                   ("Eat", "table.spoon", "each")):
            scene = f"{job}. 3 diners, {shorts} short spoons, {ladles} ladle{'' if ladles else 's'}."
            fits = tools[needed] >= Setting(3, 1, basis).total
            noun = w[needed]
            yield scene, full_question(w, enough, noun), _reply(w, fits, enough, noun)
            for tool, count in tools.items():
                if count:
                    point = "short spoon" if tool == "table.spoon" else "ladle"
                    this = w["choice.this"] + " " + w[tool]
                    yield (f"{scene} Point to the {point}.", full_question(w, works, this),
                           _reply(w, tool == needed, works, this))

    full = w["appetite.full"]
    for satisfied in (True, False):
        state = "full" if satisfied else "still hungry"
        for portions in (1, 2):
            scene = f"You are {state}. For two other diners you have {portions} of the 2 helpings needed."
            stew = w["food.stew"]
            yield scene, full_question(w, enough, stew), _reply(w, portions >= 2, enough, stew)
            yield scene, full_question(w, full, w["person.listener"]), _reply(w, satisfied, full, w["person.speaker"])


def seconds_rounds():
    """Follow the same batch. Only a released share can join the open pot."""
    w = vocabulary()
    stew, more = w["food.stew"], w["meal.more"]
    want, spare, left = w["desire.want"], w["supply.spare"], w["stock.remain"]

    # One diner answering all three questions. The last crew share is covered.
    for scene, wants, open_pot, covered in (
        ("You decline seconds. One helping in the pot, one held for the crew.", False, 1, 1),
        ("A friend eats the open helping. You still decline. Only the crew share remains.", False, 0, 1),
        ("You change your mind and want more. Only the crew share remains.", True, 0, 1),
        ("The sailor gives up that share. You still want more. One free helping.", True, 1, 0),
        ("You eat the last helping. You want no more. Both vessels are empty.", False, 0, 0),
    ):
        yield (scene, full_question(w, want, w["person.listener"], more, stew),
               _reply(w, wants, want, w["person.speaker"], more, stew))
        yield scene, full_question(w, spare, stew), _reply(w, open_pot > 0, spare, stew)
        yield scene, full_question(w, left, stew), _reply(w, open_pot + covered > 0, left, stew)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--seconds", action="store_true", help="Follow a reserved helping.")
    modes.add_argument("--enough", action="store_true", help="Practice merir and arul at supper.")
    args = parser.parse_args()
    if args.seconds:
        print("Answer in full as the diner. Use Ke for no. Count the covered bowl for xin.")
        repeat = vocabulary()["speech.repeat"]
        print("Type Uyus! to see the question again.")
        turns = []
        for _, group in groupby(seconds_rounds(), key=lambda turn: turn[0]):
            trio = list(group)
            shuffle(trio)
            turns.extend(trio)
    elif args.enough:
        print("Serve with one deep ladle. Eat with one short spoon each.")
        print("Answer in a full sentence without Ha. Start a negative with Ke. Answer ti with mi.")
        turns = list(enough_rounds())
    else:
        print("If the plan fits, answer Ia. Otherwise say Ke and give the corrected Var ni line.")
        turns = list(rounds())
    if not args.seconds:
        shuffle(turns)
    score = 0
    previous = None
    for scene, question, answer in turns:
        if args.seconds and scene != previous:
            print(scene)
            previous = scene
        prompt = question if args.seconds else f"{scene} {question}"
        guess = input(f"{prompt}  ")
        while args.seconds and spoken(guess) == [repeat]:
            guess = input(f"{prompt}  ")
        if spoken(guess.replace(".", " ")) == spoken(answer.replace(".", " ")):
            print("Right!")
            score += 1
        else:
            print(answer)
    print(f"{score} of {len(turns)} correct.")
