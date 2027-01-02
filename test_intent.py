import unittest

from ferry_trial import negative_orders
from intent import call_turns, scenes
from tense_trial import ENDINGS, HEADS, ferry_form
from vocabulary import vocabulary


class IntentTest(unittest.TestCase):
    def test_saying_a_name_without_calling_someone_over(self):
        practice = dict(call_turns("Vela", None, "Vela", apologize=True))
        self.assertEqual(practice, {
            "Ha kelusas ti mun mi?": "Kelusas mi mun ti.",
            "Ha varas ti kelus mi?": "Lufe. Ke varas mi kelus ti.",
            "Ha kugilenas ko?": "Kugilenas Vela.",
        })
        whistle = dict(call_turns(None, None, "Vela", apologize=True))
        self.assertEqual(whistle, practice | {"Ha kelusas ti mun mi?": "Ke kelusas mi mun ti."})

    def test_same_whistle_different_people(self):
        wrong = dict(call_turns(None, "Meren", "Vela", apologize=True))
        self.assertEqual(wrong["Ha varas ti kelus ko?"], "Varas mi kelus Meren.")
        self.assertEqual(wrong["Ha kugilenas ko?"], "Kugilenas Vela.")
        right = dict(call_turns(None, "Meren", "Meren", apologize=True))
        self.assertEqual(right, wrong | {
            "Ha varas ti kelus mi?": "Lufe. Varas mi kelus ti.",
            "Ha kugilenas ko?": "Kugilenas Meren.",
        })

    def test_apology_does_not_decide_intent(self):
        for _, facts, _ in scenes():
            plain = dict(call_turns(*facts))
            self.assertTrue(all(q.startswith("Ha ") and q.count("Ha ") == 1 for q in plain))
            q = "Ha varas ti kelus mi?"
            self.assertEqual(dict(call_turns(*facts, apologize=True)), plain | {q: "Lufe. " + plain[q]})

    def test_sorry_uses_ordinary_weak_vowel_endings(self):
        stem = vocabulary()["courtesy.sorry"]
        self.assertIn(stem, HEADS)
        self.assertEqual([ferry_form(stem, e) for e in ENDINGS], ["lufas", "lufor", "lufeth"])

    def test_late_merger_can_erase_negation(self):
        self.assertEqual(negative_orders(("klus",)), ("kekelus", "kekelus", "kelus"))
        for word in ("ke.lus", "ke.lu.sas", "ke.mel", "ke.len"):
            positive = word.replace(".", "")
            self.assertEqual(negative_orders(tuple(word.split("."))),
                             ("ke" + positive, positive, positive))
        for word in ("ku.gi.len", "va.ras", "kel", "ka.len"):
            self.assertEqual(negative_orders(tuple(word.split("."))),
                             ("ke" + word.replace(".", ""),) * 3)
        for word in ((), ("",), ("ke lus",), ("kl",)):
            with self.assertRaises(ValueError):
                negative_orders(word)
