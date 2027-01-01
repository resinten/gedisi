"""Notebook 39. A short practice round at the sail loft."""
from random import shuffle

from wages import spoken
from vocabulary import vocabulary


def rounds():
    """Each prompt stands alone. Only the parties can set the terms."""
    w = vocabulary()
    needle = w["tool.needle"]
    me, you = w["person.speaker"], w["person.listener"]
    no = w["clause.negate"]
    yield "Say the needle is cold.", f"{w['condition.cold']} {needle}."
    yield "Report the break. Leave the cause open.", f"{w['change.break']} {needle}."
    yield "You snapped it. Say you did.", f"{w['action.break']} {me} {needle}."
    yield "They ask who broke it. You don't know.", f"{no} {w['knowledge.answer']} {me}."

    for identity, meaning in (("original", "comparison.same"), ("spare", "comparison.other")):
        for condition, prefix in (("sews this hem", ""), ("eye too small", no + " ")):
            prompt = f"The {identity}, {condition}. Same needle? Will it work?"
            yield prompt, f"{w[meaning]} {needle}. {prefix}{w['ability.tool']} {needle}."

    amount = f"{w['number.one']} {needle}"
    yield "Borrower. Both pieces are back. Ask if you owe one needle.", (
        f"{w['question.polar']} {w['trade.owe']} {me} {amount}?"
    )
    for role, who in (("Borrower", me), ("Lender", you)):
        yield f"{role}. You agreed a spare is due. State the debt.", (
            f"{w['trade.owe']} {who} {amount}."
        )
    for terms, answer in (("a loan until dusk", "answer.yes"),
                          ("the agreed replacement", "answer.no")):
        yield (f"Lender. A replacement was due. You took the spare as {terms}. "
               "Does the borrower still owe a needle? Yes or no."), w[answer] + "."


def practice():
    turns = list(rounds())
    shuffle(turns)
    print("Fresh scene each turn. For two questions, use Xus or Tir, then Arul or Ke arul.")
    print("Name the needle in both answers. Type quit to stop.")
    for prompt, answer in turns:
        reply = input(prompt + "  ")
        if spoken(reply) == ["quit"]:
            return
        if spoken(reply) == spoken(answer):
            print("Right!")
        else:
            print(". ".join(part.capitalize() for part in answer.split(". ")))


if __name__ == "__main__":
    practice()
