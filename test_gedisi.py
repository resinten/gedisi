import unittest
from gedisi import (LIMIT, BreadPayment, BreadQuote, BreadStall, Lodging, Request,
                    Supply, Temperature, camp_reply, dozenal, parse, spell)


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

    def test_shelf_requests(self):
        self.assertEqual(Request("bowl").render(), "Var mi penel.")
        self.assertEqual(Request("bowl", condition="clean").render(), "Var mi ijar penel.")
        self.assertEqual(Request("bowl", 1, condition="clean").render(),
                         "Var mi aen ijar penel.")
        offer = Request("towel", 12, "you", question=True, condition="dry")
        self.assertEqual(offer.render(), "Ha var ti dor xolor xusem?")
        self.assertEqual(camp_reply(offer, "Ke.").render(), "Ke var mi dor xolor xusem.")
        self.assertEqual(camp_reply(offer, "Ia.").render(), "Var mi dor xolor xusem.")
        for item, condition in [("bowl", "wash"), ("towel", ""), ("water", "clean")]:
            with self.assertRaises(ValueError):
                Request(item, condition=condition).render()

    def test_blanket_offer_keeps_the_condition(self):
        offer = Request("blanket", 2, "you", question=True, condition="dry")
        self.assertEqual(offer.render(), "Ha var ti kir xolor mimon?")
        self.assertEqual(camp_reply(offer, "Ia.").render(), "Var mi kir xolor mimon.")
        self.assertEqual(Request("towel", condition="wet").render(), "Var mi pedul xusem.")
        for condition in ("weigh", "wet heavy"):
            with self.assertRaises(ValueError):
                Request("blanket", condition=condition).render()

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


class CampTest(unittest.TestCase):
    cold = Temperature("cold", "you", question=True)
    blanket = Request("blanket", speaker="you", question=True)

    def test_two_independent_answers(self):
        self.assertEqual(self.cold.render(), "Ha pim ti?")
        self.assertEqual(self.blanket.render(), "Ha var ti mimon?")
        for first, feeling in [("Ia.", "Pim mi."), ("Ke.", "Ke pim mi.")]:
            for second, want in [("Ia.", "Var mi mimon."), ("Ke.", "Ke var mi mimon.")]:
                self.assertEqual(camp_reply(self.cold, first).render(), feeling)
                self.assertEqual(camp_reply(self.blanket, second).render(), want)

    def test_thanks_preserves_the_answer(self):
        for answer in ("Ia.", "Ke."):
            self.assertEqual(camp_reply(self.blanket, answer + " Tapa!"),
                             camp_reply(self.blanket, answer))

    def test_subject_and_polarity(self):
        brick = Temperature("cold", "brick", question=True)
        self.assertEqual(brick.render(), "Ha pim piles?")
        self.assertEqual(camp_reply(brick, "Ia.").render(), "Pim piles.")
        self.assertEqual(camp_reply(brick, "Ke.").render(), "Ke pim piles.")
        self.assertEqual(Temperature("warm", "brick").render(), "Mimos piles.")
        self.assertEqual(Temperature("cold", "you", True, True).render(), "Ha ke pim ti?")

    def test_keep_the_count(self):
        offer = Request("blanket", 2, "you", True)
        self.assertEqual(camp_reply(offer, "Ia.").render(), "Var mi kir mimon.")

    def test_no_guessing(self):
        for line in (Temperature("cold"), Temperature("cold", "you", True, True),
                     Temperature("cold", question=True), Request("blanket", question=True)):
            with self.subTest(line=line), self.assertRaises(ValueError):
                camp_reply(line, "Ia.")
        for answer in ("Tapa!", "Ia?", "", "Ke. Ia."):
            with self.subTest(answer=answer), self.assertRaises(ValueError):
                camp_reply(self.blanket, answer)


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


class BreadQuoteTest(unittest.TestCase):
    def test_price_check(self):
        each = BreadQuote.hear("Aen puror, kir kavas.", loaves=3)
        lot = BreadQuote.hear("Mir puror rufa, kir kavas.", loaves=3)
        self.assertEqual(each, BreadQuote(3, 2, "each"))
        self.assertEqual(lot, BreadQuote(3, 2, "lot"))
        self.assertEqual(each.confirm(), "Mir puror rufa, xal kavas?")
        self.assertEqual(lot.confirm(), "Mir puror rufa, kir kavas?")
        self.assertEqual(BreadQuote(3, 6, "lot").confirm(), each.confirm())

    def test_dozen_at_two(self):
        each = BreadQuote.hear("aen puror kir kavas", loaves=12)
        lot = BreadQuote.hear("dor puror rufa kir kavas", loaves=12)
        self.assertEqual((each.total, lot.total), (24, 2))
        self.assertEqual(each.confirm(), "Dor puror rufa, kir dor kavas?")
        self.assertEqual(lot.confirm(), "Dor puror rufa, kir kavas?")

    def test_keep_rate_even_when_totals_match(self):
        for n in (1, 2, 12, 13, 144):
            for price in (1, 2, 12, 13):
                for basis in ("each", "lot"):
                    quote = BreadQuote(n, price, basis)
                    self.assertEqual(BreadQuote.hear(quote.render(), loaves=n), quote)
        self.assertEqual(BreadQuote(LIMIT - 1, 2, "lot").total, 2)

    def test_no_guessing(self):
        for text in ("Kir kavas.", "Mir puror, kir kavas.", "Kir puror rufa, kir kavas.",
                     "Mir puror rufa, kir kavas?", "Aen puror, kir puror.",
                     "Aen puror, kavas.", "Aen puror, pakum kavas."):
            with self.subTest(text=text), self.assertRaises(ValueError):
                BreadQuote.hear(text, loaves=3)
        for args in [(True, 1, "lot"), (0, 2, "each"), (3, 1.5, "lot"),
                     (3, 2, ""), (144, 144, "each")]:
            with self.assertRaises(ValueError):
                BreadQuote(*args)


