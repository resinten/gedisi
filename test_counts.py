import unittest

from counts import count_rounds
from ferry_trial import initial_kr, seed_orders
from gedisi import Request, spell
from vocabulary import vocabulary


class CountTest(unittest.TestCase):
    def setUp(self):
        self.scenes = {}
        for scene, question, answer in count_rounds():
            turns = self.scenes.setdefault(scene, {})
            self.assertNotIn(question, turns)
            turns[question] = answer

    def test_asking_takes_nothing_from_the_packet(self):
        packets = [turns for turns in self.scenes.values() if "Xin kos rim?" in turns]
        self.assertEqual({turns["Var ti kos rim?"] for turns in packets}, {"Var mi kir rim."})
        self.assertEqual({turns["Xin kos rim?"] for turns in packets},
                         {"Xin mir rim.", "Xin kir rim.", "Ke xin rim."})
        w = vocabulary()
        self.assertEqual(w["stock.remain"], w["posture.sit"])
        self.assertEqual(w["stock.remain"], w["home.reside"])

    def test_fresh_bread_changes_whats_for_sale_while_two_stay(self):
        boards = [t for t in self.scenes.values() if t.get("Xin kos puror?") == "Xin kir puror."]
        self.assertEqual({t["Var ti kos puror?"] for t in boards}, {Request("loaf", 2).render()})
        self.assertEqual({(t["Ha bi puror?"], t["Ha bi puror do xemare?"]) for t in boards},
                         {("Bi kir puror.", "Ke bi puror do xemare."),
                          ("Bi mir puror.", "Bi aen puror do xemare.")})

    def test_partial_sale_and_a_dozen(self):
        boards = {t["Var ti kos puror?"]: t for t in self.scenes.values()
                  if "Var ti kos puror?" in t}
        partial = boards["Var mi mir puror."]
        self.assertEqual(partial["Xin kos puror?"], "Ke xin puror.")
        self.assertEqual(partial["Ha bi puror?"], "Bi kir puror.")
        self.assertEqual(boards["Var mi aen puror."]["Xin kos puror?"], "Xin dor puror.")

    def test_k_can_hide_the_second_r(self):
        self.assertEqual(seed_orders("kir", "krim"), ("kirrim", "kirrim", "kirim"))
        self.assertEqual(seed_orders("kir", "rim"), ("kirrim", "kirim", "kirim"))
        self.assertEqual(seed_orders("kir", "krim")[2], initial_kr("krim")[2])
        self.assertEqual(seed_orders("mir", "krim"), ("mirrim", "mirrim", "mirim"))
        self.assertEqual(seed_orders("mi", "krim"), ("mirim",) * 3)
        self.assertEqual(seed_orders("aen", "krim"), ("aenrim",) * 3)
        self.assertEqual((spell(2), spell(3), vocabulary()["plant.seed"]), ("kir", "mir", "rim"))
        for pair in (("vir", "renzo"), ("kir", "krimel"), ("", "rim")):
            with self.assertRaises(ValueError):
                seed_orders(*pair)
