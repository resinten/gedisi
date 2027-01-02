import unittest

from ferry_trial import SEA
from gedisi import spell
from tense_trial import (
    ENDINGS, HEADS, attachment, collisions, drop_vowel, ferry_form,
    future_orders, inventory, stem_trial,
)
from vocabulary import vocabulary


class TimeTrial(unittest.TestCase):
    def test_head_sources(self):
        stems, words = inventory()
        self.assertFalse(HEADS - set(vocabulary().values()))
        self.assertTrue({"pesor", "kulor", "pas", "xolor", "xaher"} <= stems)
        self.assertTrue({"puror", "levas", "teras", "kavas"} <= words)
        self.assertFalse(collisions(stems, words))

    def test_whole_stem_can_already_rhyme(self):
        self.assertEqual(collisions({"pas"}, {"pas", "pasas"}), {"pasas": ["pas+as"]})
        self.assertEqual(collisions({"kul", "kulor"}, {"kulor"}), {"kulor": ["kul+or"]})

    def test_competing_parses_even_without_an_existing_word(self):
        self.assertEqual(collisions({"tal", "tala"}, set(), ("as", "s")),
                         {"talas": ["tal+as", "tala+s"]})

    def test_early_attachment_shelters_the_vowel(self):
        self.assertEqual(attachment(SEA, "as"), ("lirias", "liras"))
        self.assertEqual(attachment(("lir",), "as"), ("liras", "liras"))
        self.assertEqual(attachment(("a", "xom"), "or"), ("axomor", "axomor"))

    def test_liking_and_wanting_stay_distinct(self):
        w = vocabulary()
        self.assertEqual(w["attitude.like"], "xabar")
        self.assertEqual(w["desire.want"], "var")
        self.assertIn(w["attitude.like"], HEADS)
        self.assertEqual(w["duty.choice"], w["duty.course"])

    def test_weak_final_i_can_hide_the_difference_in_every_tense(self):
        short, wide = stem_trial(("xa", "ba", "ri"))
        self.assertEqual(short, ("xabari", "xabaras", "xabaror", "xabareth"))
        self.assertEqual(wide, ("xabar", *short[1:]))
        self.assertEqual(stem_trial(("xa", "bar")), [wide, wide])

    def test_final_stress_keeps_the_vowel_in_both_trials(self):
        stressed = ("xabarí", "xabarí as", "xabarí or", "xabarí eth")
        self.assertEqual(stem_trial(("xa", "ba", "rí")), [stressed, stressed])

    def test_contracted_heads_and_stress(self):
        for stem, forms in (("pespa", ["pespas", "pespor", "pespeth"]),
                            ("pelu", ["pelas", "pelor", "peleth"]),
                            ("tibi", ["tibas", "tibor", "tibeth"]),
                            ("bi", ["bi as", "bi or", "bi eth"])):
            with self.subTest(stem=stem):
                self.assertEqual([ferry_form(stem, e) for e in ENDINGS], forms)
        self.assertEqual(ferry_form("pespá", "eth"), "pespá eth")
        self.assertEqual(ferry_form("pespa\u0301", "eth"), "pespá eth")
        self.assertEqual(ferry_form("teu", "eth"), "teu eth")

    def test_future_retains_v_only_after_or(self):
        for stem in ("kulor", "pesor", "xolor"):
            self.assertEqual(ferry_form(stem, "or"), stem + "vor")
            self.assertEqual(ferry_form(stem, "as"), stem + "as")
        self.assertEqual(ferry_form("pas", "as"), "pasas")
        self.assertEqual(ferry_form("pas", "or"), "pasor")
        self.assertEqual(ferry_form("tal", "eth"), "taleth")

    def test_holding_and_guarding(self):
        stems, _ = inventory()
        self.assertEqual({s for s in stems if ferry_form(s, "or") == s + "vor"},
                         {"kulor", "pesor", "xolor"})
        self.assertEqual(ferry_form("xom", "or"), "xomor")
        self.assertEqual(ferry_form("pesor", "eth"), "pesoreth")
        self.assertEqual(ferry_form("pespa", "or"), "pespor")

    def test_bread_count_and_past_existential(self):
        stems, words = inventory()
        self.assertEqual(collisions(stems, words, join=drop_vowel),
                         {spell(9): ["bi+as"]})
        self.assertFalse(collisions(stems, words, join=ferry_form))
        self.assertNotEqual(ferry_form("bi", "as").replace(" ", ""), spell(9))

    def test_call_requires_a_single_head_and_known_ending(self):
        for stem, ending in (("", "or"), ("xer pespa", "as"), ("pespa", "aseth")):
            with self.assertRaises(ValueError):
                ferry_form(stem, ending)

    def test_future_shortening_can_feed_elision(self):
        self.assertEqual(future_orders("tibi"), ("tibivor", "tibor", "tibior"))
        self.assertEqual(future_orders("pespa"), ("pespavor", "pespor", "pespaor"))
        self.assertEqual(future_orders("rekam"), ("rekamvor", "rekamor", "rekamor"))
        self.assertEqual(future_orders("bi"), ("bi vor", "bi or", "bi or"))
        self.assertEqual(future_orders("kulor"), ("kulorvor",) * 3)
        self.assertEqual(future_orders("tibí"), ("tibí vor", "tibí or", "tibí or"))
