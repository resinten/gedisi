import unittest
from gedisi import LIMIT, BreadStall, Lodging, Request, Supply, dozenal, parse, spell


class FieldTest(unittest.TestCase):
    def test_all_numbers(self):
        for n in range(LIMIT):
            self.assertEqual(parse(spell(n)), n)
            self.assertEqual(int(dozenal(n), 12), n)

    def test_examples(self):
        for n, text in [(0, "pakum"), (1, "aen"), (2, "kir"), (3, "mir"),
                        (4, "mila"), (12, "dor"), (13, "dor aen"),
                        (47, "mir dor gam"), (144, "sul"), (1728, "bel"),
                        (2026, "bel kir sul dech")]:
            self.assertEqual(spell(n), text)

    def test_invalid(self):
        for s in ["", "aen dor", "mir kir", "dor sul", "dor dor", "pakum kir"]:
            with self.assertRaises(ValueError):
                parse(s)
        for n in [-1, LIMIT, True, 1.2]:
            with self.assertRaises(ValueError):
                spell(n)

    def test_hearth_exchange(self):
        self.assertEqual(Lodging("sleep", "house", "you", question=True).render(),
                         "Ha karil ti in dom?")
        self.assertEqual(Lodging("reside", "house", "you", question=True).render(),
                         "Ha xin ti in dom?")
        self.assertEqual(Lodging("reside", "house", negative=True).render(),
                         "Ke xin mi in dom.")
        self.assertEqual(Lodging("sleep", "tent").render(), "Karil mi in ro.")
        self.assertEqual(Lodging("reside", "tent").render(), "Xin mi in ro.")
        self.assertEqual(Lodging("sleep", "house", "you", True, True).render(),
                         "Ha ke karil ti in dom?")

    def test_lodging_contrasts(self):
        lines = {Lodging(activity, place, person, question, negative).render()
                 for activity in ("sleep", "reside")
                 for place in ("tent", "house")
                 for person in ("I", "you")
                 for question in (True, False)
                 for negative in (True, False)}
        self.assertEqual(len(lines), 32)
        with self.assertRaises(KeyError):
            Lodging("own", "house").render()

    def test_supply(self):
        self.assertEqual(Supply("firewood", "landing fire").render(),
                         "Ha pas ti axom do lirmali?")
        self.assertEqual(Supply("firewood", giver="I", question=False).render(),
                         "Pas mi axom.")
        self.assertEqual(Supply("water").render(), "Ha pas ti mer?")
        self.assertEqual(Supply("tile", "Two Oar").render(),
                         "Ha pas ti kora do kir peyam?")
        with self.assertRaises(KeyError):
            Supply("firewood", "your obligation").render()

    def test_exchange(self):
        self.assertEqual(Request("loaf", 3, "you", True).render(), "Ha var ti mir puror?")
        self.assertEqual(Request("loaf", 2).render(), "Var mi kir puror.")
        self.assertEqual(Request("water", negative=True).render(), "Ke var mi mer.")
        self.assertEqual(Request("tent", 13, "you", True, True).render(), "Ha ke var ti dor aen ro?")
        with self.assertRaises(ValueError):
            Request("water", 2).render()


class BreadStallTest(unittest.TestCase):
    def test_five_loaves(self):
        stall = BreadStall(offered=2, held=3)
        self.assertEqual(stall.exchange(for_sale=False),
                         ("Ha bi puror?", "Bi fen puror."))
        self.assertEqual(stall.exchange(for_sale=True),
                         ("Ha bi puror do xemare?", "Bi kir puror do xemare."))
        self.assertEqual(Request("loaf", 3).render(), "Var mi mir puror.")
        with self.assertRaises(ValueError):
            stall.sell(3)
        sold_out = stall.sell(2)
        self.assertEqual(sold_out.exchange(for_sale=True)[1], "Ke bi puror do xemare.")
        self.assertEqual(sold_out.exchange(for_sale=False)[1], "Bi mir puror.")
        self.assertEqual(stall, BreadStall(2, 3))

    def test_same_board_different_answers(self):
        for offered in range(6):
            stall = BreadStall(offered, 5 - offered)
            self.assertEqual(stall.exchange(for_sale=False)[1], "Bi fen puror.")
            for count in range(1, 6):
                if count <= offered:
                    self.assertEqual(stall.sell(count), BreadStall(offered - count, 5 - offered))
                else:
                    with self.assertRaises(ValueError):
                        stall.sell(count)

    def test_empty_board_and_dozens(self):
        self.assertEqual(BreadStall(0, 0).exchange(for_sale=False)[1], "Ke bi puror.")
        stall = BreadStall(12, 1)
        self.assertEqual(stall.exchange(for_sale=False)[1], "Bi dor aen puror.")
        self.assertEqual(stall.exchange(for_sale=True)[1], "Bi dor puror do xemare.")
        for count in [True, -1, 0, 1.5, 13]:
            with self.assertRaises(ValueError):
                stall.sell(count)
        for pair in [(-1, 2), (2, -1), (True, 1), (1, 2.5), (LIMIT - 1, 1)]:
            with self.assertRaises(ValueError):
                BreadStall(*pair)
