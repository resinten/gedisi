"""Practice the proposed distinction between one each and one to share."""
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


if __name__ == "__main__":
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
