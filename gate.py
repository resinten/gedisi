"""Faire and landing lessons. Speak a line at the faire gate, then type it to check the words."""
from argparse import ArgumentParser
from random import shuffle

from tense_trial import ferry_form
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


def course_rounds():
    """A crew carrying a sail. Ask about the announced plan, never infer a turn."""
    w = vocabulary()
    mi, ti = w["person.speaker"], w["person.listener"]
    ha, ke = w["question.polar"].capitalize(), w["clause.negate"].capitalize()
    call = w["duty.course"].capitalize()
    yield "Say: Whose call is it?", f"{call} {w['question.who']}?"
    yield "Say: My call. Use two words.", f"{call} {mi}."
    wait = f"{w['motion.wait'].capitalize()} {mi} {w['time.until']} {w['time.bell']}."
    yield "Say: I'll wait until the bell. Use the bare verb.", wait

    ask_route = (f"{w['question.which'].capitalize()} {w['travel.route']} "
                 f"{w['relation.destination']} {w['vessel.boat']}?")
    for side, other in (("left", "right"), ("right", "left")):
        verb = ferry_form(w["direction." + side], "or")
        plan = f"{verb.capitalize()} {mi}."
        previous = f"{ferry_form(w['direction.' + other], 'or').capitalize()} {mi}."
        check = f"{ha} {verb} {ti}?"
        yield f"Say: I'll go {side}.", plan
        yield f"Say: Will you go {side}?", check
        yield f"Leader: {plan} Wind turns. No further words.", check
        yield f"Leader: {previous} Wind turns. Leader: {plan}", check
        yield f"Leader: {plan} Then: {ke} {verb} {mi}.", ask_route
    yield f"Leader: {call} {mi}. {wait} The bell rings.", ask_route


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


def witness_rounds():
    """Retell only what the named speaker said about one cart on one tide."""
    words = vocabulary()
    ha, ke = words["question.polar"].capitalize(), words["clause.negate"]
    mi, ti = words["person.speaker"], words["person.listener"]
    see, cart = words["perception.see"], words["transport.cart"]
    hear, news = words["hearing.report"], words["speech.account"]
    gate = words["waypoint.gate"]
    unknown = f"{ke.capitalize()} {words['knowledge.answer']} {mi}."
    answers = {True: words["answer.yes"].capitalize() + ".",
               False: words["answer.no"].capitalize() + ".", None: unknown}

    yield "Say: Did the cart pass through the gate?", f"{ha} {words['motion.cross']} {cart} {gate}?"
    yield "Say: Did you see the cart?", f"{ha} {see} {ti} {cart}?"
    yield "Say: Did you hear the news?", f"{ha} {hear} {ti} {news}?"
    yield "Say: I don't know.", unknown
    yield "Say: I didn't see the cart.", f"{ke.capitalize()} {see} {mi} {cart}."
    yield "Say: I heard the news.", f"{hear.capitalize()} {mi} {news}."

    def report(crossed, saw, heard):
        # Only a bare yes or no answers the crossing question.
        parts = [answers[crossed]]
        for fact, verb, noun in ((saw, see, cart), (heard, hear, news)):
            if fact is not None:
                line = f"{verb} {mi} {noun}."
                parts.append((line if fact else f"{ke} {line}").capitalize())
        return " ".join(parts)

    topics = ("Did the cart get through?", "Did they see the cart?", "Did they hear the news?")
    # None leaves a fact open in this account, even if the other speaker supplies it.
    for sea, fire in (
        ((None, False, True), (True, True, None)),
        ((False, True, None), (None, False, True)),
        ((None, True, False), (None, None, True)),
        ((True, False, True), (None, True, True)),
    ):
        scene = f'Sea Gate: "{report(*sea)}" Fire Gate: "{report(*fire)}"'
        for source, facts in (("Sea", sea), ("Fire", fire)):
            for topic, fact in zip(topics, facts):
                yield f"{scene} According to {source} Gate: {topic}", answers[fact]


