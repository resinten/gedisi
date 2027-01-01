import unittest
from itertools import permutations, product

from ferry_loan import ITEMS, Loan, ReturnLine, hear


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


class ReturnTest(unittest.TestCase):
    loan = Loan("daughter", "sailmaker", "blanket")

    def test_lesson(self):
        for report, line, delivery in [
            (ReturnLine(), "Talen mi.", False),
            (ReturnLine("blanket"), "Talen mi mimon.", False),
            (ReturnLine("blanket", True), "Pas mi mimon do ti.", True),
            (ReturnLine("blanket", True, negative=True), "Ke pas mi mimon do ti.", False),
            (ReturnLine("blanket", True, "ti", question=True), "Ha pas ti mimon do mi?", False),
        ]:
            with self.subTest(line=line):
                self.assertEqual(report.render(), line)
                self.assertEqual(report.claims_delivery(
                    self.loan, speaker="carrier", listener="daughter"), delivery)

    def test_recipient_and_item(self):
        context = dict(speaker="daughter", listener="carrier")
        received = ReturnLine("blanket", True, "ti")
        self.assertEqual(received.render(), "Pas ti mimon do mi.")
        question = ReturnLine("blanket", True, "ti", question=True)
        self.assertFalse(question.claims_delivery(self.loan, **context))
        self.assertTrue(received.claims_delivery(self.loan, **context))
        for report in [ReturnLine("blanket", True), ReturnLine("cloak", True, "ti")]:
            self.assertFalse(report.claims_delivery(self.loan, **context))
        self.assertFalse(received.claims_delivery(
            self.loan, speaker="keeper", listener="carrier"))
        self.assertFalse(received.claims_delivery(
            Loan("daughter", "sailmaker", "blanket", question=True), **context))

    def test_no_empty_handoff(self):
        with self.assertRaises(ValueError):
            ReturnLine(handoff=True)


class NeedleTest(unittest.TestCase):
    def test_a_loan_has_its_own_answer(self):
        guest = dict(speaker="child", listener="baker")
        ask = hear("Ha kirom mi ku lo ti?", **guest)
        self.assertIsNone(ask.expected_return)
        reply = hear("Kirom mi ku do ti.", speaker="baker", listener="child")
        self.assertEqual(reply.expected_return, ("child", "needle", "baker"))
        self.assertEqual(ReturnLine("needle", True).render(), "Pas mi ku do ti.")
        self.assertFalse(ReturnLine("blanket", True).claims_delivery(reply, **guest))
        for line in ("Ha kirom mi ku le ti?", "Ha efin ti mimon le mi?"):
            with self.assertRaises(ValueError):
                hear(line, **guest)
