"""Notebook 41. One friend asks, the other decides whether to stay."""
from random import shuffle

from gate import spoken
from vocabulary import vocabulary


def rounds():
    """Start fresh each time. The caller is at Sea Gate."""
    w = vocabulary()
    wait, arrive = w["motion.wait"], w["motion.arrive"]
    me, you, here = w["person.speaker"], w["person.listener"], w["position.here"]
    bell, until = w["time.bell"], w["time.until"]
    yes, no = w["answer.yes"].capitalize() + ".", w["answer.no"].capitalize() + "."
    ha = w["question.polar"].capitalize()
    ask = f"{ha} {wait} {you} {here}?"
    clarify = w["question.wait_end"].capitalize() + "?"
    yield (
        (ask + " Ask until when.", clarify),
        (f"{until.capitalize()} {bell}. Decline in one word.", no),
        ("Your friend leaves. Did you agree to wait?", no),
    )
    come, at = w["motion.come"].capitalize(), w["time.at"]
    yield (
        (f"{come} {here} {at} {bell}! Agree in one word.", yes),
        ("Did you agree to stay here until the bell?", no),
    )
    # The caller names the endpoint. You repeat it from your side.
    for end, cue, echo in (
        ("bell", bell, bell),
        ("return", f"{arrive} {me}", f"{arrive} {you}"),
    ):
        for first in ("bell", "return"):
            event = ("The bell rings first." if first == "bell"
                     else "Your friend returns before the bell.")
            yield (
                (ask + " Ask until when.", clarify),
                (f"{until.capitalize()} {cue}. Say you’ll wait here and for how long.",
                 f"{wait.capitalize()} {me} {here} {until} {echo}."),
                (event + " Still obliged to wait?", yes if first != end else no),
            )


def practice():
    turns = list(rounds())
    shuffle(turns)
    print("At Sea Gate. Your friend speaks first. Type quit to stop.")
    print("Start fresh each round. Use the model answer if you miss a line.")
    print("Answer checks in one word, Ia or Ke.")
    for turn in turns:
        print("Sea Gate")
        for prompt, model in turn:
            reply = spoken(input(prompt + "  "))
            if reply == ["quit"]:
                return
            print("Right!" if reply == spoken(model) else model)


if __name__ == "__main__":
    practice()
