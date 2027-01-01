"""Notebook 35. Ask about the crew and the bag before deciding together."""
from random import choice

from gate import spoken
from vocabulary import vocabulary


def practice(crew_first: bool):
    """One scripted crossing. Only an agreed wait advances the scene."""
    words = vocabulary()
    ha, now = words["question.polar"], words["time.now"].split()
    ready, packed = words["readiness.people"], words["readiness.load"]
    we, bag = words["person.inclusive"], words["container.bag"]
    yes = words["answer.yes"].capitalize() + "."
    no = words["answer.no"].capitalize() + "."
    pending = words["readiness.pending"].capitalize() + "."
    wait = [words["mood.together"], words["motion.wait"], we]
    go = [ha, words["motion.go"], we]
    subjects = {(ha, ready, we): we, (ha, packed, bag): bag}
    scenes = (
        (crew_first, not crew_first, "The crew and the supper bag are on the steps."),
        (True, True, "The ferry is still coming alongside."),
        (True, True, "The skipper waves you aboard."),
    )
    stage = 0
    topic = None
    print("Ha velen ni? / Ha velen mahar? / Ha velen tu kewar?")
    print("Xe kemel ni! / Ha tal ni? / quit")
    print(scenes[stage][2])
    while True:
        line = spoken(input("> "))
        if line == ["quit"]:
            return
        if line == wait:
            stage = min(stage + 1, len(scenes) - 1)
            print(yes, scenes[stage][2])
            continue
        crew_ready, bag_ready, _ = scenes[stage]
        if line == go or line == go + now:
            topic = None
            if crew_ready and bag_ready and stage == len(scenes) - 1:
                print(yes, "You carry the bag aboard together.")
                return
            print(no, "Xe kemel ni!")
            continue

        # An unnamed follow-up keeps its subject across a wait.
        if line[-len(now):] == now:
            line = line[:-len(now)]
        if tuple(line) in subjects:
            topic = subjects[tuple(line)]
        elif line != [ha, ready] or topic is None:
            print("Name the crew (Ha velen ni?) or the bag (Ha velen mahar?).")
            continue
        is_ready = crew_ready if topic == we else bag_ready
        print(yes if is_ready else pending)


if __name__ == "__main__":
    practice(choice((True, False)))
