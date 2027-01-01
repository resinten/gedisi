"""Notebook 22. Speak a line at the faire gate, then type it to check the words."""
from random import shuffle

from vocabulary import vocabulary


def rounds():
    """Five ways to talk about the same action in the two-friend scene."""
    words = vocabulary()
    ha, xe = words["question.polar"], words["mood.together"]
    ti, ni = words["person.listener"], words["person.inclusive"]
    gate = f"{words['position.at']} {words['waypoint.gate']}"
    for action, detail, phrase in (("go", " now", words["time.now"]),
                                   ("wait", " at the gate", gate)):
        verb = words["motion." + action]
        for extra, ending in (("", ""), (detail, " " + phrase)):
            base = action + extra
            progressive = action + "ing" + extra
            group = f"{verb} {ni}{ending}"
            yield f"Are you {progressive}?", f"{ha} {verb} {ti}{ending}?".capitalize()
            yield f"Shall we {base}?", f"{ha} {group}?".capitalize()
            yield f"Let's {base}!", f"{xe} {group}!".capitalize()
            yield f"We're {progressive}.", group.capitalize() + "."
            yield base.capitalize() + "!", f"{verb}{ending}!".capitalize()


def spoken(line):
    """Compare spoken words. The learner need not type punctuation."""
    return line.strip().rstrip("?!.").casefold().split()


if __name__ == "__main__":
    print("Say each line in Gedisi, then type it. Include now or at the gate when shown.")
    print("Use ha for questions, xe for let's. A bare command addresses your friend.")
    turns = list(rounds())
    shuffle(turns)
    score = 0
    for prompt, answer in turns:
        reply = input(prompt + "  ")
        if spoken(reply) == spoken(answer):
            score += 1
            print("Right!")
        else:
            print(answer)
    print(f"{score} of {len(turns)} correct.")
