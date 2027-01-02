"""First Gedisi field grammar and dozenal number adapter."""
import argparse
from dataclasses import dataclass, replace

from vocabulary import vocabulary

DIGITS = "pakum aen kir mir mila fen xal tem mos bas dech gam".split()
PLACES = [(1728, "bel"), (144, "sul"), (12, "dor")]
LIMIT = 12**4
SYMBOLS = "0123456789AB"


def full_question(forms, verb: str, *parts: str) -> str:
    """Mark a full clause once. Preserve names and the position of any unknown."""
    # Keep the original dictionary ID for ha across both kinds of question.
    return " ".join((forms["question.polar"].capitalize(), verb.lower(), *parts)) + "?"


def spell(n: int) -> str:
    if type(n) is not int or not 0 <= n < LIMIT:
        raise ValueError("Use a whole number from 0 to 20735.")
    words = []
    for value, name in PLACES:
        count, n = divmod(n, value)
        if count > 1:
            words.append(DIGITS[count])
        if count:
            words.append(name)
    if n or not words:
        words.append(DIGITS[n])
    return " ".join(words)


def parse(text: str) -> int:
    words = text.lower().split()
    total = 0
    factor = None
    places = {name: value for value, name in PLACES}
    for word in words:
        if word in DIGITS:
            factor = DIGITS.index(word)
        elif word in places:
            total += (1 if factor is None else factor) * places[word]
            factor = None
        else:
            raise ValueError(f"Unknown numeral {word!r}")
    total += factor or 0
    # Require canonical spelling to reject doubled digits and misplaced powers.
    if spell(total).split() != words:
        raise ValueError("Unexpected numeral order or redundant digit.")
    return total


def dozenal(n: int) -> str:
    spell(n)
    result = ""
    while n:
        n, digit = divmod(n, 12)
        result = SYMBOLS[digit] + result
    return result or "0"


@dataclass(frozen=True)
class Request:
    item: str
    count: int | None = None
    speaker: str = "I"
    question: bool = False
    negative: bool = False
    condition: str | None = None

    def render(self) -> str:
        """Put one condition between the count and the item."""
        gear = {"bowl": "table.bowl", "towel": "cloth.towel", "blanket": "bedding.blanket"}
        modifier = ""
        if self.item in gear:
            forms = vocabulary()
            noun = forms[gear[self.item]]
            if self.condition is not None:
                if self.condition not in ("clean", "dry", "wet", "heavy", "light"):
                    raise ValueError("Choose one known condition for the gear.")
                modifier = forms["condition." + self.condition]
        else:
            if self.condition is not None:
                raise ValueError("Try conditions only on bowls, towels and blankets.")
            noun = {"loaf": "puror", "tent": "ro", "coin": "kavas", "water": "mer"}[self.item]
        if self.item == "water" and self.count is not None:
            raise ValueError("Water needs a unit.")
        subject = {"I": "mi", "you": "ti"}[self.speaker]
        words = ["ha" if self.question else "", "ke" if self.negative else "",
                 "var", subject, spell(self.count) if self.count is not None else "",
                 modifier, noun]
        return " ".join(filter(None, words)).capitalize() + ("?" if self.question else ".")


@dataclass(frozen=True)
class Temperature:
    """Physical temperature in the crossing scene. No inference about wants."""
    state: str
    subject: str = "I"
    question: bool = False
    negative: bool = False

    def render(self) -> str:
        verb = {"cold": "pim", "warm": "mimos"}[self.state]
        who = {"I": "mi", "you": "ti", "brick": "piles"}[self.subject]
        words = ["ha" if self.question else "", "ke" if self.negative else "", verb, who]
        return " ".join(filter(None, words)).capitalize() + ("?" if self.question else ".")


