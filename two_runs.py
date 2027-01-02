"""Two travelers stand at opposite ends of a pair of boats or carts."""
from random import shuffle

from gate import spoken
from gedisi import full_question
from vocabulary import vocabulary


def rounds():
    w = vocabulary()
    go = w["motion.go"]
    which, where_to = w["question.which"], w["question.destination"]
    near, far = w["choice.this"], w["choice.that"]
    to, at = w["relation.destination"], w["position.at"]
    island, mouth = w["land.island"], w["water.river_mouth"]
    gate = w["waypoint.gate"].capitalize()
    sea = f"{w['water.sea'].capitalize()} {gate}"
    fire = f"{w['hearth.fire'].capitalize()} {gate}"

    for vehicle, goals, meeting_places in (
        (w["vessel.boat"], (island, mouth), (None,)),
        (w["transport.cart"], (sea, fire), (sea, fire)),
    ):
        for meeting in meeting_places:
            for mine, theirs in (goals, goals[::-1]):
                clue = f"Beside you → {mine}. Beside your friend → {theirs}."
                if meeting:
                    clue += f" Both carts wait at {meeting}."
                turns = []
                # Your friend asks. Their near vehicle is your far one.
                for goal, question_side, answer_side in (
                    (mine, far, near), (theirs, near, far)
                ):
                    turns.append((full_question(w, go, which, vehicle, to, goal),
                                  f"{answer_side.capitalize()} {vehicle}."))
                    turns.append((full_question(w, go, question_side, vehicle, where_to),
                                  f"{to.capitalize()} {goal}."))
                if meeting:
                    turns.append((f"{vehicle.capitalize()} {w['question.where']}?",
                                  f"{at.capitalize()} {meeting}."))
                yield clue, turns


def practice():
    print("Your friend asks. Name this or that vehicle, its goal with do, or its location with in.")
    print("Type quit to stop. Reset positions each round.")
    scenes = list(rounds())
    shuffle(scenes)
    for clue, turns in scenes:
        print(clue)
        shuffle(turns)
        for question, model in turns:
            reply = spoken(input(question + "  "))
            if reply == ["quit"]:
                return
            print("Right!" if reply == spoken(model) else model)


if __name__ == "__main__":
    practice()
