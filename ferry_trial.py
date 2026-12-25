"""Compare proposed sound histories. Inputs are explicitly syllabified.
Each tuple is one word with first-syllable stress. No modern text is rewritten.
"""

SEA = ("li", "ri")
FIRE = ("ma", "li")


def final_i(word: tuple[str, ...]) -> str:
    """One application of notebook 01 within one stress domain."""
    surface = "".join(word)
    if len(word) == 2 and word[-1].endswith(("li", "ri")):
        return surface[:-1]
    return surface


def compare():
    """Keep the unchanged short-root account separate from both rule orders."""
    return {
        "compound first": final_i(SEA + FIRE),
        "loss first": final_i(SEA) + final_i(FIRE),
        "short roots": "lir" + "mali",
    }


if __name__ == "__main__":
    for history, result in compare().items():
        print(f"{history:16} {result}")
