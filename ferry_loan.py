"""Notebook 05. A two-person loan trial, independent of the everyday grammar."""
from dataclasses import dataclass

ITEMS = {"blanket": "mimon", "cloak": "teras", "tile": "kora"}


@dataclass(frozen=True)
class Loan:
    lender: str
    borrower: str
    item: str
    question: bool = False

    def __post_init__(self):
        if not self.lender or not self.borrower or self.lender == self.borrower:
            raise ValueError("Use two distinct participant IDs.")
        if self.item not in ITEMS:
            raise ValueError("Unknown item.")

    def render(self, speaker: str, *, subject: str) -> str:
        """The speaker addresses the other participant. Subject may be either."""
        if {speaker, subject} - {self.lender, self.borrower}:
            raise ValueError("Both must participate in the loan.")
        who, other = ("mi", "ti") if subject == speaker else ("ti", "mi")
        direction = "do" if subject == self.lender else "lo"
        clause = f"kirom {who} {ITEMS[self.item]} {direction} {other}"
        return f"Ha {clause}?" if self.question else clause.capitalize() + "."

    @property
    def expected_return(self) -> tuple[str, str, str] | None:
        """Return path for an agreed loan. A question creates no obligation."""
        if self.question:
            return None
        return self.borrower, self.item, self.lender


def hear(text: str, *, speaker: str, listener: str) -> Loan:
    """Read only complete trial lines. Never supply a missing direction."""
    words = text.lower().split()
    question = words[:1] == ["ha"]
    if question:
        words = words[1:]
    if len(words) != 5 or words[0] != "kirom":
        raise ValueError("Expected a full kirom clause.")
    _, who, noun, direction, end = words
    if not end.endswith("?" if question else "."):
        raise ValueError("Punctuation must agree with ha.")
    pair = (who, end[:-1])
    if pair == ("mi", "ti"):
        participants = (speaker, listener)
    elif pair == ("ti", "mi"):
        participants = (listener, speaker)
    else:
        raise ValueError("Expected mi and ti.")
    if direction == "lo":
        participants = participants[::-1]
    elif direction != "do":
        raise ValueError("Expected do or lo.")
    item = next((key for key, form in ITEMS.items() if form == noun), None)
    if item is None:
        raise ValueError("Unknown item.")
    return Loan(*participants, item, question)
