"""Find the low note on one of two banks. Optional generated listening cues."""
import argparse
import math
from pathlib import Path
from random import shuffle
from struct import pack
from tempfile import TemporaryDirectory
import wave

from gate import spoken
from gedisi import full_question
from vocabulary import vocabulary


RATE = 16000
BEAT = RATE // 2


def phrase(low):
    """Four soft clicks. A high note on two, a lower one on three or four."""
    if low not in (3, 4):
        raise ValueError("The low note belongs on beat three or four.")
    data = bytearray()
    for beat in range(1, 5):
        frequency = {2: 660, low: 440}.get(beat)
        for i in range(BEAT):
            t = i / RATE
            sample = 0.2 * math.exp(-90 * t) * math.sin(math.tau * 1100 * t)
            if frequency and t < 0.4:
                phase = math.tau * frequency * t
                envelope = math.sin(math.pi * t / 0.4) ** 2
                sample += envelope * (0.48 * math.sin(phase) + 0.12 * math.sin(2 * phase))
            data.extend(pack("<h", round(sample * 32767)))
    return bytes(data)


def cue(path, near_low):
    """Near bank first, then one silent beat and the other bank."""
    first, second = phrase(near_low), phrase(7 - near_low)
    with wave.open(str(path), "wb") as audio:
        audio.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        audio.writeframes(first + bytes(2 * BEAT) + second)


def exchange(near_low, target, near_name, far_name):
    w = vocabulary()
    bank = w["land.bank"]
    play = w["music.play"].capitalize()
    fiddle = w["music.fiddle"]
    if near_low == target:
        side, name = w["choice.this"], near_name
    else:
        side, name = w["choice.that"], far_name
    player = (f"{play} {name} {fiddle}." if name else
              f"{w['clause.negate'].capitalize()} {w['knowledge.answer']} {w['person.speaker']}.")
    return (
        (f"{w['question.which'].capitalize()} {bank}?", f"{side.capitalize()} {bank}."),
        (full_question(w, play, w["question.who"], fiddle), player),
    )


def practice(folder=None):
    print("Find the requested low note. Answer with the bank, then a full sentence.")
    print("Use Ke pespa mi if the player is unknown. Type quit to stop.")
    rounds = [(3, 3, "Vela", "Meren"), (3, 4, "Meren", None),
              (4, 3, None, "Meren"), (4, 4, None, "Meren")]
    shuffle(rounds)
    for number, (near, target, here, there) in enumerate(rounds, 1):
        print(f"Listen for a low note on beat {target}.")
        if folder:
            path = Path(folder) / f"round-{number}.wav"
            cue(path, near)
            print(f"Open {path} · this bank first, then that bank.")
        else:
            print(f"This bank plays low on {near}. That bank plays low on {7 - near}.")
        for turn, (question, model) in enumerate(exchange(near, target, here, there)):
            if turn:
                print(f"This bank · {here or 'unknown'}   That bank · {there or 'unknown'}")
            reply = spoken(input(question + "  "))
            if reply == ["quit"]:
                return
            print("Right!" if reply == spoken(model) else model)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--listen", action="store_true", help="generate temporary WAV cues to open in your player")
    if parser.parse_args().listen:
        with TemporaryDirectory() as folder:
            practice(folder)
    else:
        practice()
