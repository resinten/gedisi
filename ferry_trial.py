"""Compare proposed sound histories. Syllable tuples represent one word each.
Stress defaults to the first syllable. No modern text is rewritten.
"""

from re import fullmatch
from unicodedata import normalize

SEA = ("li", "ri")
FIRE = ("ma", "li")


def stress_index(word: tuple[str, ...]) -> int:
    """Zero-based stress in supplied syllables. Accept either Unicode spelling."""
    if not word or not all(word):
        raise ValueError("Supply nonempty syllables.")
    marked = [i for i, part in enumerate(word)
              for char in normalize("NFD", part) if char == "\u0301"]
    if len(marked) > 1:
        raise ValueError("Mark at most one stressed vowel.")
    return marked[0] if marked else 0


def final_i(word: tuple[str, ...], *, include_longer: bool = False) -> str:
    """Notebook 01. Notebook 17 optionally removes the two-syllable upper bound."""
    stress = stress_index(word)
    surface = normalize("NFC", "".join(word))
    eligible = len(word) == 2 or (include_longer and len(word) > 2)
    if eligible and stress == 0 and word[-1].endswith(("li", "ri")):
        return surface[:-1]
    return surface


def knot_trial(word: tuple[str, ...], *, base: str | None = None) -> tuple[str, str, str]:
    """Compare wide loss, retention after a + liquid, and later noun formation.

    Supply a base only to try a newly formed noun. Never guess from spelling.
    Only a simple a in the preceding syllable shelters the vowel in column two.
    """
    wide = final_i(word, include_longer=True)
    full = normalize("NFC", "".join(word))
    if base is not None and (not base or normalize("NFC", base) + "i" != full):
        raise ValueError("Supply the base of this noun before final i.")
    previous = normalize("NFD", word[-2]).replace("\u0301", "") if len(word) > 1 else ""
    after_a = full if fullmatch("[bcdfghjklmnprstvwxz]*a", previous) else wide
    late = full if base is not None else wide
    return wide, after_a, late


def final_si(word: tuple[str, ...]) -> tuple[str, str, str]:
    """Notebook 30. Keep i, drop it in final si, or only after plain o/u.

    Like the wider li/ri trial, require initial stress and at least two
    syllables. Test si alone so the earlier rule stays independently usable.
    """
    stress = stress_index(word)
    full = normalize("NFC", "".join(word))
    if stress or len(word) < 2 or word[-1] != "si":
        return (full,) * 3
    previous = normalize("NFD", word[-2]).replace("\u0301", "")
    rounded = previous.endswith(("o", "u")) and not previous.endswith("eu")
    return full, full[:-1], full[:-1] if rounded else full


def landing_i(word: tuple[str, ...], *, citation_i: bool = False) -> tuple[str, str, str]:
    """Notebook 40. Keep i, lose it after n/s in a weak third syllable,
    or remove only an explicitly supplied citation ending.
    """
    stress = stress_index(word)
    full = normalize("NFC", "".join(word))
    if citation_i and not full.endswith("i"):
        raise ValueError("Mark a citation i only on a word ending in plain i.")
    weak = len(word) == 3 and stress == 0 and word[-1] in ("ni", "si")
    return full, full[:-1] if weak else full, full[:-1] if citation_i else full


def glide_trial(word: tuple[str, ...]) -> tuple[str, str, str]:
    """Notebook 31. Try inserting a glide at an explicit syllable break.

    Test two syllables with simple adjacent vowels. Keep existing glides,
    vowel pairs within syllables and longer words outside the trial.
    """
    stress_index(word)
    full = normalize("NFC", "".join(word))
    plain = [normalize("NFD", part).replace("\u0301", "") for part in word]
    consonants = "[bcdfghjklmnprstvwxz]*"
    if (len(word) != 2 or not fullmatch(consonants + "[aeiou]", plain[0])
            or not fullmatch("[aeiou]" + consonants, plain[1])):
        return (full,) * 3
    left, right = (normalize("NFC", part) for part in word)
    glide = "w" if plain[0][-1] in "ou" else "y"
    return full, left + "y" + right, left + glide + right


def voicing_trial(word: tuple[str, ...]) -> tuple[str, str, str]:
    """Notebook 36. Voice s/x between vowels, then try allowing n on the left."""
    stress_index(word)
    parts = tuple(normalize("NFC", part) for part in word)
    full = "".join(parts)
    if len(parts) != 2:
        return (full,) * 3
    left, right = parts
    plain = normalize("NFD", right).replace("\u0301", "")
    if not fullmatch("[sx][aeiou].*", plain):
        return (full,) * 3
    end = normalize("NFD", left).replace("\u0301", "")
    voiced = left + {"s": "z", "x": "j"}[right[0]] + right[1:]
    narrow = voiced if end.endswith(tuple("aeiou")) else full
    return full, narrow, voiced if end.endswith("n") else narrow