def camp_reply(question: Temperature | Request, reply: str) -> Temperature | Request:
    """Expand a short answer to one positive question addressed to a friend."""
    if not question.question or question.negative:
        raise ValueError("Use a positive yes/no question.")
    answer = " ".join(reply.lower().split()).removesuffix(" tapa!")
    if answer not in ("ia.", "ke."):
        raise ValueError("Answer Ia. or Ke. with optional Tapa!")
    negative = answer == "ke."
    if isinstance(question, Temperature):
        if question.subject not in ("you", "brick"):
            raise ValueError("Ask about your friend or the brick.")
        subject = "I" if question.subject == "you" else "brick"
        return replace(question, subject=subject, question=False, negative=negative)
    if question.speaker != "you":
        raise ValueError("Ask what your friend wants.")
    return replace(question, speaker="I", question=False, negative=negative)


@dataclass(frozen=True)
class Supply:
    """A transfer question. Purpose alone says nothing about who owes a turn."""
    item: str
    purpose: str | None = None
    giver: str = "you"
    question: bool = True

    def render(self) -> str:
        subject = {"I": "mi", "you": "ti"}[self.giver]
        noun = {"firewood": "axom", "water": "mer", "tile": "kora"}[self.item]
        words = ["pas", subject, noun]
        if self.purpose is not None:
            use = {"landing fire": "lirmali", "Two Oar": "kir peyam"}[self.purpose]
            words.extend(["do", use])
        if self.question:
            words.insert(0, "ha")
        words[0] = words[0].capitalize()
        return " ".join(words) + ("?" if self.question else ".")


@dataclass(frozen=True)
class Lodging:
    """One claim about sleeping or residing, with no inference about the other."""
    activity: str
    place: str
    subject: str = "I"
    question: bool = False
    negative: bool = False

    def render(self) -> str:
        verb = {"sleep": "karil", "reside": "xin"}[self.activity]
        person = {"I": "mi", "you": "ti"}[self.subject]
        shelter = {"tent": "ro", "house": "dom"}[self.place]
        words = ["ha" if self.question else "", "ke" if self.negative else "",
                 verb, person, "in", shelter]
        return " ".join(filter(None, words)).capitalize() + ("?" if self.question else ".")


@dataclass(frozen=True)
class BreadStall:
    """One cooling board. Every loaf is either offered or held for pickup."""
    offered: int
    held: int

    def __post_init__(self):
        if any(type(n) is not int or n < 0 for n in (self.offered, self.held)):
            raise ValueError("Use whole, nonnegative loaf counts.")
        if self.offered + self.held >= LIMIT:
            raise ValueError("The board total exceeds the field numeral range.")

    def exchange(self, *, for_sale: bool) -> tuple[str, str]:
        """Ask whether there is any bread and answer with the relevant count."""
        count = self.offered if for_sale else self.offered + self.held
        noun = "puror do xemare" if for_sale else "puror"
        question = f"Ha bi {noun}?"
        answer = f"Bi {spell(count)} {noun}." if count else f"Ke bi {noun}."
        return question, answer

    def sell(self, count: int) -> "BreadStall":
        """A completed walk-up sale. Asking for bread never changes stock."""
        if type(count) is not int or not 0 < count <= self.offered:
            raise ValueError("Sell only whole loaves currently offered.")
        return BreadStall(self.offered - count, self.held)


@dataclass(frozen=True)
class BreadQuote:
    """One agreed order size, with a price per loaf or for the whole order."""
    loaves: int
    coins: int
    basis: str

    def __post_init__(self):
        if self.basis not in ("each", "lot"):
            raise ValueError("Specify each or lot.")
        if any(type(n) is not int or not 0 < n < LIMIT for n in (self.loaves, self.coins)):
            raise ValueError("Use positive whole loaves and coins in the field range.")
        if self.total >= LIMIT:
            raise ValueError("The total exceeds the field numeral range.")

    @property
    def total(self) -> int:
        return self.coins * self.loaves if self.basis == "each" else self.coins

    def render(self) -> str:
        goods = "aen puror" if self.basis == "each" else f"{spell(self.loaves)} puror rufa"
        return f"{goods.capitalize()}, {spell(self.coins)} kavas."

    def confirm(self) -> str:
        """The buyer always checks the whole lot, even after a unit quote."""
        return f"{spell(self.loaves).capitalize()} puror rufa, {spell(self.total)} kavas?"

    @classmethod
    def hear(cls, text: str, *, loaves: int) -> "BreadQuote":
        """Read a seller's quote against an existing order. Never guess a missing basis."""
        words = text.strip().lower().removesuffix(".").split()
        if not words or words[-1] != "kavas":
            raise ValueError("Expected a price in coins.")
        # Match the longer phrase first. A one-loaf lot still has an explicit basis.
        statement = " ".join(words[:-1])
        for basis, goods in (("lot", f"{spell(loaves)} puror rufa"), ("each", "aen puror")):
            if statement.startswith((goods + ", ", goods + " ")):
                price = statement[len(goods):].removeprefix(",").strip()
                return cls(loaves, parse(price), basis)
        raise ValueError("Ask for the price of one loaf or the agreed lot.")


