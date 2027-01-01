import unittest

from gedisi import spell
from three_chairs import basket_rounds, rounds, vocabulary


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


class BasketTest(unittest.TestCase):
    def test_no_one_sitting_does_not_settle_permission(self):
        turns = {(scene, question): (target, reply)
                 for scene, question, target, reply in basket_rounds()}
        scene = "A open, B saved. Guest by B."
        self.assertEqual(turns[scene, "Ha xin mena tu?"], ("B", "Ke."))
        self.assertEqual(turns[scene, "Ha xin mi tu?"], ("B", "Ke."))
        self.assertEqual(turns[scene, "Ha xin mena rol?"], ("A", "Ke."))
        self.assertEqual(turns[scene, "Ha xin mi rol?"], ("A", "Ia."))

    def test_move_the_guest_keep_the_seat(self):
        turns = list(basket_rounds())
        answers = {(scene, question): (target, reply)
                   for scene, question, target, reply in turns}
        self.assertEqual(len(answers), len(turns))
        self.assertEqual(len(answers), 24)
        for layout in ("A open, B saved.", "A saved, B occupied.", "A occupied, B open."):
            for who in ("mena", "mi"):
                for place, other in (("A", "B"), ("B", "A")):
                    here = answers[f"{layout} Guest by {place}.", f"Ha xin {who} tu?"]
                    there = answers[f"{layout} Guest by {other}.", f"Ha xin {who} rol?"]
                    self.assertEqual(here, there)
                    self.assertEqual(here[0], place)
        scene = "A occupied, B open. Guest by A."
        self.assertEqual(answers[scene, "Ha xin mena tu?"], ("A", "Ia."))
        self.assertEqual(answers[scene, "Ha xin mi tu?"], ("A", "Ke."))

    def test_holding_and_reserving(self):
        forms = vocabulary()
        self.assertEqual(forms["handling.hold"], forms["seating.reserve"])
        self.assertEqual((forms["seating.reserve"], forms["container.basket"]), ("xom", "pazos"))