def tree_orders(word: tuple[str, str], *, collective: bool = False) -> tuple[str, str, str]:
    """Trial x > j between two i vowels before or after replacing i with as.

    Compare with voicing between any vowels. Joining is explicit and confined
    to this comparison. Never parse a final as as an ending.
    """
    consonant = "[bcdfghjklmnprstvwxz]"
    if (len(word) != 2 or not fullmatch(consonant + "?[aeiou]", word[0])
            or not fullmatch("[xj][aeiou]" + consonant + "?", word[1])):
        raise ValueError("Use two plain syllables like mi.xi or i.xin.")
    left, right = word
    if collective and right not in ("xi", "ji"):
        raise ValueError("Try the collective only after final xi or ji.")

    def voice(syllable):
        if left.endswith("i") and syllable.startswith("xi"):
            return "j" + syllable[1:]
        return syllable

    def join(syllable):
        return syllable[0] + "as" if collective else syllable

    broad = voicing_trial((left, join(right)))[1]
    return left + join(voice(right)), left + voice(join(right)), broad


def voicing_options(word: tuple[str, ...], *, quick: bool = False,
                    voicing_accent: bool = False) -> tuple[str, ...]:
    """Notebook 37. Possible readings, with the usual form always first.

    Try a recent change spreading word by word. Only the word for table has picked
    it up so far. Either pace or accent can license the extra reading.
    """
    usual, between_vowels, _ = voicing_trial(word)
    if (quick or voicing_accent) and word == ("pa", "sal"):
        return usual, between_vowels
    return (usual,)


def needle_orders(word: tuple[str, ...]) -> tuple[str, str, str]:
    """Notebook 38. Simplify initial kl to k, then try losing final r
    after simple u before or after the two-syllable final i trial.
    """
    stress_index(word)
    first = normalize("NFC", word[0])
    if first.startswith("kl"):
        first = "k" + first[2:]
    reduced = (first,) + word[1:]
    base = final_i(reduced)

    def drop_r(form: str) -> str:
        plain = normalize("NFD", form).replace("\u0301", "")
        if plain.endswith("ur") and not plain.endswith("eur"):
            return form[:-1]
        return form

    # If early loss applies, the new final u is outside the i rule.
    before = normalize("NFC", "".join(reduced))
    early = drop_r(before) if before.endswith("r") else base
    return base, early, drop_r(base)


def front_vowel_loss(word: tuple[str, ...]) -> str:
    """Notebook 23. Restrict the original two-syllable trial to simple e or i."""
    candidate = final_i(word)
    first = normalize("NFD", word[0])
    vowels = "".join(char for char in first if char in "aeiou")
    if vowels in ("e", "i"):
        return candidate
    return normalize("NFC", "".join(word))


def route_orders(word: tuple[str, ...]) -> tuple[str, str, str]:
    """Notebook 24. Compare restricted loss alone with raising before or after loss."""
    loss_only = front_vowel_loss(word)
    if len(word) != 2 or stress_index(word) != 0 or word[-1] not in ("le", "re"):
        return (loss_only,) * 3
    raised = (word[0], word[1][0] + "i")
    # An original -e survives loss, so late raising gets the unchanged final syllable.
    return loss_only, front_vowel_loss(raised), loss_only[:-1] + "i"


def n_before_ni(word: tuple[str, ...], pronoun: str) -> tuple[str, str, str]:
    """Notebook 35. Shorten n+n before or after the raising-first path of 24.

    Keep the pronoun intact, assigning the surviving n to ni. Compare
    only stems with a vowel in the last syllable and the three field pronouns.
    """
    if pronoun not in ("mi", "ti", "ni"):
        raise ValueError("Use mi, ti or ni.")
    stress_index(word)
    word = tuple(normalize("NFC", part) for part in word)
    if not any(v in "aeiouy" for v in normalize("NFD", word[-1])):
        raise ValueError("Supply a vowel in the final syllable.")
    kept = route_orders(word)[1]
    early = late = kept
    if pronoun == "ni" and word[-1].endswith("n"):
        early = route_orders(word[:-1] + (word[-1][:-1],))[1]
        late = kept.removesuffix("n")
    return tuple(form + " " + pronoun for form in (kept, early, late))


def or_orders(stem: tuple[str, ...], ending: str = "") -> tuple[str, str, str]:
    """Notebook 34. Remove a supplied citation vowel, raising final or before or after.

    The dot division is for the stem alone. An ending shields its final r
    until removed. Never guess from the spelling whether a vowel is an ending.
    """
    if ending not in ("", "a", "e", "i", "o"):
        raise ValueError("Use a bare stem or mark one citation vowel: a, e, i or o.")
    stress = stress_index(stem)
    base = normalize("NFC", "".join(stem))
    if len(stem) != 2 or stress != 0 or not fullmatch("[bcdfghjklmnprstvwxz]*or", stem[-1]):
        return base, base, base
    raised = base[:-2] + "ur"
    return base, base if ending else raised, raised


