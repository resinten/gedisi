"""Audition time endings. Never strip a suffix to recover a verb."""
from collections import defaultdict
from pathlib import Path

from ferry_trial import SEA, final_i
from vocabulary import vocabulary


ENDINGS = ("as", "or", "eth")

# One spelling per head, including predicates like xus and xolor.
# Count xer mel under mel, uyus luma under uyus, and ke velen under velen.
HEADS = set("""
xin xemar xom pas kolal var ijar xolor xus tir bi tal kemel mel tes moken
tibi rekam paxul pihes arul pespa sel kugil kugilen pedul pelu kimul polen
koyis lanem uyus revel mofim is kelus tasur kuran vel velen tejem mobel
taxom efin kirom pilim pim xulen talen
""".split())

# Further trials from the hearth, sail loft, blanket and table.
EXTRAS = set("karil tin kajol mar xaher mimos belach".split())


def inventory():
    words = set(vocabulary().values())
    actions = set()
    calls = Path(__file__).parent / "games/two-oar/calls.md"
    for line in calls.read_text(encoding="utf-8").splitlines():
        if line.startswith("| "):
            _, category, form, *_ = map(str.strip, line.split("|"))
            if category == "Action":
                actions.add(form)
            if form.isalpha() and form.islower():
                words.add(form)
    return HEADS | EXTRAS | actions, words | EXTRAS


def collisions(stems, words, endings=ENDINGS):
    """Keep every analysis, including an existing word with no ending."""
    readings = defaultdict(list)
    for stem in sorted(stems):
        for ending in endings:
            readings[stem + ending].append(f"{stem}+{ending}")
    return {word: parses for word, parses in readings.items()
            if word in words or len(parses) > 1}


def attachment(word, ending):
    """Attach a one-syllable call before or after Notebook 01's vowel loss."""
    return final_i((*word, ending)), final_i(word) + ending


def report():
    print("Early / late attachment", *attachment(SEA, "as"))
    stems, words = inventory()
    print(f"{len(stems)} trial heads, {len(stems) * len(ENDINGS)} joins")
    for stem in sorted(stems):
        if stem.endswith(ENDINGS) or stem.endswith(tuple("aeiou")):
            print(stem, *(stem + ending for ending in ENDINGS))
    print("Exact collisions", collisions(stems, words))
    print("Other existing lookalikes", *sorted(
        w for w in words - stems if w.isalpha() and w.endswith(ENDINGS)))


if __name__ == "__main__":
    report()
