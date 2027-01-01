"""Notebook 31. One stone per errand, however many times you hear it."""
from dataclasses import dataclass, field
from random import choice, shuffle

from gate import spoken
from gedisi import spell
from vocabulary import vocabulary


WORDS = vocabulary()
CARGO = {"bag": WORDS["container.bag"], "blanket": WORDS["bedding.blanket"]}
COUNTS = {spell(n): n for n in (1, 2, 3)}


@dataclass
class Errand:
    """One caller stays at the post. Only moving the load finishes the job."""
    count: int
    item: str
    confirmed: bool = field(default=False, init=False)
    delivered: bool = field(default=False, init=False)

    def __post_init__(self):
        if type(self.count) is not int or self.count not in COUNTS.values() or self.item not in CARGO:
            raise ValueError("Use one to three bags or blankets.")

    def call(self, mask=None):
        count = "[bell]" if mask == "count" else spell(self.count)
        cargo = "[bell]" if mask == "item" else CARGO[self.item]
        return f"{WORDS['motion.bring'].capitalize()} {count} {cargo} {WORDS['position.here']}!"

    def respond(self, line):
        parts = spoken(line)
        said = " ".join(parts)
        if said == WORDS["speech.repeat"]:
            return self.call()
        if self.delivered:
            return "The stone is in the bowl. This errand is over."
        if said == f"{WORDS['hearing.sound']} {WORDS['person.speaker']} {WORDS['signal.bell']}":
            return "You heard the bell. Ask for the words or check a guess."
        if said == f"{WORDS['question.polar']} {WORDS['teaching.show']} {WORDS['person.listener']}":
            return "The caller shows how to tie the bundle with a scrap of cloth."
        if len(parts) == 2 and parts[0] in COUNTS and parts[1] in CARGO.values():
            self.confirmed = COUNTS[parts[0]] == self.count and parts[1] == CARGO[self.item]
            if self.confirmed:
                return WORDS["answer.yes"].capitalize() + "."
            return f"{WORDS['answer.no'].capitalize()}. {self.call()}"
        if said == "carry":
            if not self.confirmed:
                return "Check the count and item first."
            self.delivered = True
            return f"Into the boat: {self.count} {self.item}{'s' if self.count > 1 else ''}."
        return "Try Uyus! or check a count and item, like Kir mimon?"


if __name__ == "__main__":
    print("Each stone is a new job. The bell covers a word. Ask Uyus! to hear it again.")
    print("Check the load with a count and item. After Ia, type carry to move it or quit to stop.")
    print("aen / kir / mir = 1 / 2 / 3     mahar = bag     mimon = blanket")
    jobs = [Errand(n, item) for n in COUNTS.values() for item in CARGO]
    again = choice(jobs)
    jobs.append(Errand(again.count, again.item))
    shuffle(jobs)
    for number, job in enumerate(jobs, 1):
        mask = "item" if number % 2 else "count"
        print(f"\nStone {number}. {job.call(mask)}")
        while not job.delivered:
            line = input("> ")
            if line.strip().casefold() == "quit":
                raise SystemExit
            print(job.respond(line))
    print(f"{len(jobs)} stones in the bowl. The boat is loaded.")
