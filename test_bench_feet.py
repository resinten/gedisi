import unittest

from ferry_trial import under_trial
from supper import under_rounds
from vocabulary import vocabulary


class BenchFeetTest(unittest.TestCase):
    def test_bench_moves_while_bowl_stays_by_tree(self):
        start = "Bench A by the tree, B by the tent. You by B, friend by A."
        moved = start + " Move A to the gate. Leave the bowl by the tree."
        turns = {(scene, q): a for scene, q, a in under_rounds()}
        self.assertEqual(turns[start, "Mivu kia mewir?"], "Mivu rol mewir.")
        self.assertEqual(turns[moved, "Rim kia?"], "In penel.")
        self.assertEqual(turns[moved, "Penel kia?"], "Tura miji.")
        self.assertEqual(turns[moved, "Ha bi as penel mivu tu mewir?"], "Ia.")
        self.assertEqual(turns[moved, "Ha bi penel mivu tu mewir?"], "Ke.")

    def test_the_questioners_this_can_be_the_respondents_that(self):
        turns = list(under_rounds())
        lookup = {(scene, q): a for scene, q, a in turns}
        self.assertEqual(len(lookup), len(turns))
        for near, friend, side, reply in (("A", "B", "tu", "Ke."), ("B", "A", "rol", "Ia.")):
            start = f"Table A by the tree, B by the tent. You by {near}, friend by {friend}."
            self.assertEqual(lookup[start, "Mivu kia pasal?"], f"Mivu {side} pasal.")
            for moved in (True, False):
                move = "Put the bag back under A." if moved else "Leave the bag by the tree."
                scene = start + " Move A to the gate. " + move
                self.assertEqual(lookup[scene, "Puror kia?"], "In mahar.")
                self.assertEqual(lookup[scene, "Mahar kia?"],
                                 f"Mivu {side} pasal." if moved else "Tura miji.")
                self.assertEqual(lookup[scene, "Ha bi as mahar mivu tu pasal?"], reply)
                self.assertEqual(lookup[scene, "Ha bi mahar mivu tu pasal?"], reply if moved else "Ke.")

    def test_losing_the_first_vowel_can_hide_a_location_marker(self):
        self.assertEqual(under_trial("mivu"), ("imivu", "mivu", "mivu"))
        self.assertEqual(under_trial("miji"), ("imiji", "miji", "miji"))
        self.assertEqual(under_trial("mewir"), ("imewir", "imewir", "mewir"))
        self.assertEqual(under_trial("mahar"), ("imahar", "imahar", "mahar"))
        self.assertEqual(under_trial("penel"), ("impenel",) * 3)
        w = vocabulary()
        self.assertEqual(w["position.under"], "mivu")
        self.assertEqual(w["claim.mine"], "miva")
        self.assertEqual(w["position.in"], "in")

    def test_trial_only_takes_a_plain_noun(self):
        for bad in ("", "mi", "mivú", "maer", "mivu mewir", "mivula"):
            with self.assertRaises(ValueError):
                under_trial(bad)