def load_rounds():
    """One bag and one bundle of wool. A new call changes only its own load."""
    words = vocabulary()
    bring, send = words["motion.bring"].capitalize(), words["motion.send"].capitalize()
    here = words["position.here"]
    gates = {key: f"{words[sense].capitalize()} {words['waypoint.gate'].capitalize()}"
             for key, sense in (("Sea", "water.sea"), ("Fire", "hearth.fire"))}
    to = words["relation.destination"]
    which = f"{words['question.which'].capitalize()} {words['waypoint.gate']}?"
    mi, ti = words["person.speaker"], words["person.listener"]
    hand, recipient = words["transfer.hand"], words["relation.recipient"]
    items = {"bag": words["container.bag"], "wool": words["material.wool"]}
    for item, noun in items.items():
        yield f"Say: Bring the {item} here!", f"{bring} {noun} {here}!"
        yield f"Say: I'm carrying the {item}.", f"{words['handling.carry'].capitalize()} {mi} {noun}."
        for key, gate in gates.items():
            yield f"Say: Send the {item} to {key} Gate!", f"{send} {noun} {to} {gate}!"

        question = f"{words['question.polar'].capitalize()} {hand} {ti} {noun} {recipient} {mi}?"
        for event, received in (("You still hold it.", False), ("You handed it to Brian.", False),
                                ("You handed it to Meren.", True)):
            claim = f"{hand} {mi} {noun} {recipient} {ti}."
            answer = claim if received else f"{words['clause.negate']} {claim}"
            yield f"You reached the post with the {item}. {event} Meren: {question}", answer.capitalize()

    for first, second in (("Sea", "Fire"), ("Fire", "Sea")):
        start = (f"Meren at {first} Gate: {bring} {items['wool']} {here}! "
                 f"Meren walks to {second} Gate.")
        for update, load, destination in (
            ("No new call.", None, None),
            (f"There: {bring} {items['bag']} {here}!", "bag", second),
            (f"There: {bring} {items['wool']} {here}!", "wool", second),
            (f"There: {send} {items['bag']} {to} {gates[first]}!", "bag", first),
            (f"Later, from an unknown gate: {bring} {items['bag']} {here}!", "bag", None),
            (f"Later, from an unknown gate: {bring} {items['wool']} {here}!", "wool", None),
        ):
            goals = {"wool": first}
            if load is not None:
                goals[load] = destination
            for item, goal in goals.items():
                answer = f"{to.capitalize()} {gates[goal]}." if goal else which
                yield f"{start} {update} Destination for the {item}?", answer


def pickup_rounds():
    """At the counter, track the runner's agreement and the baker's permission."""
    words = vocabulary()
    ha, take = words["question.polar"].capitalize(), words["handling.take"]
    mi, ti = words["person.speaker"], words["person.listener"]
    yes, no = (words[key].capitalize() + "." for key in ("answer.yes", "answer.no"))
    unknown = f"{words['clause.negate'].capitalize()} {words['knowledge.answer']} {mi}."

    def ask(person, item):
        return f"{ha} {take} {person} {item}?"

    for item, key in (("bread", "food.bread"), ("bag", "container.bag"), ("blanket", "bedding.blanket")):
        yield f"Say: May I take the {item}?", ask(mi, words[key])
        yield f"Say: Will you take the {item}?", ask(ti, words[key])

    bread = words["food.bread"]
    job = f"Vela to boy: {ask(ti, bread)}"
    permission = f"Boy to baker: {ask(mi, bread)}"
    for accepted, permitted in ((yes, yes), (yes, no), (no, yes), (yes, None), (None, no)):
        lines = []
        if accepted:
            lines.append(f"{job} Boy: {accepted}")
        if permitted:
            lines.append(f"{permission} Baker: {permitted}")
        scene = " ".join(lines)
        yield scene + " Did he agree to run Vela's errand?", accepted or unknown
        yield scene + " Did the baker allow him to take the bread?", permitted or unknown


def spoken(line):
    """Compare spoken words. The learner need not type punctuation."""
    return line.strip().rstrip("?!.").casefold().split()


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--meet", action="store_true", help="track a call between two gates")
    modes.add_argument("--course", action="store_true", help="check a changed plan")
    modes.add_argument("--fork", action="store_true", help="guide someone at a fork")
    modes.add_argument("--cross", action="store_true", help="separate permission from ability")
    modes.add_argument("--witness", action="store_true", help="compare two accounts of a crossing")
    modes.add_argument("--loads", action="store_true", help="track two loads to the shore")
    modes.add_argument("--pickup", action="store_true", help="ask to take an item or ask a friend to take it")
    args = parser.parse_args()
    if args.pickup:
        print("Translate 'Say' prompts with tasur. Otherwise report only the replies you heard.")
        print("Ia = yes, Ke = no, Ke pespa mi = I don't know. Start fresh each turn.")
        turns = list(pickup_rounds())
    elif args.loads:
        print("Translate 'Say' prompts. For a destination use Do + gate or ask Kia xir?")
        print("Answer Meren about a handoff in a full sentence. Each turn starts fresh.")
        turns = list(load_rounds())
    elif args.witness:
        print("Translate 'Say' prompts. Both witnesses were asked: Did the cart get through?")
        print("Use only the named account. Ia = yes, Ke = no, Ke pespa mi = left open.")
        turns = list(witness_rounds())
    elif args.cross:
        print("Translate 'Say' prompts. Otherwise answer as keeper in a full sentence.")
        print("Check permission and ground separately. Use ke before the verb to deny.")
        turns = list(crossing_rounds())
    elif args.course:
        print("Both lanes reach the boat. Start fresh each turn.")
        print("Translate 'Say' prompts. Use future endings for turns.")
        print("Otherwise check the latest announced turn with Ha ... ti?")
        print("If no turn stands, ask Which way to the boat?")
        turns = list(course_rounds())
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
