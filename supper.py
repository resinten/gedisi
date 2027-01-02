"""Practice at supper, the wash bench and camp."""
from argparse import ArgumentParser
from itertools import permutations, product
from random import shuffle

from gedisi import Request, full_question
from tense_trial import ferry_form
from vocabulary import vocabulary


def rounds():
    """Yield label, handoff, cook's question and listener's answer for three people."""
    words = vocabulary()
    me, you = words["person.speaker"], words["person.listener"]
    who, give = words["question.who"], words["transfer.hand"]
    intended, to = words["relation.intended"], words["relation.recipient"]
    # The cook speaks first. When the listener replies, mi and ti change people.
    reply_as_listener = {me: you, you: me, "Brian": "Brian"}
    items = (words["table.bowl"], words["table.spoon"])
    for item, user, receiver in product(items, reply_as_listener, (you, "Brian")):
        label = f"{item.capitalize()} {intended} {user}."
        handoff = f"{give.capitalize()} {me} {item} {to} {receiver}."
        yield (label, handoff, f"{item.capitalize()} {intended} {who}?",
               f"{intended.capitalize()} {reply_as_listener[user]}.")
        yield (label, handoff, full_question(words, give, me, item, to, who),
               f"{to.capitalize()} {reply_as_listener[receiver]}.")


def basket_rounds():
    """A cord picks out one apple. Track its label separately from the basket."""
    w = vocabulary()
    who, intended = w["question.who"], w["relation.intended"]
    people = {"you": w["person.speaker"], "friend": w["person.listener"],
              "Brian": "Brian", "Vela": "Vela"}
    basket = w["container.basket"]
    # One change per crossing. The tied fruit can go to the same person,
    # a different one, or someone the carrier cannot name.
    for sender, carrier, load, share in (
        ("Brian", "you", "friend", "friend"),
        ("Brian", "you", "friend", "Vela"),
        ("Brian", "friend", "friend", "Vela"),
        ("you", "friend", "friend", "Vela"),
        ("you", "friend", "Brian", "Vela"),
        ("you", "friend", "Brian", None),
    ):
        scene = (f"Sent by {sender}. Carried by {carrier}. Basket for {load}. "
                 f"Tied apple for {share or 'unknown'}.")
        for action, person in (("motion.send", sender), ("handling.carry", carrier)):
            verb = w[action].capitalize()
            yield scene, full_question(w, verb, who, basket), f"{verb} {people[person]} {basket}."
        for item, person in ((basket, load), (w["meal.set_aside"], share)):
            question = f"{item.capitalize()} {intended} {who}?"
            if person is None:
                answer = f"{w['clause.negate'].capitalize()} {w['knowledge.answer']} {people['you']}."
            else:
                answer = f"{intended.capitalize()} {people[person]}."
            yield scene, question, answer


def wash_rounds():
    """Use English clues so the learner must choose which role the question asks for."""
    words = vocabulary()
    bowl, wash = words["table.bowl"], words["cleaning.wash"]
    who, intended = words["question.who"], words["relation.intended"]
    people = {"you": words["person.speaker"], "friend": words["person.listener"],
              "Brian": "Brian"}
    # Repeat each scene with the diner doing the washing.
    for owner, diner, helper in permutations(people):
        for washer in (helper, diner):
            scene = f"Owner = {owner}, diner = {diner}, washer = {washer}."
            yield (scene, f"{bowl.capitalize()} {who}?",
                   f"{bowl.capitalize()} {people[owner]}.")
            yield (scene, f"{bowl.capitalize()} {intended} {who}?",
                   f"{bowl.capitalize()} {intended} {people[diner]}.")
            yield (scene, full_question(words, wash, who, bowl),
                   f"{wash.capitalize()} {people[washer]} {bowl}.")


def shelf_rounds():
    """One clean bowl and one dry bowl. They can be the same bowl."""
    words = vocabulary()
    bowl, ask = words["table.bowl"], words["question.polar"].capitalize()
    yes, no = words["answer.yes"].capitalize(), words["answer.no"].capitalize()
    wash, you = words["cleaning.wash"], words["person.listener"]
    requests = {state: Request("bowl", 1, condition=state).render()
                for state in ("clean", "dry")}
    for clean, dry in product("AB", repeat=2):
        scene = f"Clean = {clean}, dry = {dry}. Pointing at A."
        for state, target in (("clean", clean), ("dry", dry)):
            verb = words["condition." + state]
            yield scene, requests[state], target
            yield scene, f"{ask} {verb} {bowl}?", yes if target == "A" else no
        yield scene, f"{ask} {wash} {you} {bowl}?", "wash"