@dataclass(frozen=True)
class BreadPayment:
    """Count physical handoffs separately from any agreed gift out of the change."""
    quote: BreadQuote
    handed: int = 0
    received: int = 0
    gift: int = 0  # Agreed share of the change already in the baker's hands.

    def __post_init__(self):
        if any(type(n) is not int or not 0 <= n < LIMIT for n in (self.handed, self.received)):
            raise ValueError("Use whole, nonnegative coin counts in the field range.")
        if self.received > self.handed:
            raise ValueError("Change cannot exceed the coins handed over.")
        available = max(0, self.handed - self.received - self.quote.total)
        if type(self.gift) is not int or not 0 <= self.gift <= available:
            raise ValueError("A gift can only come from outstanding change.")

    @property
    def balance(self) -> int:
        """Positive when the buyer owes, negative when the baker owes."""
        return self.quote.total + self.gift - (self.handed - self.received)

    def hear_gift(self, *, buyer: str, baker: str) -> "BreadPayment":
        """One exchange about change. Only the buyer can offer it, once per order."""
        offer = " ".join(buyer.lower().split())
        reply = " ".join(baker.lower().split())
        if offer in ("tapa!", "tapa.", ""):
            return self
        suffix = " kavas. pasi."
        if not offer.endswith(suffix):
            raise ValueError("Ask the buyer to repeat the count, kavas and pasi.")
        count = parse(offer.removesuffix(suffix))
        if self.gift or not 0 < count <= -self.balance:
            raise ValueError("Check the gift against the change still due.")
        if reply in ("ia.", "ia. tapa!"):
            return replace(self, gift=count)
        if reply in ("", "tapa!", "tapa.", "ke.", "ke. tapa!", "pasi?"):
            return self
        raise ValueError("Ask the baker to answer Ia or Ke.")

    def render(self) -> tuple[str, ...]:
        """The buyer reviews the handoffs with the baker, then checks the balance."""
        lines = []
        if self.handed:
            lines.append(f"Pas mi {spell(self.handed)} kavas do ti.")
        if self.received:
            lines.append(f"Pas ti {spell(self.received)} kavas do mi.")
        if self.gift:
            lines.append(f"{spell(self.gift).capitalize()} kavas. Pasi.")
        if self.balance:
            debtor = "mi" if self.balance > 0 else "ti"
            lines.append(f"Koyis {debtor} {spell(abs(self.balance))} kavas.")
        else:
            lines.append(f"Lanem mi {spell(self.quote.total)} kavas.")
        return tuple(lines)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("value", help="decimal digits or a quoted Gedisi numeral")
    cli.add_argument("--base12", action="store_true", help="interpret digits using 0–9 A B")
    args = cli.parse_args()
    try:
        value = args.value.strip()
        if args.base12:
            if not value or any(c not in SYMBOLS for c in value.upper()):
                raise ValueError("Expected dozenal digits 0–9 A B.")
            n = int(value, 12)
        else:
            n = int(value) if value.isdecimal() else parse(value)
        print(f"{n} decimal = {dozenal(n)} dozenal = {spell(n)}")
    except ValueError as exc:
        cli.error(str(exc))
