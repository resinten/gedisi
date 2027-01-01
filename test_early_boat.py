import unittest
from itertools import permutations

from early_boat import rounds


class EarlyBoatTest(unittest.TestCase):
    def test_one_trip_with_two_different_anchors(self):
        order = [("bell",), ("cloak",), ("departure", "arrival"), ("dusk",)]
        self.assertEqual([answer for _, answer in rounds(order)], [
            "Talen mi teras in memir.",
            "Talen mi teras pilam levas.",
            "Talen mi teras tejo xulen kalen.",
            "Talen mi teras tejo memir.",
            "Moken mi pilam levas.",
            "Moken mi in xulen kalen.",
            "Moken mi tejo memir.",
        ])

    def test_promise_survives_a_changed_crossing(self):
        reports = set()
        for order in permutations([("bell",), ("departure",), ("dusk", "arrival"), ("cloak",)]):
            turns = dict(rounds(order))
            self.assertEqual(next(iter(turns.values())), "Talen mi teras in memir.")
            self.assertEqual(turns["Report arrival relative to dusk."], "Moken mi in memir.")
            reports.add(turns["Report cloak relative to dusk."])
        self.assertEqual(reports, {"Talen mi teras tejo memir.", "Talen mi teras pilam memir."})

    def test_no_guesses_about_missing_or_repeated_events(self):
        for last in ((), ("arrival", "bell")):
            with self.assertRaises(ValueError):
                list(rounds([("bell",), ("departure",), ("dusk",), ("cloak",), last]))
