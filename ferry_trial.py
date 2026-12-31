"""Compare proposed sound histories. Inputs are explicitly syllabified.
Each tuple is one word. Stress defaults to the first syllable. No modern text is rewritten.
"""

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


def final_i(word: tuple[str, ...]) -> str:
    """One application of notebook 01 within one stress domain."""
    stress = stress_index(word)
    surface = normalize("NFC", "".join(word))
    if len(word) == 2 and stress == 0 and word[-1].endswith(("li", "ri")):
        return surface[:-1]
    return surface


def compare():
    """Keep the unchanged short-root account separate from both rule orders."""
    return {
        "compound first": final_i(SEA + FIRE),
        "loss first": final_i(SEA) + final_i(FIRE),
        "short roots": "lir" + "mali",
    }


def ending_orders():
    """Notebooks 06 and 08. Supply syllables both before and after suffixation."""
    trials = [
        (("tal",), "i", ("ta", "li")),
        (("mel",), "i", ("me", "li")),
        (("xer",), "i", ("xe", "ri")),
        (("tal",), "en", ("ta", "len")),
        (("mar",), "i", ("ma", "ri")),
        (("ke", "wir"), "i", ("ke", "wi", "ri")),
        (("ka", "jol"), "i", ("ka", "jo", "li")),
    ]
    return {
        "".join(stem) + "+" + ending: (final_i(joined), final_i(stem) + ending)
        for stem, ending, joined in trials
    }


if __name__ == "__main__":
    for history, result in compare().items():
        print(f"{history:16} {result}")
    print("form      ending before loss / ending after loss")
    for form, (early, late) in ending_orders().items():
        print(f"{form:10}{early} / {late}")
