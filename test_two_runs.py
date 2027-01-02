import unittest

from ferry_trial import island_orders
from two_runs import rounds
from vocabulary import vocabulary


class TwoRunsTest(unittest.TestCase):
    def test_switching_speakers_keeps_the_boat(self):
        (_, first), (_, swapped), *_ = rounds()
        self.assertEqual(dict(first), {
            "Ha tal kia kalen do kilom?": "Tu kalen.",
            "Ha tal rol kalen do kia?": "Do kilom.",
            "Ha tal kia kalen do tale xir?": "Rol kalen.",
            "Ha tal tu kalen do kia?": "Do tale xir.",
        })
        self.assertEqual(dict(swapped)["Ha tal kia kalen do kilom?"], "Rol kalen.")
        self.assertEqual(dict(swapped)["Ha tal tu kalen do kia?"], "Do kilom.")

    def test_moving_the_queue_does_not_change_the_runs(self):
        carts = [dict(turns) for _, turns in list(rounds())[2:]]
        self.assertEqual(len(carts), 4)
        for sea, fire in zip(carts[:2], carts[2:]):
            self.assertEqual(sea.pop("Xotan kia?"), "In Lir Xir.")
            self.assertEqual(fire.pop("Xotan kia?"), "In Mali Xir.")
            self.assertEqual(sea, fire)
            self.assertEqual(len(sea), 4)
        self.assertEqual(carts[0]["Ha tal tu xotan do kia?"], "Do Mali Xir.")
        self.assertEqual(carts[1]["Ha tal tu xotan do kia?"], "Do Lir Xir.")

    def test_rounding_early_merges_island_and_burn(self):
        self.assertEqual(island_orders("klim"), ("kilim", "kolom", "kilom"))
        self.assertEqual(island_orders("klom"), ("kolom",) * 3)
        self.assertEqual(island_orders("klim")[2], vocabulary()["land.island"])
        self.assertEqual(island_orders("plim"), ("pilim", "polom", "pilom"))
        self.assertEqual(island_orders("plim")[0], vocabulary()["action.break"])

    def test_only_final_im_changes(self):
        self.assertEqual(island_orders("klir"), ("kilir",) * 3)
        self.assertEqual(island_orders("plam"), ("palam",) * 3)
        for bad in ("kl", "kleum", "plim ti", "klimel", "kilom", "lir"):
            with self.assertRaises(ValueError):
                island_orders(bad)
