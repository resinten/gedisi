"""Proposed faire exercise. Answer as the caller at two neighbouring stalls."""
from random import shuffle

from gate import spoken
from gedisi import full_question
from tense_trial import ferry_form
from vocabulary import vocabulary


def call_turns(spoken_name, intended, answered, *, apologize=False):
    """One reply. None means no name was said or nobody was intended.

    The person who answered asks the first two questions. A friend asks
    for the names afterwards. Apology is independent of intention.
    """
    w = vocabulary()
    me, you, who = w["person.speaker"], w["person.listener"], w["question.who"]
    name, call = w["person.name"], w["speech.summon"]
    named = ferry_form(w["speech.call_name"], "as")
    meant = ferry_form(w["desire.intend"], "as")
    replied = ferry_form(w["speech.reply"], "as")
    no = w["clause.negate"].capitalize()
    preface = w["courtesy.sorry"].capitalize() + ". " if apologize else ""

    said = f"{named} {me} {name} {you}."
    wanted = f"{meant} {me} {call} {you}."
    yield (full_question(w, named, you, name, me),
           said.capitalize() if spoken_name == answered else f"{no} {said}")
    answer = wanted.capitalize() if intended == answered else f"{no} {wanted}"
    yield full_question(w, meant, you, call, me), preface + answer
    yield full_question(w, replied, who), f"{replied.capitalize()} {answered}."
    if intended is not None:
        yield (full_question(w, meant, you, call, who),
               f"{meant.capitalize()} {me} {call} {intended}.")


def scenes():
    # The spoken name, intended listener and respondent can all differ.
    yield "Practice whistle for nobody. Vela answers.", (None, None, "Vela"), True
    yield "Whistle for Meren. Vela answers.", (None, "Meren", "Vela"), True
    yield "Whistle for Meren. Meren answers.", (None, "Meren", "Meren"), False
    yield "Practice saying Vela's name to yourself. Vela answers.", ("Vela", None, "Vela"), True
    yield "Call Vela by name. Meren answers.", ("Vela", "Vela", "Meren"), True
    yield "Call Vela by name. Vela answers.", ("Vela", "Vela", "Vela"), False
    yield "Call Vela by name too late. Vela comes back up and answers.", ("Vela", "Vela", "Vela"), True


def practice():
    print("Answer in full as the caller. When prompted, add Lufe before your reply about intent.")
    score = total = 0
    for scene, facts, apologize in scenes():
        print(scene, "Apologize." if apologize else "Skip the apology.")
        turns = list(call_turns(*facts, apologize=apologize))
        for speaker, questions in ((facts[2], turns[:2]), ("A friend", turns[2:])):
            shuffle(questions)
            for question, answer in questions:
                guess = input(f"{speaker} asks “{question}”  ")
                correct = spoken(guess.replace(".", " ")) == spoken(answer.replace(".", " "))
                print("Right!" if correct else answer)
                total += 1
                score += correct
    print(f"{score} of {total} correct.")


if __name__ == "__main__":
    practice()
