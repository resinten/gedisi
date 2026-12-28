import unittest
from itertools import permutations, product

from ferry_loan import ITEMS, Loan, hear


class LoanTest(unittest.TestCase):
    def test_same_question_from_either_end(self):
        ask = hear("Ha kirom mi mimon lo ti?", speaker="guest", listener="host")
        offer = hear("Ha kirom mi mimon do ti?", speaker="host", listener="guest")
        self.assertEqual(ask, Loan("host", "guest", "blanket", question=True))
        self.assertEqual(ask, offer)
        self.assertIsNone(ask.expected_return)

    def test_reverse_only_direction(self):
        context = dict(speaker="guest", listener="host")
        take = hear("Kirom mi mimon lo ti.", **context)
        give = hear("Kirom mi mimon do ti.", **context)
        self.assertEqual(take.expected_return, ("guest", "blanket", "host"))
        self.assertEqual(give.expected_return, ("host", "blanket", "guest"))

    def test_switch_speakers(self):
        names = ("cook", "sailmaker")
        for roles, voices, subject, item, question in product(
                permutations(names), permutations(names), names, ITEMS, (False, True)):
            loan = Loan(*roles, item, question)
            speaker, listener = voices
            line = loan.render(speaker, subject=subject)
            self.assertEqual(hear(line, speaker=speaker, listener=listener), loan)

    def test_never_guess(self):
        for line in ("Kirom mi mimon.", "Kirom mi mimon do mi.",
                     "Ha kirom mi mimon lo ti.", "Pas mi mimon do ti.",
                     "Xom mi mimon.", "Talen mi mimon do ti.",
                     "Kirom mi mimon in ti.", "Kirom mi axom do ti."):
            with self.subTest(line=line), self.assertRaises(ValueError):
                hear(line, speaker="cook", listener="guest")
