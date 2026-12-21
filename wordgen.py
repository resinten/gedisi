"""Sound auditions only. Run python wordgen.py [seed] for a round of twelve."""
import random
import sys
from itertools import product

# Each tuple is a sequence of syllables. Two slots let us audition
# Belach-like forms against a change of ending in the same round.
PATTERNS = {
    "Belach": [("be de me ve ke", "lach rach nach"),
               ("be de me ve ke", "lan lar len ren")],
    "Charen": [("cha che cho", "ren ran lan vel")],
    "Miravel": [("mi li ki vi", "ra la", "vel ven mel")],
    "Aelir": [("ae", "lir mir vin ril lin")],
    "Oeren": [("oe", "ren rel lan ven")],
}


def sound_key(word):
    return word.lower().replace("oe", "ae")


def audition(seed=3):
    rng = random.Random(seed)
    used = {sound_key(w) for w in PATTERNS}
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
