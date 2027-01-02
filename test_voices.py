import unittest

from ferry_trial import reply_orders
from tense_trial import ENDINGS, HEADS, ferry_form
from voices import exchanges, rhythm_clue
from vocabulary import vocabulary


class VoiceTest(unittest.TestCase):
    def test_name_revealed_after_singing_changes_only_the_reply(self):
        before = exchanges("Brian", "Vela")
        self.assertEqual(before, (
            ("Ha sel ti?", "Sel mi."),
            ("Ha pulum ti ko?", "Pulum mi Vela."),
            ("Ha kugilen ko?", "Ke pespa mi."),
        ))
        after = exchanges("Brian", "Vela", told=True)
        self.assertEqual(before[:2], after[:2])
        self.assertEqual(after[2], ("Ha kugilen ko?", "Kugilen Brian."))

    def test_hearing_a_reply_does_not_identify_it(self):
        heard = exchanges("Meren", None, past=True)
        self.assertEqual(heard, (
            ("Ha selas ti?", "Selas mi."),
            ("Ha pulumas ti ko?", "Ke pulumas mi."),
            ("Ha kugilenas ko?", "Ke pespa mi."),
        ))
        learned = exchanges("Meren", None, heard=False, told=True, past=True)
        self.assertEqual(learned[0][1], "Ke selas mi.")
        self.assertEqual(learned[1], heard[1])
        self.assertEqual(learned[2][1], "Kugilenas Meren.")
        self.assertEqual(exchanges("Meren", "Meren", past=True)[2], learned[2])
        with self.assertRaises(ValueError):
            exchanges("Meren", "Meren", heard=False)

    def test_singer_asks_in_first_person(self):
        self.assertEqual(rhythm_clue(), ("Ha pulum ti mi kia xegu?", "Kehon ti."))
        self.assertEqual(rhythm_clue(past=True), ("Ha pulumas ti mi kia xegu?", "Kehon ti."))
        stem = vocabulary()["memory.recognize"]
        self.assertIn(stem, HEADS)
        self.assertEqual([ferry_form(stem, e) for e in ENDINGS], ["pulumas", "pulumor", "pulumeth"])

    def test_early_assimilation_hides_a_possible_stem_contrast(self):
        self.assertEqual(reply_orders("pulum", "mi"), ("pulummi", "pulumi", "pulumi"))
        self.assertEqual(reply_orders("pulun", "mi"), ("pulunmi", "pulumi", "pulummi"))
        self.assertEqual(reply_orders("mun", "mi"), ("munmi", "mumi", "mummi"))
        self.assertEqual(reply_orders("mum", "mi"), ("mummi", "mumi", "mumi"))
        self.assertEqual(reply_orders("kugilen", "mi"), ("kugilenmi", "kugilemi", "kugilemmi"))
        for stem in ("pulum", "pulun", "kugilen", "mun", "mum"):
            self.assertEqual(reply_orders(stem, "ti"), (stem + "ti",) * 3)
        for stem in ("sel", "pulumas", "pulunas"):
            self.assertEqual(reply_orders(stem, "mi"), (stem + "mi",) * 3)
        for args in (("", "mi"), ("pulum mi", "mi"), ("pulun", "ni")):
            with self.assertRaises(ValueError):
                reply_orders(*args)