class BreadPaymentTest(unittest.TestCase):
    lot = BreadQuote(3, 2, "lot")

    def test_four_coins_home_either_way(self):
        exact = BreadPayment(self.lot, handed=2)
        change = BreadPayment(self.lot, handed=6, received=4)
        self.assertEqual((exact.balance, change.balance), (0, 0))
        self.assertEqual(exact.render(), ("Pas mi kir kavas do ti.", "Lanem mi kir kavas."))
        self.assertEqual(change.render(), ("Pas mi xal kavas do ti.",
                                           "Pas ti mila kavas do mi.", "Lanem mi kir kavas."))

    def test_who_still_owes(self):
        self.assertEqual(BreadPayment(self.lot).render(), ("Koyis mi kir kavas.",))
        self.assertEqual(BreadPayment(self.lot, 1).render()[-1], "Koyis mi aen kavas.")
        self.assertEqual(BreadPayment(self.lot, 6).render(),
                         ("Pas mi xal kavas do ti.", "Koyis ti mila kavas."))
        short = BreadPayment(self.lot, 6, 3)
        self.assertEqual(short.balance, -1)
        self.assertEqual(short.render(), ("Pas mi xal kavas do ti.",
                                          "Pas ti mir kavas do mi.", "Koyis ti aen kavas."))

    def test_unit_price_in_dozens(self):
        quote = BreadQuote.hear("Aen puror, kir kavas.", loaves=12)
        self.assertEqual(BreadPayment(quote, 36, 12).render(),
                         ("Pas mi mir dor kavas do ti.", "Pas ti dor kavas do mi.",
                          "Lanem mi kir dor kavas."))

    def test_invalid_counts(self):
        for pair in [(-1, 0), (True, 0), (6, False), (6, -1), (6, 3.5), (2, 3), (LIMIT, 0)]:
            with self.subTest(pair=pair), self.assertRaises(ValueError):
                BreadPayment(self.lot, *pair)


class ChangeGiftTest(unittest.TestCase):
    short = BreadPayment(BreadQuote(3, 2, "lot"), handed=6, received=3)

    def test_same_till_different_obligations(self):
        thanks = self.short.hear_gift(buyer="Tapa!", baker="Ia.")
        gift = self.short.hear_gift(buyer="Aen kavas. Pasi.", baker="Ia. Tapa!")
        self.assertEqual(thanks.balance, -1)
        self.assertEqual(gift.balance, 0)
        self.assertEqual(thanks.render()[-1], "Koyis ti aen kavas.")
        self.assertEqual(gift.render(), thanks.render()[:2] + (
            "Aen kavas. Pasi.", "Lanem mi kir kavas."))
        self.assertEqual((gift.handed, gift.received, gift.gift), (6, 3, 1))

    def test_wait_for_the_baker(self):
        for reply in ("", "Ke.", "Ke. Tapa!", "Tapa!", "Pasi?"):
            with self.subTest(reply=reply):
                self.assertEqual(self.short.hear_gift(buyer="Aen kavas. Pasi.", baker=reply),
                                 self.short)

    def test_one_coin_given_one_still_owed(self):
        payment = BreadPayment(self.short.quote, handed=6, received=2)
        result = payment.hear_gift(buyer="Aen kavas. Pasi.", baker="Ia.")
        self.assertEqual(result.render()[-1], "Koyis ti aen kavas.")
        self.assertEqual(result.balance, -1)

    def test_give_only_part_of_the_change(self):
        payment = BreadPayment(BreadQuote(3, 2, "each"), handed=20)
        result = payment.hear_gift(buyer="Dor kavas. Pasi.", baker="Ia.")
        self.assertEqual(result.gift, 12)
        self.assertEqual(result.render()[-1], "Koyis ti kir kavas.")
        with self.assertRaises(ValueError):
            result.hear_gift(buyer="Aen kavas. Pasi.", baker="Ia.")

    def test_no_inferred_gifts(self):
        for line in ("Aen kavas. Pasi?", "Aen kavas.", "Pasi.", "Ke. Aen kavas. Pasi.",
                     "Kir kavas. Pasi.", "Pakum kavas. Pasi.", "Aen puror. Pasi."):
            with self.subTest(line=line), self.assertRaises(ValueError):
                self.short.hear_gift(buyer=line, baker="Ia.")
        with self.assertRaises(ValueError):
            self.short.hear_gift(buyer="Aen kavas. Pasi.", baker="Ia?")
        for handed, gift in [(1, 1), (2, 1), (3, True), (3, -1), (3, 0.5), (3, 2)]:
            with self.subTest(handed=handed, gift=gift), self.assertRaises(ValueError):
                BreadPayment(self.short.quote, handed=handed, gift=gift)