def medial_i(word: tuple[str, ...]) -> tuple[str, str, str]:
    """Notebook 26. Keep i, drop it between s and p/t/k, or only with s first.

    Compare syllables 2 and 3 after initial stress. The middle syllable must
    be exactly Ci. Match a single consonant before the next vowel, excluding th.
    """
    original = normalize("NFC", "".join(word))
    unchanged = (original,) * 3
    if stress_index(word) != 0 or len(word) < 3:
        return unchanged
    middle, following = word[1:3]
    if len(following) < 2 or following[1] not in "aeiouy":
        return unchanged
    if following[1] == "y" and (len(following) == 2 or following[2] in "aeiou"):
        return unchanged  # Before a vowel, y is a glide.
    forward = middle == "si" and following[0] in "ptk"
    reverse = middle in ("pi", "ti", "ki") and following[0] == "s"
    if not (forward or reverse):
        return unchanged
    short = normalize("NFC", word[0] + middle[0] + "".join(word[2:]))
    return original, short, short if forward else original


def p_orders(word: tuple[str, ...]) -> tuple[str, str, str]:
    """Notebook 32. Try p > f before or after Notebook 26's s-first loss.

    Test just the onset of the last syllable of a two- or three-syllable
    word. Require one simple vowel on either side of p.
    """
    word = tuple(normalize("NFC", part) for part in word)
    base = medial_i(word)[2]
    if len(word) not in (2, 3):
        return (base,) * 3
    left, right = (normalize("NFD", part).replace("\u0301", "") for part in word[-2:])
    consonants = "[bcdfghjklmnprstvwxz]*"
    if not (fullmatch(consonants + "[aeiou]", left) and fullmatch("p[aeiou]" + consonants, right)):
        return (base,) * 3
    weakened = word[:-1] + ("f" + word[-1][1:],)
    early = medial_i(weakened)[2]
    # Any loss in these inputs removes the vowel immediately before p.
    late = base if base != "".join(word) else "".join(weakened)
    return base, early, late


def xer_boundary(verb: tuple[str, ...]) -> tuple[str, str]:
    """Notebook 27. Compare loss in an independent verb with loss after joining xer."""
    def reduce(group):
        # Both rules inspect the original syllables. Their length ranges do not overlap.
        return front_vowel_loss(group) if len(group) == 2 else medial_i(group)[2]

    return "xer " + reduce(verb), reduce(("xer",) + verb)


def r_before_t(word: tuple[str, ...], following: str) -> tuple[str, str, str]:
    """Notebook 28. Keep final r, or drop it before plain t before/after i loss."""
    if not following or any(char.isspace() for char in following):
        raise ValueError("Supply one following word.")
    kept = front_vowel_loss(word)
    plain_t = following.startswith("t") and not following.startswith("th")
    # An original final r excludes final i loss. An exposed r is only visible late.
    early = kept[:-1] if plain_t and word[-1].endswith("r") else kept
    late = kept.removesuffix("r") if plain_t else kept
    return tuple(form + " " + following for form in (kept, early, late))


def song_calls(marker: str, verb: str, pronoun: str) -> tuple[str, str, str, str]:
    """Try neither reduction, r loss, n shortening, then both.

    One-syllable inputs only. Compare segments, ignoring sentence melody.
    These are sound probes, not a check on which invitations make sense.
    """
    if marker not in ("xe", "xer") or verb not in ("tin", "mel"):
        raise ValueError("Use xe or xer with the trial heads tin or mel.")
    _, _, reduced = r_before_t((marker,), verb)
    short_marker, _ = reduced.split()
    intact, _, shortened = n_before_ni((verb,), pronoun)
    return tuple(first + " " + rest
                 for rest in (intact, shortened)
                 for first in (marker, short_marker))


def owner_boundary(noun: tuple[str, ...], owner: str) -> tuple[str, str]:
    """Notebook 18. Compare independent and joined stress groups under wider loss."""
    if owner not in ("mi", "ti"):
        raise ValueError("Use mi or ti in the owner trial.")
    separate = final_i(noun, include_longer=True) + " " + owner
    return separate, final_i(noun + (owner,), include_longer=True)


def compare():
    """Keep the unchanged short-root account separate from both rule orders."""
    return {
        "compound first": final_i(SEA + FIRE),
        "loss first": final_i(SEA) + final_i(FIRE),
        "short roots": "lir" + "mali",
    }


def ending_orders():
    """Notebooks 06, 08, 13 and 15. Supply syllables both before and after suffixation."""
    trials = [
        (("tal",), "i", ("ta", "li")),
        (("mel",), "i", ("me", "li")),
        (("xer",), "i", ("xe", "ri")),
        (("tal",), "en", ("ta", "len")),
        (("mar",), "i", ("ma", "ri")),
        (("pas",), "i", ("pa", "si")),
        (("me", "wir"), "i", ("me", "wi", "ri")),
        (("ke", "wir"), "i", ("ke", "wi", "ri")),
        (("ka", "jol"), "i", ("ka", "jo", "li")),
    ]
    return {
        "".join(stem) + "+" + ending: (final_i(joined), final_i(stem) + ending)
        for stem, ending, joined in trials
    }


