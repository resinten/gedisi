"""Proposed knot lesson. Ask for a turn, then listen for what actually happened."""
from random import shuffle

from gate import spoken
from gedisi import full_question
from tense_trial import ferry_form
from vocabulary import vocabulary


def requests():
    w = vocabulary()
    me, you = w["person.speaker"], w["person.listener"]
    yield "Ask for a demonstration.", full_question(w, w["teaching.show"], you)
    yield "Ask for a go at tying it.", full_question(w, w["action.attempt"], me)
    yield "Ask to test the finished knot.", full_question(w, w["handling.test"], me, w["cord.knot"])
    yield "Ask explicitly if your friend will let you.", full_question(w, w["permission.act"], you, me)
    yield "Ask whether you can manage it.", full_question(w, w["ability.task"], me)


def reports():
    """Each report stands alone. A completed deliberate tie entails an attempt."""
    w = vocabulary()
    me = w["person.speaker"]
    attempt = ferry_form(w["action.attempt"], "as")
    test = ferry_form(w["handling.test"], "as")
    tie = ferry_form(w["handling.tie"], "as")
    permit = ferry_form(w["permission.act"], "as")
    knot, apple = w["cord.knot"], w["food.tree_fruit"]
    no = w["clause.negate"]
    answers = {
        True: w["answer.yes"].capitalize() + ".",
        False: w["answer.no"].capitalize() + ".",
        None: f"{no.capitalize()} {w['knowledge.answer']} {me}.",
    }
    questions = (
        full_question(w, attempt, "Vela"),
        full_question(w, tie, "Vela", apple),
        full_question(w, test, "Vela", knot),
    )
    allowed = f"{permit.capitalize()} Meren {me}."
    tried = f"{attempt.capitalize()} {me}."
    tied = f"{tie.capitalize()} {me} {apple}."
    checked = f"{test.capitalize()} {me} {knot}."
    for line, facts in (
        (f"{w['ability.task'].capitalize()} {me}.", (None, None, None)),
        (allowed, (None, None, None)),
        (f"{allowed} {no.capitalize()} {attempt} {me}.", (False, False, None)),
        (tried, (True, None, None)),
        (f"{tried} {no.capitalize()} {tie} {me} {apple}.", (True, False, None)),
        (checked, (None, None, True)),
        (tied, (True, True, None)),
        (f"{tied} {no.capitalize()} {test} {me} {knot}.", (True, True, False)),
    ):
        for question, fact in zip(questions, facts, strict=True):
            yield line, question, answers[fact]


def drill(turns):
    shuffle(turns)
    score = 0
    for prompt, answer in turns:
        correct = spoken(input(prompt + "  ")) == spoken(answer)
        print("Right!" if correct else answer)
        score += correct
    return score


def practice():
    print("Your friend is tying an apple to a basket. Ask five questions in Gedisi.")
    turns = list(requests())
    score = drill(turns)
    print("Each report starts fresh. Kelen alone concerns trying to tie the apple.")
    print("Tying it on purpose counts as trying. Anyone can test the finished knot.")
    print("Answer Ia, Ke or Ke pespa mi from Vela's words alone.")
    checks = [(f"Vela says “{line}” {question}", answer) for line, question, answer in reports()]
    score += drill(checks)
    print(f"{score} of {len(turns) + len(checks)} correct.")


if __name__ == "__main__":
    practice()
