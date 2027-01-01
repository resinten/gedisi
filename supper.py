"""Notebook 17. Answer the cook from the other side of the counter."""
from itertools import product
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


if __name__ == "__main__":
    print("The cook speaks to you. Brian is the third person.")
    print("Answer the last question with Do mi, Do ti or Do Brian.")
    turns = list(rounds())
    shuffle(turns)
    score = 0
    for label, handoff, question, answer in turns:
        guess = input(f"{label} {handoff} {question}  ")
        reply = guess.strip().removesuffix(".").casefold().split()
        if reply == answer.removesuffix(".").casefold().split():
            print("Right!")
            score += 1
        else:
            print(answer)
    print(f"{score} of {len(turns)} correct.")
