import unittest

from gedisi import spell
from three_chairs import rounds, vocabulary


class BenchTest(unittest.TestCase):
    def test_meanings_survive_shared_spelling(self):
        forms = vocabulary()
        self.assertEqual(forms["posture.sit"], forms["home.reside"])
        self.assertEqual(forms["exchange.seats"], forms["exchange.trade"])
        self.assertNotEqual(forms["seating.place"], forms["furniture.bench"])

    def test_one_bench_three_places(self):
        forms = vocabulary()
        self.assertEqual(forms["number.one"], spell(1))
        self.assertEqual(forms["number.three"], spell(3))
        self.assertEqual((forms["furniture.bench"], forms["seating.place"]), ("mewir", "sokal"))

    def test_accepted_moves(self):
        accepted = [(start, question, end) for start, question, reply, end in rounds()
                    if reply == "Ia."]
        self.assertCountEqual(accepted, [
            ("CA", "Ha xin mi tura ti?", "BA"),
            ("AC", "Ha xin ti tura mi?", "AB"),
            ("BA", "Ha xin mi veren ti?", "CA"),
            ("AB", "Ha xin ti veren mi?", "AC"),
            ("CA", "Ha xemar ni sokal?", "AC"),
            ("AC", "Ha xemar ni sokal?", "CA"),
            ("BA", "Ha xemar ni sokal?", "AB"),
            ("AB", "Ha xemar ni sokal?", "BA"),
        ])

    def test_every_question_can_be_declined(self):
        turns = list(rounds())
        accepted = [(s, q) for s, q, r, _ in turns if r == "Ia."]
        refused = [(s, q) for s, q, r, end in turns if r == "Ke." and s == end]
        self.assertEqual(len(turns), 16)
        self.assertCountEqual(refused, accepted)
