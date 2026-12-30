import unittest
from itertools import product

from ferry_loan import Loan, ReturnLine
from ferry_match import Comparison, ObjectView


class MatchTest(unittest.TestCase):
    def test_copy_and_repair(self):
        loan = Loan("daughter", "crew", "blanket")
        original = ObjectView("blanket", "A", "fish")
        copy = Comparison(original, ObjectView("blanket", "B", "fish"))
        repair = Comparison(original, ObjectView("blanket", "A", "birds"))
        self.assertEqual(copy.render(), "Xus lohon. Tir mimon.")
        self.assertEqual(repair.render(), "Tir lohon. Xus mimon.")
        report = ReturnLine("blanket", handoff=True)
        self.assertTrue(report.claims_delivery(loan, speaker="boy", listener="daughter"))
        self.assertFalse(copy.settles(loan, handed_to="daughter"))
        self.assertTrue(repair.settles(loan, handed_to="daughter"))

    def test_hidden_mark(self):
        start = ObjectView("tile", "dot", "wind")
        answers = {
            ("dot", "wind"): "Xus sela. Xus kora.",
            ("plain", "wind"): "Xus sela. Tir kora.",
            ("dot", "sea"): "Tir sela. Xus kora.",
            ("plain", "sea"): "Tir sela. Tir kora.",
        }
        for (mark, suit), answer in answers.items():
            check = Comparison(start, ObjectView("tile", mark, suit))
            self.assertEqual(check.render(), answer)
            for person, question in product((None, "friend", "me"), (False, True)):
                loan = Loan("me", "friend", "tile", question=question)
                self.assertEqual(check.settles(loan, handed_to=person),
                                 mark == "dot" and person == "me" and not question)

    def test_unrelated_or_incomplete(self):
        tile = ObjectView("tile", "A", "wind")
        self.assertFalse(Comparison(tile, tile).settles(
            Loan("me", "friend", "blanket"), handed_to="me"))
        with self.assertRaises(ValueError):
            Comparison(tile, ObjectView("blanket", "A", "wind"))
        with self.assertRaises(ValueError):
            ObjectView("tile", "", "wind")