def cloth_rounds():
    """Select a blanket, ask which if both fit, or report none."""
    words = vocabulary()
    blanket = words["bedding.blanket"]
    ask = words["question.polar"].capitalize()
    which = f"{words['question.which'].capitalize()} {blanket}?"
    none = f"{words['clause.negate'].capitalize()} {words['presence.exist']}"
    pairs = (("dry", "wet"), ("heavy", "light"))
    for first, second in pairs:
        for state in (first, second):
            request = Request("blanket", 1, condition=state).render()
            for a, b in product((first, second), repeat=2):
                if a == b:
                    answer = which if a == state else f"{none} {words['condition.' + state]} {blanket}."
                else:
                    answer = "A" if a == state else "B"
                yield f"A is {a}. B is {b}.", request, answer

    yes, no = words["answer.yes"].capitalize(), words["answer.no"].capitalize()
    weigh, you = words["measurement.weigh"], words["person.listener"]
    for moisture, weight in product(*pairs):
        scene = f"One {moisture}, {weight} blanket. Before packing."
        for state in ("wet", "heavy"):
            question = f"{ask} {words['condition.' + state]} {blanket}?"
            yield scene, question, yes if state in (moisture, weight) else no
        yield scene, f"{ask} {weigh} {you} {blanket}?", "weigh"


def choice_rounds():
    """Remember the chosen bowl, then name it from the other speaker's new position."""
    words = vocabulary()
    bowl = words["table.bowl"]
    question = f"{words['question.which'].capitalize()} {bowl}?"
    labels = [f"{words[key].capitalize()} {bowl}" for key in ("choice.this", "choice.that")]
    # Each pair lists the bowls in order from the friend's end to the learner's.
    for start, choice, people_move, bowls_move in product(
            ("AB", "BA"), (0, 1), (False, True), (False, True)):
        chosen = start[choice]
        after = start[::-1] if bowls_move else start
        learner_end = 0 if people_move else 1
        reply = labels[0] if after[learner_end] == chosen else labels[1]
        scene = f"Friend by {start[0]}, you by {start[1]}. You: {question} Friend: {labels[choice]}."
        people = "Swap places." if people_move else "Stay put."
        bowls = "Swap bowls." if bowls_move else "Leave bowls."
        yield scene, people, bowls, f"{chosen} {reply}."


def location_rounds():
    """Replay a packing job. Answer one question at the stage it belongs to."""
    words = vocabulary()
    bowl = words["table.bowl"]
    which = words["question.which"].capitalize()
    where = words["question.where"]
    choices = {"near": "choice.this", "far": "choice.that"}
    containers = {"bag": "container.bag", "basket": "container.basket"}
    places = {"at the table": ("position.at", "furniture.table"),
              "in the tent": ("position.in", "shelter.tent")}
    for choice, container, place in product(choices, containers, places):
        scene = (f"Choose the {choice} bowl. Pack it in the {container}. "
                 f"Leave the {container} {place}.")
        selected = words[choices[choice]]
        packed_in = words[containers[container]]
        relation, landmark = places[place]
        yield scene, f"{which} {bowl}?", f"{selected.capitalize()} {bowl}."
        inside = f"{words['position.in'].capitalize()} {packed_in}."
        location = f"{words[relation].capitalize()} {words[landmark]}."
        yield scene, f"{bowl.capitalize()} {where}?", inside
        yield scene, f"{packed_in.capitalize()} {where}?", location


def beside_rounds():
    """Follow a clue or give a unique one. A landmark may be shared."""
    w = vocabulary()
    beside = w["position.landmark"].capitalize()
    for item, landmarks in (
        ("plant.tree", {"water": "water.general", "bench": "furniture.bench"}),
        ("container.bag", {"tree": "plant.tree", "table": "furniture.table"}),
    ):
        question = f"{w['question.which'].capitalize()} {w[item]}?"
        first, second = landmarks
        # The bench or table stays beside one item. The other landmark
        # starts by the opposite item and may come to mark both.
        for fixed, shared in product(("A", "B"), (False, True)):
            other = "B" if fixed == "A" else "A"
            places = {first: "AB" if shared else other, second: fixed}
            clue = {key: f"{beside} {w[sense]}." for key, sense in landmarks.items()}
            scene = " ".join(f"{key.capitalize()} beside {labels}." for key, labels in places.items())
            for key, labels in places.items():
                answer = labels if len(labels) == 1 else question
                yield scene, f"{question} {clue[key]}", answer
                if len(labels) == 1:
                    yield scene, f"Point out {labels}. {question}", clue[key]


