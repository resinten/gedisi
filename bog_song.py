"""Practice asking about one singer's past at the bog grove."""
from random import shuffle

from gate import spoken
from tense_trial import ferry_form
from gedisi import full_question
from vocabulary import vocabulary


def exchanges(teacher, companion, pupil, *, past=False):
    """The questioner addresses the singer. The singer answers in first person."""
    w = vocabulary()
    who = w["question.who"]
    me, you = w["person.speaker"], w["person.listener"]
    with_word = w["relation.companion"]
    marker, learn = w["teaching.teach"].split()
    sing = w["music.sing"]
    if past:
        learn, sing = ferry_form(learn, "as"), ferry_form(sing, "as")
    teach = f"{marker.capitalize()} {learn}"
    unknown = f'{w["clause.negate"].capitalize()} {w["knowledge.answer"]} {me}.'
    return (
        (full_question(w, teach, who, you),
         unknown if teacher is None else f"{teach} {teacher} {me}."),
        (full_question(w, sing, you, with_word, who),
         f"{sing.capitalize()} {me} {with_word} {companion}."),
        (full_question(w, teach, you, who), f"{teach} {me} {pupil}."),
    )


def practice():
    print("Reply as the singer in full. Type quit to stop.")
    names = ["Meren", "Vela", "Brian"]
    for past, missing in ((False, False), (True, False), (True, True)):
        shuffle(names)
        teacher, companion, pupil = names
        if missing:
            teacher = None
        print(f"Teacher {teacher or 'unknown'} · Sang with {companion} · Taught {pupil}")
        print("Use -as for past events." if past else "Use bare verbs. Recall last winter.")
        if missing:
            print("Keep “I don’t know” in the present.")
        turns = list(exchanges(teacher, companion, pupil, past=past))
        shuffle(turns)
        for question, model in turns:
            reply = spoken(input(question + "  "))
            if reply == ["quit"]:
                return
            print("Right!" if reply == spoken(model) else model)


if __name__ == "__main__":
    practice()
