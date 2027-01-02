import unittest

from ferry_trial import share_orders
from gedisi import BreadQuote, LIMIT
from shares import Setting, rounds
from vocabulary import vocabulary


class ShareTest(unittest.TestCase):
    def test_two_yards_and_one_gate(self):
        yards, gate = Setting(2, 1, "each"), Setting(2, 1, "pool")
        self.assertEqual(yards.total + gate.total, 3)
        self.assertEqual(yards.request("gear.peg"), "Var ni aen kivan mis.")
        self.assertEqual(gate.request("gear.peg", question=True), "Ha var ni aen kivan rufa?")

    def test_same_total_still_needs_a_correction(self):
        seats, middle = Setting(2, 1, "each"), Setting(2, 2, "pool")
        self.assertEqual(seats.total, middle.total)
        self.assertNotEqual(seats, middle)
        turns = list(rounds())
        answers = {(scene, q): a for scene, q, a in turns}
        self.assertEqual(len(answers), len(turns))
        self.assertTrue(all(q.startswith("Ha var ni ") for _, q, _ in turns))
        question = "Ha var ni kir kolul rufa?"
        self.assertEqual(answers["2 diners. Set out spoons. Put 1 at each seat.", question],
                         "Ke. Var ni aen kolul mis.")
        self.assertEqual(answers["2 diners. Set out spoons. Put 2 in the middle.", question], "Ia.")

    def test_same_words_different_crew_sizes(self):
        for basis, totals in (("each", [2, 3, 6]), ("pool", [1, 1, 1])):
            plans = [Setting(n, 1, basis) for n in (2, 3, 6)]
            self.assertEqual([p.total for p in plans], totals)
            self.assertEqual(len({p.request("table.bowl") for p in plans}), 1)

    def test_price_basis_is_independent_of_distribution(self):
        order = Setting(6, 2, "each")
        self.assertEqual(order.request("food.bread"), "Var ni kir puror mis.")
        self.assertEqual(Setting(6, order.total, "pool").request("food.bread"),
                         "Var ni dor puror rufa.")
        self.assertEqual(BreadQuote(order.total, 2, "each").total, 24)
        self.assertEqual(BreadQuote(order.total, 2, "lot").total, 2)

    def test_no_missing_basis_or_fractional_places(self):
        for invalid in ((1, 1, "each"), (2.5, 1, "pool"), (2, 0, "each"), (2, 1, ""),
                        (2, True, "pool"), (2, LIMIT // 2, "each"), (2, LIMIT, "pool")):
            with self.assertRaises(ValueError):
                Setting(*invalid)
        with self.assertRaises(ValueError):
            Setting(2, 1, "pool").request("water.general")

    def test_late_s_loss_hides_each_and_come(self):
        w = vocabulary()
        self.assertEqual(share_orders("mes"), ("mis", "mis", "mi"))
        self.assertEqual(share_orders("mis"), ("mis", "mi", "mi"))
        self.assertEqual(share_orders("mes")[2], w["person.speaker"])
        self.assertEqual(share_orders("tes"), ("tis", "tis", w["person.listener"]))
        self.assertEqual(share_orders("pihes"), ("pihis", "pihis", "pihi"))
        self.assertEqual(share_orders("is"), ("is", "i", "i"))
        for word in ("kos", "gedisi"):
            self.assertEqual(share_orders(word), (word,) * 3)
        self.assertNotEqual(w["distribution.each"], w["person.speaker"])
        with self.assertRaises(ValueError):
            share_orders("kolul mis")
