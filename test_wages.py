import unittest

from wages import spoken, wage_rounds


class WageTest(unittest.TestCase):
    def test_offer_and_repair(self):
        turns = list(wage_rounds())
        answers = dict(turns)
        self.assertEqual(len(answers), len(turns))
        self.assertEqual(len(turns), 34)
        self.assertEqual(answers["Offer one loaf as pay."], "Aen puror. Pos.")
        self.assertEqual(answers["Offer one coin as a gift."], "Aen kavas. Pasi.")
        self.assertEqual([a for q, a in turns if "[bell]" in q], ["Pos?", "Pos?"])
        self.assertEqual(spoken("Aen puror. Pos."), spoken("aen puror pos"))
        self.assertNotEqual(spoken("Pos?"), spoken("Pas."))
        self.assertNotEqual(spoken("Pos?"), spoken("Pasi."))

    def test_identical_handoff_different_accounts(self):
        answers = dict(wage_rounds())
        for noun in ("puror", "kavas"):
            for role, payer, worker in (("Carrier", "ti", "mi"), ("Customer", "mi", "ti")):
                start = f"{role}. Agreed: Aen {noun}. Pos. — Ia. Job done. Handed over: Aen {noun}."
                for label, verb in (("Pos", "Lanem"), ("Pasi", "Koyis")):
                    scene = f"{start} {label}. — Ia. Tapa!"
                    self.assertEqual(answers[scene + " Handoff?"], f"Pas {payer} aen {noun} do {worker}.")
                    self.assertEqual(answers[scene + " Account?"], f"{verb} {payer} aen {noun}.")

    def test_offer_earlier_gift_and_rejected_substitute_leave_wage_due(self):
        for role, who in (("Carrier", "ti"), ("Customer", "mi")):
            for noun in ("kavas", "puror"):
                answers = [a for q, a in wage_rounds() if q.startswith(role + ".")
                           and f"Agreed: Aen {noun}." in q and q.endswith("Account?")
                           and any(cue in q for cue in ("Before agreeing", "still holds", "Returned"))]
                self.assertEqual(answers, [f"Koyis {who} aen {noun}."] * 3)
