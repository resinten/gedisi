"""Audition time endings. Never strip a suffix to recover a verb."""
from collections import defaultdict
from operator import add
from pathlib import Path
from re import fullmatch
from unicodedata import normalize

from ferry_trial import SEA, final_i, r_before_t
from gedisi import DIGITS, PLACES
from vocabulary import vocabulary


ENDINGS = ("as", "or", "eth")

# One spelling per head, including predicates like xus and xolor.
# Count xer mel, xer tin and xer kal under mel, tin and kal, ke velen under velen,
# and requests for slower or partial repeats under uyus.
HEADS = set("""
xin xemar xemal xom pas kolal var xabar ijar xolor xus tir bi tal kemel mel tes moken
tibi rekam paxul pihes arul pespa sel kugil kugilen pedul pelu kimul polen
koyis lanem uyus revel mofim is kelus tasur kuran vel velen tejem mobel
taxom efin kirom pilim pim xulen talen tin kal kinil merir xetal pulum kelen lufe
""".split())

# Further trials from the hearth, sail loft, blanket and table.
EXTRAS = set("karil kajol mar xaher mimos belach".split())


def inventory():
    words = set(vocabulary().values())
    words.update(DIGITS)
    words.update(name for _, name in PLACES)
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


def drop_vowel(stem, ending):
    """Deliberately broad comparison. Even bi loses its only vowel."""
    return (stem[:-1] if stem[-1] in "aeiou" else stem) + ending


def ferry_form(stem, ending):
    """Proposed reading of a single verb head in the time trial.

    Elide a weak final simple vowel after a consonant. Keep the call
    separate after a strong vowel or vowel pair. Only final or takes -vor.
    """
    stem = normalize("NFC", stem)
    if not stem.isalpha() or ending not in ENDINGS:
        raise ValueError("Supply one head and one of as, or, eth.")
    if ending == "or" and stem.endswith("or"):
        return stem + "vor"
    return _join_call(stem, ending)


def _join_call(stem, call):
    """One pass at the boundary. Only adjacent vowels invite elision."""
    vowels = "aeiouáéíóú"
    if stem[-1] not in vowels:
        return stem + call
    weak = (stem[-1] in "aeiou" and len(stem) >= 3 and stem[-2] not in vowels
            and any(c in vowels for c in stem[:-2]))
    if not weak:
        return stem + " " + call
    return drop_vowel(stem, call) if call[0] in vowels else stem + call


def future_orders(stem):
    """Two lanes. Compare shortening *vor before or after the vowel rule.

    Both paths keep v after or. A late change never retries the vowel rule.
    """
    early = ferry_form(stem, "or")
    stem = normalize("NFC", stem)
    full = _join_call(stem, "vor")
    late = full if stem.endswith("or") else full.removesuffix("vor") + "or"
    return full, early, late


def _reduce_singer(word):
    return "k" + word[2:] if fullmatch("kr[aeiou]l", word) else word


def singer_orders(stem, ending):
    """Try losing r in a whole krVl word before or after a time call joins."""
    bare = _reduce_singer(stem)
    return bare, ferry_form(bare, ending), _reduce_singer(ferry_form(stem, ending))


def fiddle_orders(marker, stem):
    """Try losing the first r in r#kr before or after the singer reduction."""
    if marker not in ("xer", "xe") or not fullmatch("kr?[aeiou][ln]", stem):
        raise ValueError("Use xe or xer with a short k(r)Vl or k(r)Vn stem.")

    def before(word):
        return marker.removesuffix("r") if word.startswith("kr") else marker

    reduced = _reduce_singer(stem)
    return f"{before(stem)} {reduced}", f"{before(reduced)} {reduced}"


def collisions(stems, words, endings=ENDINGS, *, join=add):
    """Keep every analysis, including an existing word with no ending."""
    readings = defaultdict(list)
    for stem in sorted(stems):
        for ending in endings:
            readings[join(stem, ending)].append(f"{stem}+{ending}")
    return {word: parses for word, parses in readings.items()
            if word in words or len(parses) > 1}


def attachment(word, ending):
    """Attach a one-syllable call before or after Notebook 01's vowel loss."""
    return final_i((*word, ending)), final_i(word) + ending


def stem_trial(word):
    """Compare both scopes of final i loss before adding the time calls."""
    rows = []
    for wider in (False, True):
        stem = final_i(word, include_longer=wider)
        rows.append((stem, *(ferry_form(stem, e) for e in ENDINGS)))
    return rows


def xer_overlaps(marker):
    """Compare xer phrases with single heads in the same tense.

    Ignore word breaks, stress and intonation. Return matches for keeping r,
    dropping it before final-i loss and dropping it afterwards.
    """
    if marker not in (("xer",), ("xe", "ri")):
        raise ValueError("Try xer or xe.ri as the earlier marker.")
    stems, words = inventory()
    heads = sorted(w.removeprefix("xer ") for w in words if w.startswith("xer "))
    matches = ([], [], [])
    for ending in ("", *ENDINGS):
        def inflect(stem):
            return ferry_form(stem, ending) if ending else stem

        singles = {inflect(stem).replace(" ", "") for stem in stems}
        for head in heads:
            phrase = inflect(head)
            first, space, tail = phrase.partition(" ")
            for bucket, variant in zip(matches, r_before_t(marker, first)):
                heard = (variant + space + tail).replace(" ", "")
                if heard in singles:
                    bucket.append(("xer " + phrase, heard))
    return matches


def report():
    print("Marker    Overlaps with single heads (keep r / early loss / late loss)")
    for marker in (("xer",), ("xe", "ri")):
        print(f"{'.'.join(marker):8}", " / ".join(map(str, xer_overlaps(marker))))
    print("Stem     Bare / lose r before past / lose r after past")
    for stem in ("kral", "kril", "krul", "kran", "kal"):
        print(f"{stem:8}", " / ".join(singer_orders(stem, "as")))
    print("Phrase    Boundary first / stem first")
    for phrase in ("xer kral", "xe kral", "xer kal", "xer kril", "xer kran"):
        print(f"{phrase:10}", " / ".join(fiddle_orders(*phrase.split())))
    print("*xa.ba.ri     Bare / past / future / would")
    for label, row in zip(("Short only", "Longer too"), stem_trial(("xa", "ba", "ri"))):
        print(label, " / ".join(row))
    print("Early / late attachment", *attachment(SEA, "as"))
    print("Stem     Full call / shorten first / shorten last")
    for stem in ("tibi", "rekam", "pespa", "bi", "kulor"):
        print(f"{stem:8}", " / ".join(future_orders(stem)))
    stems, words = inventory()
    print(f"{len(stems)} trial heads, {len(stems) * len(ENDINGS)} joins")
    print("Head     Literal / landing trial (past, future, would)")
    for stem in sorted(stems):
        if stem.endswith(ENDINGS) or stem.endswith(tuple("aeiou")):
            print(f"{stem:8}", " | ".join(
                f"{stem + e} / {ferry_form(stem, e)}" for e in ENDINGS))
    for label, join in (("Literal", add), ("Drop any vowel", drop_vowel),
                        ("Landing", ferry_form)):
        print(label, "exact collisions", collisions(stems, words, join=join))
    print("Other existing lookalikes", *sorted(
        w for w in words - stems if w.isalpha() and w.endswith(ENDINGS)))


if __name__ == "__main__":
    report()
