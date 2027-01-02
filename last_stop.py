"""Hear four questions about one boat or cart. Answer only from the clue."""
from random import shuffle

from gate import spoken
from tense_trial import ferry_form
from vocabulary import vocabulary


def rounds(vehicle):
    w = vocabulary()
    subject = w[{"boat": "vessel.boat", "cart": "transport.cart"}[vehicle]]
    ha, here = w["question.polar"].capitalize(), w["position.here"]
    stop = f"{ha} {w['motion.halt']} {subject} {here}?"
    arrived = f"{ha} {ferry_form(w['motion.arrive'], 'as')} {subject}?"
    wait = f"{ha} {w['motion.wait']} {subject} {here}?"
    end = f"{ha} {w['travel.end']} {w['travel.trip']} {here}?"
    yes = w["answer.yes"].capitalize() + "."
    no = w["answer.no"].capitalize() + "."
    unknown = f'{w["clause.negate"].capitalize()} {w["knowledge.answer"]} {w["person.speaker"]}.'

    yield ("Due to stop here. Still approaching. The crew will go on to another stop.",
           {stop: yes, arrived: no, wait: unknown, end: no})
    yield ("Went straight past without calling. The trip continues.",
           {stop: no, arrived: no, wait: no, end: no})
    yield ("Just pulled in. That is all you know.",
           {stop: yes, arrived: yes, wait: unknown, end: unknown})
    yield ("Pulled in and waiting for a passenger. One more stop on this trip.",
           {stop: yes, arrived: yes, wait: yes, end: no})
    yield ("Pulled in and waiting for a passenger. This trip ends here. She takes the next run.",
           {stop: yes, arrived: yes, wait: yes, end: yes})


def practice():
    print("Each scene starts fresh. Answer Ia, Ke or Ke pespa mi. Type quit to stop.")
    scenes = [(vehicle, *scene) for vehicle in ("boat", "cart") for scene in rounds(vehicle)]
    shuffle(scenes)
    for vehicle, clue, answers in scenes:
        print(f"{vehicle.title()} · {clue}")
        questions = list(answers)
        shuffle(questions)
        for question in questions:
            reply = spoken(input(question + "  "))
            if reply == ["quit"]:
                return
            model = answers[question]
            print("Right!" if reply == spoken(model) else model)


if __name__ == "__main__":
    practice()
