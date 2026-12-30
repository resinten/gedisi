"""Notebook 07. Compare one offered object with the one lent in this scene."""
from dataclasses import dataclass

from ferry_loan import ITEMS, Loan

FEATURES = {"blanket": "lohon", "tile": "sela"}


@dataclass(frozen=True)
class ObjectView:
    """One observation. Keep the object's ID through repairs and changes of hands."""
    item: str
    object_id: str
    feature: str  # embroidery pattern or tile suit

    def __post_init__(self):
        if self.item not in FEATURES or not self.object_id.strip() or not self.feature.strip():
            raise ValueError("Supply a blanket or tile, its ID and its pattern or suit.")


@dataclass(frozen=True)
class Comparison:
    original: ObjectView
    offered: ObjectView

    def __post_init__(self):
        if self.original.item != self.offered.item:
            raise ValueError("Compare two blankets or two tiles.")

    @property
    def same_object(self) -> bool:
        return self.original.object_id == self.offered.object_id

    def render(self) -> str:
        """The answer after inspection. Neither clause implies the other."""
        item = self.original.item
        feature = "Xus" if self.original.feature == self.offered.feature else "Tir"
        identity = "Xus" if self.same_object else "Tir"
        return f"{feature} {FEATURES[item]}. {identity} {ITEMS[item]}."

    def settles(self, loan: Loan, *, handed_to: str | None) -> bool:
        """For this loan only. None means no handoff. Use observed events, never dialogue."""
        return (not loan.question and self.original.item == loan.item
                and self.same_object and handed_to == loan.lender)