def _copy_vowel(stem: str, cluster: str) -> str:
    if (not stem.startswith(cluster) or len(stem) < 3 or stem[2] not in "aeiou"
            or stem[2:4] in ("ae", "oe", "ia", "ie", "eu")):
        raise ValueError(f"Supply a trial stem beginning with {cluster} and a simple vowel.")
    return stem[0] + stem[2] + stem[1:]


def initial_kl(stem: str) -> tuple[str, str]:
    """Notebook 12. Compare loss of k with copying a single vowel into the cluster."""
    return stem[1:], _copy_vowel(stem, "kl")


def kl_repairs(stem: str) -> tuple[str, str, str]:
    """Notebook 33. Compare the two earlier repairs with fixed e insertion."""
    reduced, copied = initial_kl(stem)
    return reduced, copied, "ke" + stem[1:]


def bench_orders(stem: str) -> tuple[str, str, str, str]:
    """Try reducing repeated lV sequences around the initial kl vowel copy.

    Compare copy alone, dropping the first lV before or after copying,
    and dropping the second lV after copying. Use simple vowels only.
    """
    if not fullmatch(r"kl[aeiou](?:l[aeiou])?[bcdfghjklmnprstvwxz]", stem):
        raise ValueError("Use a klVC or klVlVC trial stem.")

    def reduce_pair(word, *, keep_first=False):
        pair = fullmatch(r"(k[aeiou]?)(l[aeiou])(l[aeiou])(.)", word)
        if not pair:
            return word
        return pair[1] + (pair[2] if keep_first else pair[3]) + pair[4]

    copied = initial_kl(stem)[1]
    early = initial_kl(reduce_pair(stem))[1]
    return copied, early, reduce_pair(copied), reduce_pair(copied, keep_first=True)


def _separate_liquids(word: str, *, any_onset: bool = False) -> str:
    onset = "[bcdfghjklmnprstvwxz]" if any_onset else "k"
    if fullmatch(onset + r"[aeiou]l[aeiou]l", word):
        return word[:2] + "n" + word[3:]
    return word


def grove_orders(stem: str) -> tuple[str, str]:
    """Try l > n between vowels before a final l, on either side of copying.

    Compare short klVC inputs with already expanded kVlVC controls.
    Both rules get one pass. Never rewrite a modern word in the lexicon.
    """
    if not fullmatch(r"k[aeiou]?l[aeiou][bcdfghjklmnprstvwxz]", stem):
        raise ValueError("Use a plain klVC or kVlVC stem.")

    def expand(word):
        return initial_kl(word)[1] if word.startswith("kl") else word

    return expand(_separate_liquids(stem)), _separate_liquids(expand(stem))


def bowl_trial(stem: str) -> tuple[str, str, str]:
    """Compare changing l only after copying, in k-initial words, or after any onset."""
    if not fullmatch(r"kl[aeiou]l|[bcdfghjklmnprstvwxz][aeiou][ln][aeiou]l", stem):
        raise ValueError("Use klVl, CVlVl or CVnVl with simple vowels.")
    copied = stem.startswith("kl")
    word = initial_kl(stem)[1] if copied else stem
    narrow = _separate_liquids(word)
    return narrow if copied else word, narrow, _separate_liquids(word, any_onset=True)


def _initial_r(stem: str, cluster: str) -> tuple[str, str, str]:
    expanded = _copy_vowel(stem, cluster)
    return stem[1:], stem[0] + stem[2:], expanded


def initial_kr(stem: str) -> tuple[str, str, str]:
    """Notebook 22. Compare losing either consonant with copying the following vowel."""
    return _initial_r(stem, "kr")


def supper_orders(word: tuple[str, ...]) -> tuple[str, str, str]:
    """Compare loss of r in a weak second syllable ending in simple -ir
    before or after the original two-syllable final-i rule.
    """
    kept = final_i(word)
    if (len(word) != 2 or stress_index(word) != 0
            or not fullmatch("[bcdfghjklmnprstvwxz]*ir", word[-1])):
        return (kept,) * 3
    early = final_i((word[0], word[1][:-1]))
    return kept, early, kept[:-1]


def share_orders(stem: str) -> tuple[str, str, str]:
    """Try raising final -es to -is and losing s after i in either order.

    Restrict the trial to the comparison stems so e and i are simple vowels.
    """
    if stem not in ("mes", "mis", "tes", "pihes", "is", "kos", "gedisi"):
        raise ValueError("Use a stem from the peg trial.")

    def raise_e(word):
        return word[:-2] + "is" if word.endswith("es") else word

    def lose_s(word):
        return word[:-1] if word.endswith("is") else word

    raised = raise_e(stem)
    return raised, raise_e(lose_s(stem)), lose_s(raised)


