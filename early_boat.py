"""Notebook 40. Say the plan, then retell the trip against different cues."""
from random import choice, shuffle

from gate import spoken
from vocabulary import vocabulary


def rounds(order):
    """Each group is one beat. Events in the same group happen together."""
    w = vocabulary()
    cues = {
        "bell": w["time.bell"],
        "departure": f"{w['motion.leave']} {w['vessel.boat']}",
        "dusk": w["time.dusk"],
    }
    me = w["person.speaker"]
    events = {
        "cloak": f"{w['motion.return_item'].capitalize()} {me} {w['clothing.cloak']}",
        "arrival": f"{w['motion.arrive'].capitalize()} {me}",
    }
    beats = {event: i for i, group in enumerate(order) for event in group}
    if set(beats) != cues.keys() | events.keys() or len(beats) != sum(map(len, order)):
        raise ValueError("Place each cue and action exactly once.")

    yield "Plan. Promise to bring the cloak back at dusk.", (
        f"{events['cloak']} {w['time.at']} {cues['dusk']}."
    )
    for action, start in events.items():
        for cue, phrase in cues.items():
            delta = beats[action] - beats[cue]
            relation = "time.at"
            if delta < 0:
                relation = "time.before"
            elif delta > 0:
                relation = "time.after"
            yield f"Report {action} relative to {cue}.", f"{start} {w[relation]} {phrase}."


def practice():
    order = [("bell",), ("departure",), ("dusk",)]
    shuffle(order)
    # Drop the cloak at the stall, then walk to the gate.
    order[1] += ("arrival",)
    if choice((True, False)):
        order[0] += ("cloak",)
    else:
        order.insert(1, ("cloak",))
    print("Add a time to Talen mi teras (cloak) or Moken mi (arrival).")
    print("You brought the cloak back to the stall, then walked to the gate.")
    print("Bell = supper bell. Departure = the boat leaves. Type quit to stop.")
    print("Earlier to later. A plus means the same beat.")
    print(" / ".join(" + ".join(group) for group in order))
    for prompt, answer in rounds(order):
        reply = spoken(input(prompt + "  "))
        if reply == ["quit"]:
            return
        print("Right!" if reply == spoken(answer) else answer)


if __name__ == "__main__":
    practice()
