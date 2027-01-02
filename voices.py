"""Proposed camp exercise. Listen for the first reply and a familiar singer."""
from random import shuffle

from gate import spoken
from gedisi import full_question
from tense_trial import ferry_form
from vocabulary import vocabulary


def exchanges(first, recognized, *, heard=True, told=False, past=False):
    """Only the first singer answers. A familiar voice may join later.

    'heard' concerns the first call alone. Being told reveals the answerer
    without changing what the listener heard or recognized during the song.
    """
    if not first:
        raise ValueError("Name the first singer, even when the listener cannot.")
    if not heard and first == recognized:
        raise ValueError("The first singer falls silent before the others join.")
    w = vocabulary()
    who = w["question.who"]
    me, you = w["person.speaker"], w["person.listener"]
    no = w["clause.negate"].capitalize()

    def verb(key):
        stem = w[key]
        return ferry_form(stem, "as") if past else stem

    hear = verb("hearing.call")
    recognize = verb("memory.recognize")
    reply = verb("speech.reply")
    known = told or recognized == first
    return (
        (full_question(w, hear, you),
         f"{hear.capitalize()} {me}." if heard else f"{no} {hear} {me}."),
        (full_question(w, recognize, you, who),
         f"{recognize.capitalize()} {me} {recognized}." if recognized else f"{no} {recognize} {me}."),
        (full_question(w, reply, who),
         f"{reply.capitalize()} {first}." if known else f"{no} {w['knowledge.answer']} {me}."),
    )


def rhythm_clue(*, past=False):
    """The familiar singer asks the listener what gave them away."""
    w = vocabulary()
    recognize = w["memory.recognize"]
    if past:
        recognize = ferry_form(recognize, "as")
    you = w["person.listener"]
    return (
        full_question(w, recognize, you, w["person.speaker"], w["question.which"], w["manner.way"]),
        f"{w['music.rhythm'].capitalize()} {you}.",
    )


def practice():
    print("Only the first solo counts as the answer. Report one familiar voice or none.")
    print("Use full replies. If you can't name the first singer, say Ke pespa mi.")
    score = total = 0
    for past in (False, True):
        print("Use -as for the song. Keep present uncertainty bare." if past else "Use bare verbs.")
        first, later = ("Meren", "Vela") if past else ("Brian", "Meren")
        for scene, recognized, heard, told in (
            (f"You hear the solo and recognize {first} immediately.", first, True, False),
            (f"New round. You hear the solo. You recognize only {later} in the chorus.", later, True, False),
            (f"Same song. You now learn {first} answered. You recognized only {later}.", later, True, True),
            (f"New round. You miss the solo and recognize nobody. A friend tells you {first} answered.", None, False, True),
        ):
            print(scene)
            turns = list(exchanges(first, recognized, heard=heard, told=told, past=past))
            shuffle(turns)
            if recognized:
                clue, answer = rhythm_clue(past=past)
                turns.append((f"{recognized} asks how you knew. Say 'Your rhythm.'\n{clue}", answer))
            for question, answer in turns:
                guess = spoken(input(question + "  "))
                correct = guess == spoken(answer)
                print("Right!" if correct else answer)
                score += correct
                total += 1
    print(f"{score} of {total} correct.")


if __name__ == "__main__":
    practice()