def negative_orders(word: tuple[str, ...]) -> tuple[str, str, str]:
    """Keep ke, or merge ke#ke before or after inserting e into initial kl.

    Supply the syllables of the following word. Ignore pauses and pitch.
    """
    stress_index(word)
    if any(not part.isalpha() for part in word):
        raise ValueError("Supply a single word divided into syllables.")
    repaired = word
    if word[0].startswith("kl"):
        expanded = kl_repairs(word[0])[2]
        repaired = (expanded[:2], expanded[2:], *word[1:])

    form = "".join(repaired)
    kept = "ke" + form
    early = form if word[0] == "ke" else kept
    late = form if repaired[0] == "ke" else kept
    return kept, early, late


def ha_trial(verb: str) -> tuple[str, str, str, str]:
    """Compare h loss and contraction across ha + verb, ignoring pitch."""
    if verb not in ("arul", "ijar", "var"):
        raise ValueError("Use arul, ijar or var for the marker trial.")
    joined = "ha" + verb
    merged = "ha" + verb.removeprefix("a")
    return joined, joined[1:], merged, merged[1:]


def seed_orders(left: str, seed: str) -> tuple[str, str, str]:
    """Compare no r shortening with shortening before or after initial k loss.

    Return segments only. Include mi to check what a clipped order could sound like.
    """
    if left not in ("aen", "kir", "mir", "mi") or seed not in ("krim", "rim"):
        raise ValueError("Use a seed count or mi before krim or rim.")

    def shorten(first, second):
        return first.removesuffix("r") if second.startswith("r") else first

    noun = initial_kr(seed)[0] if seed.startswith("kr") else seed
    return left + noun, shorten(left, seed) + noun, shorten(left, noun) + noun


def wait_orders(stem: str) -> tuple[str, str, str]:
    """Notebook 41. In plain k(r)iCVC stems, try lowering i to e
    when the next vowel is e. Compare kr before r loss with k after it.
    """
    consonant = "[bcdfghjklmnprstvwxz]"
    match = fullmatch(rf"k(r?)i{consonant}([aeiou]){consonant}", stem)
    if not match:
        raise ValueError("Use a plain two-syllable stem like krimel or kikel.")
    cluster, vowel = match.groups()
    base = initial_kr(stem)[1] if cluster else stem
    late = "ke" + base[2:] if vowel == "e" else base
    return base, late if cluster else base, late


def initial_pr(stem: str) -> tuple[str, str, str]:
    """Notebook 25. Test the same three repairs at the start of pr stems."""
    return _initial_r(stem, "pr")


def pl_repairs(stem: str) -> tuple[str, str, str, str]:
    """Notebook 39. Compare losing l, echoing the vowel, or inserting i or e."""
    echoed = _copy_vowel(stem, "pl")
    return "p" + stem[2:], echoed, "pi" + stem[1:], "pe" + stem[1:]


def island_orders(stem: str) -> tuple[str, str, str]:
    """Try final im > om before or after copying in short klVC and plVC roots."""
    if not fullmatch(r"[kp]l[aeiou][bcdfghjklmnprstvwxz]", stem):
        raise ValueError("Use a plain klVC or plVC stem.")

    def copy(word):
        return _copy_vowel(word, word[:2])

    def round_vowel(word):
        return word[:-2] + "om" if word.endswith("im") else word

    copied = copy(stem)
    return copied, copy(round_vowel(stem)), round_vowel(copied)


def pl_orders(stem: str) -> tuple[str, str, str]:
    """Notebook 29. Compare three treatments of unstressed -al in p(l)VCal.

    Use plain, initially stressed stems with one intervening consonant.
    Lose the l in pl throughout. Round a to u only after initial pl in
    the early trial, or after the resulting initial p in the late trial.
    """
    match = fullmatch(r"pl?([aeiou][bcdfghjklmnprstvwxz])al", stem)
    if not match:
        raise ValueError("Use a trial stem like pledal or pifal.")
    reduced = "p" + match[1] + "al"
    rounded = reduced[:-2] + "ul"
    return reduced, rounded if stem.startswith("pl") else reduced, rounded


def _shorten_mm(left: str, right: str) -> str:
    """Shorten only the m+m that crosses this word boundary."""
    return (left.removesuffix("m") if right.startswith("m") else left) + right


def before_mi(stem: str) -> tuple[str, str]:
    """Notebook 14. Compare segment strings with and without m+m shortening before mi."""
    if not stem or any(char.isspace() for char in stem):
        raise ValueError("Supply one stem.")
    return stem + "mi", _shorten_mm(stem, "mi")


def reply_orders(stem: str, pronoun: str) -> tuple[str, str, str]:
    """Compare n > m before mi and shortening across the word boundary.

    Keep both sounds, assimilate first, or shorten first. Never retry a rule.
    """
    if pronoun not in ("mi", "ti"):
        raise ValueError("Compare mi and ti.")
    if not stem.isalpha():
        raise ValueError("Supply one word before the pronoun.")

    def assimilate(left):
        return left[:-1] + "m" if pronoun == "mi" and left.endswith("n") else left

    shortened = _shorten_mm(stem, pronoun).removesuffix(pronoun)
    return stem + pronoun, _shorten_mm(assimilate(stem), pronoun), assimilate(shortened) + pronoun


