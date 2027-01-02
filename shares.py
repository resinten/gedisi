"""Practice sharing, counting and checking supplies at supper."""
from argparse import ArgumentParser
from dataclasses import dataclass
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


def enough_rounds():
    """Ask about the available supply, one tool or one diner."""
    w = vocabulary()

    def reply(fits, verb, subject):
        parts = [verb, subject]
        if not fits:
            parts.insert(0, w["clause.negate"])
        return " ".join(parts).capitalize() + "."

    enough, works = w["supply.enough"], w["ability.tool"]
    for shorts, ladles in ((2, 1), (3, 1), (3, 0)):
        tools = {"table.spoon": shorts, "table.ladle": ladles}
        for job, needed, basis in (("Serve", "table.ladle", "pool"),
                                   ("Eat", "table.spoon", "each")):
            scene = f"{job}. 3 diners, {shorts} short spoons, {ladles} ladle{'' if ladles else 's'}."
            fits = tools[needed] >= Setting(3, 1, basis).total
            noun = w[needed]
            yield scene, full_question(w, enough, noun), reply(fits, enough, noun)
            for tool, count in tools.items():
                if count:
                    point = "short spoon" if tool == "table.spoon" else "ladle"
                    this = w["choice.this"] + " " + w[tool]
                    yield (f"{scene} Point to the {point}.", full_question(w, works, this),
                           reply(tool == needed, works, this))

    full = w["appetite.full"]
    for satisfied in (True, False):
        state = "full" if satisfied else "still hungry"
        for portions in (1, 2):
            scene = f"You are {state}. For two other diners you have {portions} of the 2 helpings needed."
            stew = w["food.stew"]
            yield scene, full_question(w, enough, stew), reply(portions >= 2, enough, stew)
            yield scene, full_question(w, full, w["person.listener"]), reply(satisfied, full, w["person.speaker"])


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--enough", action="store_true", help="Practice merir and arul at supper.")
    if parser.parse_args().enough:
        print("Serve with one deep ladle. Eat with one short spoon each.")
        print("Answer in a full sentence without Ha. Start a negative with Ke. Answer ti with mi.")
        turns = list(enough_rounds())
    else:
        print("If the plan fits, answer Ia. Otherwise say Ke and give the corrected Var ni line.")
        turns = list(rounds())
    shuffle(turns)
    score = 0
    for scene, question, answer in turns:
        guess = input(f"{scene} {question}  ")
        if spoken(guess.replace(".", " ")) == spoken(answer.replace(".", " ")):
            print("Right!")
            score += 1
        else:
            print(answer)
    print(f"{score} of {len(turns)} correct.")
