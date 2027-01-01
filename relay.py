"""Notebook 27. Carry a message to the boat and bring back the buyer's words."""
from random import choice, shuffle

from gate import spoken
from vocabulary import vocabulary


ENCOUNTERS = ("away", "silent", "heard", "matched", "mistaken", "corrected")


def relay_rounds(item: str, gate: str, encounter: str):
    """One trip in speaking order. Only the buyer can supply a gate on the way back."""
    words = vocabulary()
    cargo = words[{"wool": "material.wool", "bag": "container.bag"}[item]]
    xir = words["waypoint.gate"]
    at = words["position.at"]
    names = {key: f"{words[sense].capitalize()} {xir.capitalize()}"
             for key, sense in (("Sea", "water.sea"), ("Fire", "hearth.fire"))}
    other = "Fire" if gate == "Sea" else "Sea"
    message = f"{words['presence.exist'].capitalize()} {cargo} {at} {names[gate]}."
    ha = words["question.polar"].capitalize()
    tell, reply = words["speech.inform"], words["speech.reply"]
    mi, ti = words["person.speaker"], words["person.listener"]
    request = f"{ha} {tell} {ti} Brian?"
    which = f"{words['question.which'].capitalize()} {xir}?"
    unknown = f"{words['clause.negate'].capitalize()} {words['knowledge.answer']} {mi}."

    def report(verb, subject, happened):
        prefix = "" if happened else words["clause.negate"] + " "
        return f"{(prefix + verb).capitalize()} {subject}."

    if encounter not in ENCOUNTERS:
        raise ValueError("Choose a landing encounter.")
    job = f"Market. The {item} is at {gate} Gate. {request} Accept."
    yield job, words["answer.yes"].capitalize() + "."

    told = encounter != "away"
    answered = told and encounter != "silent"
    echo = None
    if told:
        yield "Boat. Tell Brian where the goods are.", message
        if answered:
            heard = f"{words['hearing.report'].capitalize()} {mi} {words['speech.account']}."
            yield f'Brian: "{heard}" Check which gate.', which
            if encounter in ("mistaken", "corrected"):
                echo = f"{at.capitalize()} {names[other]}."
                yield f'Brian: "{echo}" Repeat the full message.', message
            if encounter in ("matched", "corrected"):
                echo = f"{at.capitalize()} {names[gate]}."

    ending = {
        "away": "Brian has already left.",
        "silent": "Brian gives no answer.",
        "heard": "The ferry bell drowns out the name.",
        "matched": f'Brian: "{echo}"',
        "mistaken": "No further reply.",
        "corrected": f'Brian calls back: "{echo}"',
    }[encounter]
    yield f"{ending} Back at market. {request}", report(tell, f"{mi} Brian", told)
    if told:
        yield f"{ha} {reply} Brian?", report(reply, "Brian", answered)
    if answered:
        yield "Which gate did Brian last name?", echo or unknown


if __name__ == "__main__":
    print("Take each job with Ia. Use full sentences at the boat and on your return.")
    print("Quote Brian's last gate with In. If you missed it, say Ke pespa mi.")
    encounters = list(ENCOUNTERS)
    shuffle(encounters)
    score = total = 0
    for number, encounter in enumerate(encounters, 1):
        print(f"\nTrip {number}")
        trip = relay_rounds(choice(["wool", "bag"]), choice(["Sea", "Fire"]), encounter)
        for prompt, answer in trip:
            total += 1
            if spoken(input(prompt + "  ")) == spoken(answer):
                score += 1
                print("Right!")
            else:
                print(answer)
    print(f"{score} of {total} correct.")
