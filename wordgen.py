"""Sound auditions only. Run python wordgen.py [seed] for a round of twelve."""
import random
import sys
from itertools import product

# Keep all rated and unrated forms out of future rounds.
FAVORITES = "Aelir Charen Miravel Oeren Belach Kelach Meren Vilaven Oeven Derach Milavel".split()
LESS_LIKED = ["Charan", "Chalan"]
UNRATED = ["Aemir", "Delen", "Aelin", "Oerel"]

# Hand-tuned from round two. Test the final vowel in matched pairs
# without inferring that initial ch is generally disfavored.
PATTERNS = {
    "Belach": [("be de me ve ke se", "lach rach")],
    "Meren": [("me ve ke se te", "ren len")],
    "Vilaven": [("mi li ki vi", "ra la", "vel ven")],
    "Oeven": [("oe ae", "len mel sel ver del")],
}


def sound_key(word):
    return word.lower().replace("oe", "ae")


def audition(seed=3):
    rng = random.Random(seed)
    used = {sound_key(w) for w in FAVORITES + LESS_LIKED + UNRATED}
    for onset in rng.sample(["cha", "che", "cho", "ma", "da", "va"], 2):
        consonant = rng.choice("rlv" if onset != "cha" else "vm")
        for vowel in "ea":
            end = consonant + vowel + "n"
            word = onset + end
            used.add(sound_key(word))
            yield "contrast", word.capitalize(), onset + "-" + end
    for _ in range(2):
        for anchor, patterns in PATTERNS.items():
            for pattern in patterns:
                options = list(product(*(slot.split() for slot in pattern)))
                rng.shuffle(options)
                for parts in options:
                    key = sound_key("".join(parts))
                    if key not in used:
                        used.add(key)
                        yield anchor, "".join(parts).capitalize(), "-".join(parts)
                        break
                else:
                    raise ValueError(f"Exhausted {anchor} pattern")


if __name__ == "__main__":
    for source, form, syllables in audition(int(sys.argv[1]) if len(sys.argv) > 1 else 3):
        print(f"{form:12} {syllables:14} {source}")