def after_in(noun: str) -> tuple[str, str, str]:
    """Notebook 21. Keep n, assimilate before a lip closure, then optionally shorten mm."""
    if not noun or any(char.isspace() for char in noun):
        raise ValueError("Supply one place word.")
    marker = "im" if noun.startswith(("m", "p", "b")) else "in"
    return "in" + noun, marker + noun, _shorten_mm(marker, noun)


def under_trial(noun: str) -> tuple[str, str, str]:
    """After the in + noun trial, try losing initial i before mi or any mV.

    Test one unstressed in before a two-syllable noun with a plain first
    vowel. Only the shortened boundary can expose a single m in i-m-V.
    """
    c = "[bcdfghjklmnprstvwxz]"
    if not fullmatch(f"{c}[aeiou]{c}[aeiou]{c}?", noun):
        raise ValueError("Use a plain two-syllable noun like mewir.")
    joined = after_in(noun)[2]
    narrow = joined[1:] if joined.startswith("imi") else joined
    broad = joined[1:] if joined.startswith("im") and joined[2] in "aeiou" else joined
    return joined, narrow, broad


def request_boundary(pronoun: str, following: str) -> tuple[str, str, str]:
    """Notebook 19. Compare two reductions at a pronoun boundary in the shelf trial.

    Supply a plain i, the vowel ae or a consonant at the start of the next word.
    Restrict the inputs to the words under comparison to avoid guessing at ia or ie.
    """
    if pronoun not in ("mi", "ti") or following not in ("ijar", "aen", "xolor", "penel"):
        raise ValueError("Use a wash-bench pronoun and comparison word.")
    full = pronoun + following
    reduced = pronoun[:-1] + following
    same = reduced if following.startswith("i") else full
    any_vowel = reduced if following.startswith(("i", "ae")) else full
    return full, same, any_vowel


def final_ul(word: tuple[str, ...]) -> tuple[str, str, str]:
    """Notebook 20. Compare keeping l, losing it after u, or only in newly exposed ul."""
    before = normalize("NFC", "".join(word))
    after = final_i(word, include_longer=True)
    # The diphthong eu is a single vowel, distinct from u. Ignore stress marks here.
    plain = normalize("NFD", after).replace("\u0301", "")
    shortened = after[:-1] if plain.endswith("ul") and not plain.endswith("eul") else after
    return after, shortened, shortened if after != before else after


