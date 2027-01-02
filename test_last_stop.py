import unittest

from ferry_trial import bowl_trial
from last_stop import rounds
from vocabulary import vocabulary


class LastStopTest(unittest.TestCase):
    def test_arrival_does_not_settle_wait_or_endpoint(self):
        due, past, seen, through, final = [answers for _, answers in rounds("boat")]
        self.assertEqual(due["Ha kulor kalen tu?"], "Ia.")
        self.assertEqual(due["Ha mokenas kalen?"], "Ke.")
        self.assertEqual(set(past.values()), {"Ke."})
        self.assertEqual(seen, {"Ha kulor kalen tu?": "Ia.", "Ha mokenas kalen?": "Ia.",
                                "Ha kemel kalen tu?": "Ke pespa mi.",
                                "Ha kinil pelel tu?": "Ke pespa mi."})
        self.assertEqual(through["Ha kinil pelel tu?"], "Ke.")
        self.assertEqual(final, {**through, "Ha kinil pelel tu?": "Ia."})
        self.assertEqual(final["Ha kemel kalen tu?"], "Ia.")

    def test_cart_uses_the_same_trip_question(self):
        for (_, boat), (_, cart) in zip(rounds("boat"), rounds("cart"), strict=True):
            self.assertEqual(cart, {q.replace("kalen", "xotan"): a for q, a in boat.items()})

    def test_only_the_widest_change_merges_bowl_and_trip(self):
        w = vocabulary()
        bowl, trip = w["table.bowl"], w["travel.trip"]
        self.assertEqual(bowl_trial(bowl), ("penel",) * 3)
        self.assertEqual(bowl_trial(trip), ("pelel", "pelel", bowl))
        self.assertEqual(bowl_trial("telul"), ("telul", "telul", "tenul"))

    def test_copying_and_initial_k_are_different_conditions(self):
        self.assertEqual(bowl_trial("klil"), ("kinil",) * 3)
        self.assertEqual(bowl_trial("kilil"), ("kilil", "kinil", "kinil"))
        self.assertEqual(bowl_trial("kolul"), ("kolul", "konul", "konul"))
        for bad in ("kl", "klel ti", "pelel!", "plael", "pelél"):
            with self.assertRaises(ValueError):
                bowl_trial(bad)
