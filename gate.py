"""Notebooks 22 and 23. Speak a line at the faire gate, then type it to check the words."""
from argparse import ArgumentParser
from random import shuffle

from vocabulary import vocabulary


def rounds():
    """Five ways to talk about the same action in the two-friend scene."""
    words = vocabulary()
    ha, xe = words["question.polar"], words["mood.together"]
    ti, ni = words["person.listener"], words["person.inclusive"]
    gate = f"{words['position.at']} {words['waypoint.gate']}"
    for action, detail, phrase in (("go", " now", words["time.now"]),
                                   ("wait", " at the gate", gate)):
        verb = words["motion." + action]
        for extra, ending in (("", ""), (detail, " " + phrase)):
            base = action + extra
            progressive = action + "ing" + extra
            group = f"{verb} {ni}{ending}"
            yield f"Are you {progressive}?", f"{ha} {verb} {ti}{ending}?".capitalize()
            yield f"Shall we {base}?", f"{ha} {group}?".capitalize()
            yield f"Let's {base}!", f"{xe} {group}!".capitalize()
            yield f"We're {progressive}.", group.capitalize() + "."
            yield base.capitalize() + "!", f"{verb}{ending}!".capitalize()


def meeting_rounds():
    """Echo the meeting place or ask which gate. A walk alone leaves the call intact."""
    words = vocabulary()
    gate = words["waypoint.gate"]
    at = words["position.at"].capitalize()
    which = f"{words['question.which'].capitalize()} {gate}?"
    call = f"{words['motion.come'].capitalize()} {words['position.here']}!"
    gates = {"Sea": words["water.sea"], "Fire": words["hearth.fire"]}
    names = {key: f"{at} {form.capitalize()} {gate.capitalize()}."
             for key, form in gates.items()}

    me = words["person.speaker"]
    yield "Say: Come here!", call
    yield "Say: I'm coming.", f"{words['motion.come'].capitalize()} {me}."
    yield "Say: I'm going.", f"{words['motion.go'].capitalize()} {me}."
    yield "Say: I've arrived.", f"{words['motion.arrive'].capitalize()} {me}."
    yield "Say: I'm waiting here.", f"{words['motion.wait'].capitalize()} {me} {words['position.here']}."
    yield "Say: Are you waiting there?", (
        f"{words['question.polar'].capitalize()} {words['motion.wait']} "
        f"{words['person.listener']} {words['position.there']}?"
    )

    for start, other in (("Sea", "Fire"), ("Fire", "Sea")):
        first = f"Friend at {start} Gate calls: {call}"
        walk = f"Friend walks to {other} Gate."
        yield f"{first} Friend stays.", names[start]
        yield f"{first} {walk} No new call.", names[start]
        yield f"{first} {walk} Calls again: {call}", names[other]
        for named in (start, other):
            yield f"{first} {walk} Sets the meeting at {named} Gate.", names[named]
        yield f"First call from an unknown gate: {call} You now see your friend at {start} Gate.", which

    yield f"Two possible gates. Friend says: {at} {gate}.", which
    yield f"First call from an unknown gate: {call}", which


def spoken(line):
    """Compare spoken words. The learner need not type punctuation."""
    return line.strip().rstrip("?!.").casefold().split()


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--meet", action="store_true", help="track a call between two gates")
    if parser.parse_args().meet:
        print("For 'Say', translate the line. Otherwise echo the meeting place or ask which gate.")
        print("A new call can change the plan. Walking alone leaves it in place. Reset each turn.")
        turns = list(meeting_rounds())
    else:
        print("Say each line in Gedisi, then type it. Include now or at the gate when shown.")
        print("Use ha for questions, xe for let's. A bare command addresses your friend.")
        turns = list(rounds())
    shuffle(turns)
    score = 0
    for prompt, answer in turns:
        reply = input(prompt + "  ")
        if spoken(reply) == spoken(answer):
            score += 1
            print("Right!")
        else:
            print(answer)
    print(f"{score} of {len(turns)} correct.")