if __name__ == "__main__":
    for history, result in compare().items():
        print(f"{history:16} {result}")
    print("form      ending before loss / ending after loss")
    for form, (early, late) in ending_orders().items():
        print(f"{form:10}{early} / {late}")
    print("stem      drop k / copy vowel / insert e")
    for stem in ("klanem", "klevas", "klasin", "klis", "klus", "klun", "klenos", "klir", "klos"):
        print(f"{stem:10}{' / '.join(kl_repairs(stem))}")
    print("bench     copy alone / lose first early / lose first late / lose second late")
    for stem in ("klelon", "klolon", "klalis", "kleles", "klen"):
        print(f"{stem:10}{' / '.join(bench_orders(stem))}")
    print("stem      change l first / copy vowel first")
    for stem in ("klil", "kilil", "klir", "klel", "klal"):
        print(f"{stem:10}{' / '.join(grove_orders(stem))}")
    print("stem      copy only / round first / round last")
    for stem in ("klim", "klom", "plim", "klir", "plam"):
        print(f"{stem:10}{' / '.join(island_orders(stem))}")
    print("stem      copied only / k-initial / any onset")
    for stem in ("klil", "kilil", "kolul", "pelel", "penel", "telul"):
        print(f"{stem:10}{' / '.join(bowl_trial(stem))}")
    print("phrase    keep both / shorten m+m")
    for stem in ("pim", "xom", "var", "mimos"):
        full, short = before_mi(stem)
        print(f"{stem + ' mi':10}{full} / {short}")
    print("input     two syllables only / two or more")
    for word in (("pe", "ne", "li"), ("ko", "lu", "li"),
                 ("me", "wi", "ri"), ("ke", "wi", "ri")):
        print(f"{'.'.join(word):10}{final_i(word)} / {final_i(word, include_longer=True)}")
    print("input      wide loss / keep after a + liquid / form nouns late")
    for form, base in (("xe.ma.li", "xemal"), ("xe.ma.ri", "xemar"),
                       ("ke.wi.ri", "kewir"), ("me.wi.ri", None),
                       ("ka.fi.li", None), ("ma.li", None), ("li.ri", None)):
        print(f"{form:10}{' / '.join(knot_trial(tuple(form.split('.')), base=base))}")
    print("input         separate / joined before loss")
    for noun, owner in [(("pe", "ne", "li"), "mi"), (("ko", "lu", "li"), "ti"),
                        (("mi", "mon"), "mi")]:
        separate, joined = owner_boundary(noun, owner)
        print(f"{'.'.join(noun)} + {owner}  {separate} / {joined}")
    print("phrase     keep both / merge i+i / drop i before a vowel")
    for pronoun in ("mi", "ti"):
        for following in ("ijar", "aen", "xolor", "penel"):
            versions = request_boundary(pronoun, following)
            print(f"{pronoun + ' ' + following:11}{' / '.join(versions)}")
    print("input         joined / lose i before mi / lose i before mV")
    for noun in ("mivu", "miji", "mewir", "mahar", "penel"):
        print(f"{'in ' + noun:13}{' / '.join(under_trial(noun))}")
    print("input      keep l / lose after u / lose only after i loss")
    for word in (("tu", "li"), ("ro", "li"), ("sul",), ("te", "lul"),
                 ("ko", "lu", "li"), ("ko", "lul")):
        print(f"{'.'.join(word):11}{' / '.join(final_ul(word))}")
    print("phrase     keep n / assimilate / assimilate then shorten m+m")
    for noun in ("mahar", "pasal", "pazos", "ro", "dom"):
        print(f"{'in ' + noun:11}{' / '.join(after_in(noun))}")
    print("stem      drop k / drop r / copy vowel")
    for stem in ("krimel", "krim", "kris", "krigum", "kril"):
        print(f"{stem:10}{' / '.join(initial_kr(stem))}")
    print("input        original loss / only after stressed e or i")
    for word in (SEA, ("me", "ri"), ("di", "li"), FIRE, ("ta", "li"), ("me", "li"),
                 ("xe", "ri"), ("ro", "li"), SEA + FIRE):
        print(f"{'.'.join(word):12} {final_i(word)} / {front_vowel_loss(word)}")
    print("loss before joining:", front_vowel_loss(SEA) + front_vowel_loss(FIRE))
    print("input        restricted loss alone / raise before loss / raise after loss")
    for word in (("ta", "le"), ("ta", "li"), ("me", "le"), ("me", "li"),
                 ("ma", "re"), ("ma", "ri")):
        print(f"{'.'.join(word):12} {' / '.join(route_orders(word))}")
    print("stem      drop p / drop r / copy vowel")
    for stem in ("pragul", "prihel", "prihis", "priyen", "prisin"):
        print(f"{stem:10}{' / '.join(initial_pr(stem))}")
    print("input        keep i / either order / s first")
    for word in (("pe", "si", "pa"), ("pe", "si", "pa", "ni"), ("pe", "sí", "pa"),
                 ("ri", "ti", "si"), ("ri", "ti", "sa"), ("ge", "di", "si"), ("pes", "pa")):
        print(f"{'.'.join(word):12} {' / '.join(medial_i(word))}")
    print("after xer    independent / joined before loss")
    for verb in (("pe", "si", "pa"), ("pes", "pa"), ("me", "li"), ("mel",),
                 ("tin",), ("pe", "sí", "pa")):
        print(f"{'.'.join(verb):12} {' / '.join(xer_boundary(verb))}")
    print("phrase       keep r / drop before i loss / drop after i loss")
    for word, following in ((("xe", "ri"), "tes"), (("xe", "ri"), "tal"), (("xer",), "tal"),
                            (("ki", "ri"), "tel"), (("kir",), "tel"), (("ma", "har"), "ti"),
                            (("xe", "ri"), "pespa")):
        label = ".".join(word) + " " + following
        print(f"{label:12} {' / '.join(r_before_t(word, following))}")
    print("stem      lose l alone / round before loss / round after loss")
    for stem in ("pledal", "plifal", "pifal", "plakal", "pasal", "pesal"):
        print(f"{stem:10}{' / '.join(pl_orders(stem))}")
    print("input      keep i / lose in final si / only after o or u")
    for word in (("po", "si"), ("pa", "si"), ("mu", "si"), ("xu", "si"),
                 ("ka", "va", "si"), ("pi", "le", "si"), ("ge", "di", "si")):
        print(f"{'.'.join(word):11}{' / '.join(final_si(word))}")
    print("input      no glide / insert y / w after o or u, y elsewhere")
    for word in (("u", "us"), ("mu", "un"), ("pe", "am"), ("ko", "is"),
                 ("me", "ir"), ("ko", "ar"), ("u", "yus"), ("aen",)):
        print(f"{'.'.join(word):11}{' / '.join(glide_trial(word))}")
    print("input      i loss alone / weaken p first / weaken p last")
    for word in (("mo", "pim"), ("mo", "fim"), ("pa", "pin"), ("e", "pin"),
                 ("pe", "si", "pa"), ("pe", "sí", "pa"), ("pes", "pa"),
                 ("ta", "pa"), ("xe", "pal"), ("pa", "pim")):
        print(f"{'.'.join(word):11}{' / '.join(p_orders(word))}")
    print("input        remove ending only / raise or first / raise or last")
    for stem, ending in ((("ta", "sor"), ""), (("ta", "sor"), "a"), (("ta", "sur"), ""),
                         (("pu", "ror"), "i"), (("te", "lor"), "e"), (("me", "ror"), "o"),
                         (("xo", "lor"), ""), (("pe", "sor"), ""), (("ta", "sór"), "")):
        label = ".".join(stem) + ("+" + ending if ending else "")
        print(f"{label:13}{' / '.join(or_orders(stem, ending))}")
    print("input        keep n+n / shorten first / shorten last")
    for word, pronoun in ((("ve", "len"), "ni"), (("vel",), "ni"), (("ve", "len"), "ti"),
                          (("ve", "lén"), "ni"), (("ta", "len"), "ni"), (("tal",), "ni"),
                          (("mo", "ken"), "ni"), (("ve", "len"), "mi")):
        label = ".".join(word) + " " + pronoun
        print(f"{label:13}{' / '.join(n_before_ni(word, pronoun))}")
    print("input        keep / voice between vowels / also after n")
    for word in (("ren", "so"), ("ren", "zo"), ("pa", "sos"), ("te", "xem"),
                 ("i", "xar"), ("ka", "xir"), ("pa", "sal"), ("ta", "xom"), ("pa", "ma")):
        print(f"{'.'.join(word):13}{' / '.join(voicing_trial(word))}")
    print("input         voice i-x-i early / late / any vowels late")
    for form, group in (("mi.xi", False), ("mi.xi", True), ("mi.ji", True),
                        ("mi.xas", False), ("i.xin", False), ("ta.xom", False)):
        label = form + ("+as" if group else "")
        print(f"{label:13}{' / '.join(tree_orders(tuple(form.split('.')), collective=group))}")
    print("modern       careful / quick / careful in a voicing accent")
    for word in (("pa", "sal"), ("pa", "zos"), ("ta", "sur"), ("ta", "xom")):
        readings = (voicing_options(word), voicing_options(word, quick=True),
                    voicing_options(word, voicing_accent=True))
        print(f"{''.join(word):13}{' / '.join(' or '.join(r) for r in readings)}")
    print("input        kl > k and final i loss / drop r early / drop r late")
    for word in (("klu", "ri"), ("klur",), ("klir",), ("li", "ri"),
                 ("ta", "sur"), ("a", "kur"), ("ku",)):
        print(f"{'.'.join(word):13}{' / '.join(needle_orders(word))}")
    print("input        drop l / echo vowel / insert i / insert e")
    for stem in ("plim", "plam", "plor", "plir", "plan", "plin"):
        print(f"{stem:13}{' / '.join(pl_repairs(stem))}")
    print("input        keep / weak third ni or si / remove marked citation i")
    for word, marked in ((("ka", "le", "ni"), True), (("te", "ra", "si"), True),
                         (("mi", "mo", "ni"), True), (("mu", "ni"), True),
                         (("pa", "si"), False), (("ge", "di", "si"), False)):
        label = ".".join(word) + (" +" if marked else "")
        print(f"{label:13}{' / '.join(landing_i(word, citation_i=marked))}")
    print("song         keep / drop r / shorten n+n / both")
    for call in (("xer", "tin", "ni"), ("xe", "tin", "ni"),
                 ("xer", "mel", "ni"), ("xer", "tin", "ti")):
        print(" / ".join(song_calls(*call)))
    print("input        drop r / lower after kr first / lower after k last")
    for stem in ("krimel", "kikel", "kizes", "krigum", "krimer"):
        print(f"{stem:13}{' / '.join(wait_orders(stem))}")
    print("seed         keep both / shorten before k loss / shorten after k loss")
    for left, seed in (("kir", "krim"), ("kir", "rim"), ("mir", "krim"),
                       ("mi", "krim"), ("aen", "krim")):
        print(f"{left + ' ' + seed:13}{' / '.join(seed_orders(left, seed))}")
    print("question     keep / lose h / merge aa / both")
    for verb in ("arul", "ijar", "var"):
        print(f"{'ha ' + verb:13}{' / '.join(ha_trial(verb))}")
    print("peg          raise alone / lose s first / raise first")
    for stem in ("mes", "mis", "tes", "pihes", "is", "kos", "gedisi"):
        print(f"{stem:13}{' / '.join(share_orders(stem))}")

    print("supper       keep r / lose r before i / lose r after i")
    for word in (("me", "rir"), ("me", "ri"), ("me", "mir"), ("me", "wir"),
                 ("mir",), SEA):
        print(f"{'.'.join(word):13}{' / '.join(supper_orders(word))}")

    print("reply        keep / assimilate first / shorten first")
    for stem in ("pulum", "pulun", "kugilen", "mun", "mum", "sel"):
        for pronoun in ("mi", "ti"):
            print(f"{stem + ' ' + pronoun:13}{' / '.join(reply_orders(stem, pronoun))}")

    print("negative     keep / merge before e insertion / merge after")
    for word in ("klus", "ke.lus", "ke.lu.sas", "ke.len", "ke.mel", "ku.gi.len", "va.ras"):
        print(f"{'ke ' + word:13}{' / '.join(negative_orders(tuple(word.split('.'))))}")
