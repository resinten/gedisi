"""Notebook 05. A two-person loan trial, independent of the everyday grammar."""
from dataclasses import dataclass

ITEMS = {"blanket": "mimon", "cloak": "teras", "tile": "kora", "needle": "ku"}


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


@dataclass(frozen=True)
class ReturnLine:
    """Notebook 06. Two speakers reporting on a finished trip."""
    item: str | None = None
    handoff: bool = False
    subject: str = "mi"
    question: bool = False
    negative: bool = False

    def __post_init__(self):
        if self.subject not in ("mi", "ti"):
            raise ValueError("Use mi or ti.")
        if self.item is None and self.handoff:
            raise ValueError("Name the item handed over.")
        if self.item is not None and self.item not in ITEMS:
            raise ValueError("Unknown item.")

    @property
    def recipient(self) -> str | None:
        if self.handoff:
            return "ti" if self.subject == "mi" else "mi"
        return None

    def render(self) -> str:
        words = ["pas" if self.handoff else "talen", self.subject]
        if self.item is not None:
            words.append(ITEMS[self.item])
        if self.recipient:
            words.extend(["do", self.recipient])
        if self.negative:
            words.insert(0, "ke")
        if self.question:
            words.insert(0, "ha")
        return " ".join(words).capitalize() + ("?" if self.question else ".")

    def claims_delivery(self, loan: Loan, *, speaker: str, listener: str) -> bool:
        """Match a report to a lender and item kind. Never settle a loan from speech."""
        if not speaker or not listener or speaker == listener:
            raise ValueError("Use two distinct participant IDs.")
        if self.question or self.negative or not self.recipient or loan.question:
            return False
        people = {"mi": speaker, "ti": listener}
        return self.item == loan.item and people[self.recipient] == loan.lender
