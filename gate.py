"""Notebooks 22–25. Speak a line at the faire gate, then type it to check the words."""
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


def fork_rounds():
    """The guide sees the layout. The walker faces into the fork throughout."""
    words = vocabulary()
    gate = words["waypoint.gate"].capitalize()
    names = {key: f"{words[sense].capitalize()} {gate}"
             for key, sense in (("Sea", "water.sea"), ("Fire", "hearth.fire"))}
    which = words["question.which"].capitalize()
    route, to = words["travel.route"], words["relation.destination"]
    go, wait = words["motion.go"].capitalize(), words["motion.wait"].capitalize()
    me, at = words["person.speaker"], words["position.at"]
    for key, name in names.items():
        yield f"Say: Which way to {key} Gate?", f"{which} {route} {to} {name}?"
        yield f"Say: I'm going to {key} Gate.", f"{go} {me} {to} {name}."
        yield f"Say: I'm waiting at {key} Gate.", f"{wait} {me} {at} {name}."

    # The practice fork is dry. Trade the signs independently of the guide's stance.
    sides = ("left", "right")
    for left, right in (("Sea", "Fire"), ("Fire", "Sea")):
        for facing in (False, True):
            stance = "Face the walker." if facing else "Stand beside the walker facing ahead."
            layout = f"{stance} Your left: {left}. Your right: {right}."
            for index, target in enumerate((left, right)):
                side = sides[1 - index if facing else index]
                call = words["direction." + side].capitalize()
                question = f"{which} {route} {to} {names[target]}?"
                yield f"{layout} {question}", call + "."
                for guess in sides:
                    check = f"{words['question.polar'].capitalize()} {words['side.' + guess]} {me}?"
                    reply = words["answer.yes" if guess == side else "answer.no"].capitalize()
                    yield f"{layout} {question} Walker checks: {check}", f"{reply}. {call}."


def crossing_rounds():
    """The keeper answers for one traveler or cart, one question at a time."""
    words = vocabulary()
    ha = words["question.polar"].capitalize()
    mi, ti = words["person.speaker"], words["person.listener"]
    permit, able = words["access.permit"], words["ability.passage"]
    cart = words["transport.cart"]
    cross, gate = words["motion.cross"], words["waypoint.gate"]
    yield "Say: Do I pass through the gate?", f"{ha} {cross} {mi} {gate}?"

    # Each set names who is allowed or who can get through. Neither implies the other.
    scenes = (
        ("Both have passes. Firm for both.", {mi, cart}, {mi, cart}),
        ("Walkers only. Mud stops wheels only.", {mi}, {mi}),
        ("Both have passes. Mud stops wheels only.", {mi, cart}, {mi}),
        ("Walkers only. Firm for both.", {mi}, {mi, cart}),
        ("Closed for unloading. Firm for both.", set(), {mi, cart}),
        ("Both have passes. Tide blocks both.", {mi, cart}, set()),
    )
    for traveler, reply_subject, label, subject in (
        (mi, ti, "me", "I"), (cart, cart, "the cart", "the cart")
    ):
        permission = f"{ha} {permit} {ti} {traveler}?"
        ability = f"{ha} {able} {traveler}?"
        yield f"Say: Will you let {label} through?", permission
        yield f"Say: Can {subject} get through?", ability
        for scene, allowed, passable in scenes:
            for question, claim, fact in (
                (permission, f"{permit} {mi} {reply_subject}", allowed),
                (ability, f"{able} {reply_subject}", passable),
            ):
                answer = claim if traveler in fact else f"{words['clause.negate']} {claim}"
                yield f"{scene} {question}", answer.capitalize() + "."


def spoken(line):
    """Compare spoken words. The learner need not type punctuation."""
    return line.strip().rstrip("?!.").casefold().split()


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--meet", action="store_true", help="track a call between two gates")
    modes.add_argument("--fork", action="store_true", help="guide someone at a fork")
    modes.add_argument("--cross", action="store_true", help="separate permission from ability")
    args = parser.parse_args()
    if args.cross:
        print("Translate 'Say' prompts. Otherwise answer as keeper in a full sentence.")
        print("Check permission and ground separately. Use ke before the verb to deny.")
        turns = list(crossing_rounds())
    elif args.fork:
        print("Translate 'Say' prompts. Otherwise guide the walker on two dry paths.")
        print("Answer Tibi or Rekam from their side. For a check, add Ia or Ke first.")
        turns = list(fork_rounds())
    elif args.meet:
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
