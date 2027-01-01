"""Sound auditions only. Run python wordgen.py [seed] for twelve originals and four sound pairs."""
import random
import sys
from unicodedata import normalize
from itertools import product

# Keep all rated and unrated forms out of future rounds.
FAVORITES = "Aelir Charen Miravel Oeren Belach Kelach Meren Vilaven Oeven Derach Milavel".split()
LESS_LIKED = ["Charan", "Chalan"]
UNRATED = ["Aemir", "Delen", "Aelin", "Oerel"]

ACCEPTED = (
    "Cheven Chevan Daren Melach Seren Liraven Aelen Berach Teren Kiravel Oemel "
    "Beran Moran Kiran Malen Chalir Tavan Kaman Basan Xavan Canach Davach "
    "Merel Oelor Beleren"
).split()
ACCEPTED += "Teumel Veuver Serach Veren Vilavel Melen Thyvél".split()
LESS_LIKED += ["Daran", "Daron", "Silin", "Thivel"]
PENDING = "Koron Barach Malach Saravel Calaven Taran Valan".split()
RESERVED = ["Leu", "Leuven", "Renzo", "Pama"]
REVIEWED = FAVORITES + LESS_LIKED + UNRATED + ACCEPTED + PENDING + RESERVED

# Hand-tuned from round two. Test the final vowel in matched pairs
# without inferring that initial ch is generally disfavored.
PATTERNS = {
    "Belach": [("be de me ve ke se", "lach rach")],
    "Meren": [("me ve ke se te", "ren len")],
    "Vilaven": [("mi li ki vi", "ra la", "vel ven")],
    "eu": [("eu meu seu teu veu", "len mel sel ver del")],
}


def sound_key(word):
    return normalize("NFC", word.lower()).replace("oe", "ae")


def audition(seed=3):
    rng = random.Random(seed)
    used = {sound_key(w) for w in REVIEWED}
    pairs = []
    for onset, consonant in product(["cha", "che", "cho", "ma", "da", "va"], "rlvm"):
        pair = [(onset, consonant + v + "n") for v in "ea"]
        if all(sound_key(a + b) not in used for a, b in pair):
            pairs.append(pair)
    # Keep one vowel contrast and isolate f vs th in the other pair.
    # Each onset stays in its syllable, including the two-letter th.
    onsets = []
    for vowel, tail in product(("e", "ae", "i", "o"), ("len", "ren", "ven", "lach", "vel")):
        pair = [(sound + vowel, tail) for sound in ("f", "th")]
        if all(sound_key(a + b) not in used for a, b in pair):
            onsets.append(pair)
    for label, pair in [("contrast", rng.choice(pairs)), ("f/th", rng.choice(onsets))]:
        for a, b in pair:
            used.add(sound_key(a + b))
            yield label, (a + b).capitalize(), a + "-" + b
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


def sound_pairs(seed=3):
    """Notebook 36. Add one r or voice one consonant at a time."""
    rng = random.Random(seed)
    used = {sound_key(w) for w in REVIEWED}
    used.update(sound_key(w) for _, w, _ in audition(seed))
    for plain, marked in (("b", "br"), ("t", "tr"), ("s", "z"), ("x", "j")):
        if marked.endswith("r"):
            # Keep the onset intact. Avoid the disliked ra sequence.
            frames = ["{}" + v + "-" + tail for v, tail in product(
                ("e", "i", "o", "eu"), ("len", "ven", "lach", "mel"))]
        else:
            frames = [head + "-{}" + tail for head, tail in product(
                ("ae", "me", "vi", "oe", "en", "an"), ("el", "ir", "en", "o"))]
        rng.shuffle(frames)
        for frame in frames:
            pair = [frame.format(c) for c in (plain, marked)]
            forms = [parts.replace("-", "").capitalize() for parts in pair]
            if not used.intersection(map(sound_key, forms)):
                used.update(map(sound_key, forms))
                for form, parts in zip(forms, pair):
                    yield f"{plain}/{marked}", form, parts
                break
        else:
            raise ValueError(f"Exhausted {plain}/{marked} contrast")


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    for source, form, syllables in (*audition(seed), *sound_pairs(seed)):
        print(f"{form:12} {syllables:14} {source}")