def under_rounds():
    """The container may stay when the landmark moves. It keeps its contents."""
    w = vocabulary()
    under = w["position.under"]
    this, that = w["choice.this"], w["choice.that"]
    be = w["presence.exist"]
    past = ferry_form(be, "as")
    yes, no = (w["answer." + key].capitalize() + "." for key in ("yes", "no"))
    for name, item, furniture, container, contents in (
        ("Bench", "bowl", "furniture.bench", "table.bowl", "plant.seed"),
        ("Table", "bag", "furniture.table", "container.bag", "food.bread"),
    ):
        cover, box, load = w[furniture], w[container], w[contents]
        for near in "AB":
            friend = "B" if near == "A" else "A"
            # A starts over the container. Both speakers stay by their own landmark.
            side = this if near == "A" else that
            by_a = f"{under.capitalize()} {side} {cover}."
            by_tree = f"{w['position.landmark'].capitalize()} {w['plant.tree']}."
            start = f"{name} A by the tree, B by the tent. You by {near}, friend by {friend}."
            yield start, f"{under.capitalize()} {w['question.which']} {cover}?", by_a

            for follows in (False, True):
                move = f"Put the {item} back under A." if follows else f"Leave the {item} by the tree."
                scene = f"{start} Move A to the gate. {move}"
                inside = f"{w['position.in'].capitalize()} {box}."
                yield scene, f"{load.capitalize()} {w['question.where']}?", inside
                yield scene, f"{box.capitalize()} {w['question.where']}?", by_a if follows else by_tree
                for verb, still_under in ((past, True), (be, follows)):
                    # In the friend's question, tu points to the friend's landmark.
                    question = f"{w['question.polar'].capitalize()} {verb} {box} {under} {this} {cover}?"
                    yield scene, question, yes if friend == "A" and still_under else no


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--under", action="store_true", help="track a load under a moving landmark")
    modes.add_argument("--beside", action="store_true", help="choose by a landmark")
    modes.add_argument("--basket", action="store_true", help="trace a basket and a tied apple")
    modes.add_argument("--wash", action="store_true", help="practice with borrowed bowls")
    modes.add_argument("--shelf", action="store_true", help="select, check or wash a bowl")
    modes.add_argument("--which", action="store_true", help="follow a choice across the table")
    modes.add_argument("--where", action="store_true", help="choose a bowl and trace its location")
    modes.add_argument("--cloth", action="store_true", help="choose a blanket or check its weight")
    args = parser.parse_args()
    if args.under:
        print("Start each turn with seeds in a bowl under bench A or bread in a bag under table A.")
        print("You and your friend stay by your own furniture. Your friend asks.")
        print("Use In + container, Mivu + tu/rol + furniture, Tura miji, Ia or Ke.")
        print("Bi as asks about the start. Bi asks about now.")
        turns = list(under_rounds())
    elif args.beside:
        print("miji = tree, mer = water, mewir = bench, mahar = bag, pasal = table.")
        print("AB means both. Answer A or B. If both fit, ask Kia + noun again.")
        print("For 'Point out', give Tura + the landmark that picks out just that one.")
        turns = list(beside_rounds())
    elif args.basket:
        print("Your friend asks about the crossing. You = mi, friend = ti.")
        print("For actions, drop Ha and replace ko with a person. For labels, use Do + person.")
        print("Use Ke pespa mi when the name is unknown.")
        turns = list(basket_rounds())
    elif args.cloth:
        print("For a request, choose A or B. If both fit, ask which blanket. If neither fits,")
        print("say Ke bi + condition + mimon. For a check, answer Ia or Ke, or type weigh for the job.")
        turns = list(cloth_rounds())
    elif args.where:
        print("Answer which while choosing, and where after packing.")
        print("Give two words. Name the container for the bowl and the landmark for the container.")
        turns = list(location_rounds())
    elif args.which:
        print("A and B label bowls. Remember your friend's choice through both moves.")
        print("Give its letter and name it from your new position, e.g. A Tu penel or B Rol penel.")
        turns = list(choice_rounds())
    elif args.shelf:
        print("Only the named bowl has each quality. Your friend points at A.")
        print("Choose A or B, answer Ia or Ke, or type wash if asked to do the job.")
        turns = list(shelf_rounds())
    elif args.wash:
        print("Your friend asks. You = mi, friend = ti, Brian = Brian.")
        print("Answer in full. Drop Ha if present and replace ko with the right person.")
        turns = list(wash_rounds())
    else:
        print("The cook speaks to you. Brian is the third person.")
        print("Answer the last question with Do mi, Do ti or Do Brian.")
        turns = list(rounds())
    shuffle(turns)
    score = 0
    for *prompt, answer in turns:
        guess = input(" ".join(prompt) + "  ")
        reply = guess.strip().rstrip(".?").casefold().split()
        if reply == answer.rstrip(".?").casefold().split():
            print("Right!")
            score += 1
        else:
            print(answer)
    print(f"{score} of {len(turns)} correct.")
