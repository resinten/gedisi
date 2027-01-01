"""Notebooks 17 and 18. Practice at supper and the wash bench."""
from argparse import ArgumentParser
from itertools import permutations, product
from random import shuffle

from vocabulary import vocabulary


def rounds():
    """Yield label, handoff, cook's question and listener's answer for three people."""
    words = vocabulary()
    me, you = words["person.speaker"], words["person.listener"]
    who, give = words["question.who"], words["transfer.hand"]
    intended, to = words["relation.intended"], words["relation.recipient"]
    # The cook speaks first. When the listener replies, mi and ti change people.
    reply_as_listener = {me: you, you: me, "Brian": "Brian"}
    items = (words["table.bowl"], words["table.spoon"])
    for item, user, receiver in product(items, reply_as_listener, (you, "Brian")):
        label = f"{item.capitalize()} {intended} {user}."
        handoff = f"{give.capitalize()} {me} {item} {to} {receiver}."
        yield (label, handoff, f"{item.capitalize()} {intended} {who}?",
               f"{intended.capitalize()} {reply_as_listener[user]}.")
        yield (label, handoff, f"{give.capitalize()} {me} {item} {to} {who}?",
               f"{to.capitalize()} {reply_as_listener[receiver]}.")


def wash_rounds():
    """Use English clues so the learner must choose which role the question asks for."""
    words = vocabulary()
    bowl, wash = words["table.bowl"], words["cleaning.wash"]
    who, intended = words["question.who"], words["relation.intended"]
    people = {"you": words["person.speaker"], "friend": words["person.listener"],
              "Brian": "Brian"}
    # Repeat each scene with the diner doing the washing.
    for owner, diner, helper in permutations(people):
        for washer in (helper, diner):
            scene = f"Owner = {owner}, diner = {diner}, washer = {washer}."
            yield (scene, f"{bowl.capitalize()} {who}?",
                   f"{bowl.capitalize()} {people[owner]}.")
            yield (scene, f"{bowl.capitalize()} {intended} {who}?",
                   f"{bowl.capitalize()} {intended} {people[diner]}.")
            yield (scene, f"{wash.capitalize()} {who} {bowl}?",
                   f"{wash.capitalize()} {people[washer]} {bowl}.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--wash", action="store_true", help="practice with borrowed bowls")
    if parser.parse_args().wash:
        print("Your friend asks. You = mi, friend = ti, Brian = Brian.")
        print("Answer in full, replacing ko with the right person.")
        turns = list(wash_rounds())
    else:
        print("The cook speaks to you. Brian is the third person.")
        print("Answer the last question with Do mi, Do ti or Do Brian.")
        turns = list(rounds())
    shuffle(turns)
    score = 0
    for *prompt, answer in turns:
        guess = input(" ".join(prompt) + "  ")
        reply = guess.strip().removesuffix(".").casefold().split()
        if reply == answer.removesuffix(".").casefold().split():
            print("Right!")
            score += 1
        else:
            print(answer)
    print(f"{score} of {len(turns)} correct.")
