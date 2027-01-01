"""Notebook 32. Face the screen away from the listener and read on the taps."""
from random import choice
from time import sleep

from gate import spoken
from gedisi import Request, spell
from vocabulary import vocabulary


def beats(count, spaced=False):
    """The same bread order takes one or two four-beat cycles."""
    if count not in (2, 3):
        raise ValueError("Practise with two or three loaves.")
    verb, who, number, item = Request("loaf", count).render().split()
    if spaced:
        return verb, who, "", "", number, item, "", ""
    return f"{verb} {who}", f"{number} {item}", "", ""


def play(count, interval, spaced=False):
    cues = ("Left", "Right", "Touch", "Pull")
    for i, words in enumerate(beats(count, spaced)):
        print(f"{cues[i % 4]:6} {words}", flush=True)
        sleep(interval)


def practice(count):
    words = vocabulary()
    bread = words["food.bread"]
    interval = 0.75
    print("Read aloud on Left and Right. Keep Touch and Pull silent.")
    print("Try Uyus! / Uyus luma! / Luma! / Kir puror? / Mir puror? / quit")
    play(count, interval)
    while True:
        reply = spoken(input("Listener > "))
        if reply == ["quit"]:
            return
        if reply == words["game.slower"].split():
            interval = 1.0
            print("The players ease the beat. Try the order over their new taps.")
            play(count, interval)
        elif reply == words["speech.repeat"].split():
            play(count, interval)
        elif reply == words["speech.slow_repeat"].split():
            play(count, interval, spaced=True)
        elif reply in ([spell(2), bread], [spell(3), bread]):
            if reply[0] == spell(count):
                print(words["answer.yes"].capitalize() + ".")
                return
            print(words["answer.no"].capitalize() + ".")
            play(count, interval)
        elif reply == [words["hearing.call"], words["person.speaker"]]:
            print("Ha mofim ti?  Do you understand?")
        elif reply == [words["clause.negate"], words["comprehension.understand"],
                       words["person.speaker"]]:
            print("Try Uyus luma! for a slower repeat.")
        else:
            print("Check the count aloud. Kir puror? or Mir puror?")


if __name__ == "__main__":
    practice(choice((2, 3)))
