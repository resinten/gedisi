"""Read a two-person report or question with a shared task already in view."""
from dataclasses import dataclass

# Only the frames used in this lesson. Empty objects rely on shared context.
FRAMES = {
    "xer mel": ("show", {""}),
    "xer tin": ("teach", {""}),
    "mel": ("see", {"lohon", "kamarel"}),
    "sel": ("hear", {"kamarel", "pafin", "xidis", "kehon"}),
    "tin": ("learn", {"lohon", "kehon"}),
    "pespa": ("know", {"lohon", "xidis"}),
    "arul": ("can", {""}),
    "xom": ("hold", {"mimon", "polim"}),
    "xaher": ("fold", {"mimon"}),
    "efin": ("mend", {"kamarel", "mimon"}),
}


@dataclass(frozen=True)
class Line:
    action: str
    actor: str
    noun: str
    question: bool
    negative: bool
    companion: str | None = None

    def hearing_claim(self, actor: str, noun: str) -> bool | None:
        """True for a claimed hearing, False for a denial, None if left open."""
        if self.question or self.action != "hear" or (self.actor, self.noun) != (actor, noun):
            return None
        return not self.negative

    def reported_worker(self, task: str) -> str | None:
        """For a past retelling, who is said to have done this particular task?"""
        if self.question or self.negative or self.action != task:
            return None
        return self.actor


def hear(text: str, *, speaker: str, listener: str) -> Line:
    """Resolve mi and ti. Never infer a second action from the one named."""
    if not speaker or not listener or speaker == listener:
        raise ValueError("Use two distinct participants.")
    text = text.strip().lower()
    words = text[:-1].split()
    question = words[:1] == ["ha"]
    if not text.endswith("?" if question else "."):
        raise ValueError("Use ha with a question mark and a period for statements.")
    if question:
        words.pop(0)
    negative = words[:1] == ["ke"]
    if negative:
        words.pop(0)
    # Both xer predicates occupy a single verb slot. FRAMES checks the pair.
    size = 2 if words[:1] == ["xer"] else 1
    verb = " ".join(words[:size])
    if verb not in FRAMES or len(words) <= size:
        raise ValueError("Expected a lesson verb followed by mi or ti.")
    action, objects = FRAMES[verb]
    people = {"mi": speaker, "ti": listener}
    actor = people.get(words[size])
    rest = words[size + 1:]
    companion = None
    if verb == "efin" and len(rest) == 3 and rest[1] == "le":
        companion = people.get(rest[-1])
        if not companion or companion == actor:
            raise ValueError("Use le with the other participant in this lesson.")
        rest = rest[:-2]
    noun = " ".join(rest)
    if not actor or noun not in objects:
        raise ValueError("Unexpected participant or object for this lesson.")
    return Line(action, actor, noun, question, negative, companion)
