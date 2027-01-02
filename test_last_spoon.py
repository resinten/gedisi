import unittest

from ferry_trial import SEA, supper_orders
from shares import enough_rounds
from tense_trial import ENDINGS, HEADS, ferry_form
from vocabulary import vocabulary


class SupperTest(unittest.TestCase):
    def test_same_table_two_jobs(self):
        turns = list(enough_rounds())
        answers = {(scene, q): a for scene, q, a in turns}
        self.assertEqual(len(answers), len(turns))
        self.assertTrue(all(q.startswith("Ha ") and q.count("Ha ") == 1 for _, q, _ in turns))
        serve = "Serve. 3 diners, 2 short spoons, 1 ladle."
        eat = "Eat. 3 diners, 2 short spoons, 1 ladle."
        stock = "Ha merir kolul?"
        tool = "Ha arul tu kolul?"
        ladle = " Point to the ladle."
        spoon = " Point to the short spoon."
        self.assertEqual(answers[serve, stock], "Merir kolul.")
        self.assertEqual(answers[serve + spoon, tool], "Ke arul tu kolul.")
        self.assertEqual(answers[eat, stock], "Ke merir kolul.")
        self.assertEqual(answers[eat + spoon, tool], "Arul tu kolul.")
        self.assertEqual(answers[serve + ladle, tool], "Arul tu kolul.")
        self.assertEqual(answers[eat + ladle, tool], "Ke arul tu kolul.")
        spare = "Eat. 3 diners, 3 short spoons, 1 ladle."
        self.assertEqual(answers[spare, stock], "Merir kolul.")
        self.assertEqual(answers[spare + ladle, tool], "Ke arul tu kolul.")

    def test_full_diner_and_enough_stew_vary_independently(self):
        turns = list(enough_rounds())
        supply = {s: a for s, q, a in turns if q == "Ha merir ponum?"}
        diner = {s: a for s, q, a in turns if q == "Ha merir ti?"}
        self.assertEqual(supply.keys(), diner.keys())
        self.assertEqual(len(supply), 4)
        for scene in supply:
            self.assertEqual(supply[scene], "Merir ponum." if "2 of" in scene else "Ke merir ponum.")
            self.assertEqual(diner[scene], "Merir mi." if "full" in scene else "Ke merir mi.")

    def test_exposing_i_before_vowel_loss_merges_with_water(self):
        w = vocabulary()
        water = w["water.general"]
        self.assertEqual(supper_orders(("me", "rir")), ("merir", water, "meri"))
        self.assertEqual(supper_orders(("me", "ri")), (water,) * 3)
        self.assertEqual(supper_orders(("me", "mir")), ("memir", "memi", "memi"))
        self.assertEqual(supper_orders(("me", "wir")), ("mewir", "mewi", "mewi"))
        self.assertEqual(supper_orders(SEA), ("lir",) * 3)
        for word in (("mir",), ("me", "rír"), ("me", "ri", "rir"), ("ku", "lor")):
            self.assertEqual(supper_orders(word), ("".join(word),) * 3)

    def test_one_verb_with_regular_time_endings(self):
        w = vocabulary()
        stem = w["supply.enough"]
        self.assertEqual(stem, w["appetite.full"])
        self.assertIn(stem, HEADS)
        self.assertEqual([ferry_form(stem, e) for e in ENDINGS],
                         ["meriras", "meriror", "merireth"])
