import unittest

from ferry_trial import knot_trial
from supper import basket_rounds
from tense_trial import ENDINGS, HEADS, ferry_form
from vocabulary import vocabulary


class SecondKnotTest(unittest.TestCase):
    def test_changing_one_fact_changes_one_reply(self):
        scenes = {}
        for clue, question, answer in basket_rounds():
            scenes.setdefault(clue, {})[question] = answer
        self.assertEqual(len(scenes), 6)
        first, *rest = scenes.values()
        self.assertEqual(first, {
            "Ha xer tal ko pazos?": "Xer tal Brian pazos.",
            "Ha xom ko pazos?": "Xom mi pazos.",
            "Pazos do ko?": "Do ti.",
            "Xemali do ko?": "Do ti.",
        })
        expected = first.copy()
        changes = [
            ("Xemali do ko?", "Do Vela."),
            ("Ha xom ko pazos?", "Xom ti pazos."),
            ("Ha xer tal ko pazos?", "Xer tal mi pazos."),
            ("Pazos do ko?", "Do Brian."),
            ("Xemali do ko?", "Ke pespa mi."),
        ]
        for answers, (question, reply) in zip(rest, changes, strict=True):
            expected[question] = reply
            self.assertEqual(answers, expected)

    def test_fastening_and_share_can_have_the_same_name(self):
        w = vocabulary()
        self.assertEqual(w["meal.set_aside"], w["cord.knot"])
        self.assertEqual(w["food.tree_fruit"], "kegil")
        self.assertNotEqual(w["food.tree_fruit"], w["speech.ask"])
        tie, trade = w["handling.tie"], w["exchange.trade"]
        self.assertIn(tie, HEADS)
        for ending in ENDINGS:
            self.assertNotEqual(ferry_form(tie, ending), ferry_form(trade, ending))

    def test_noun_timing_and_vowel_quality_are_distinct_proposals(self):
        for word, base, expected in (
            ("xe.ma.li", "xemal", ("xemal", "xemali", "xemali")),
            ("xe.ma.ri", "xemar", ("xemar", "xemari", "xemari")),
            ("ke.wi.ri", "kewir", ("kewir", "kewir", "kewiri")),
            ("me.wi.ri", None, ("mewir",) * 3),
            ("ka.fi.li", None, ("kafil",) * 3),
            ("ma.li", None, ("mal", "mali", "mal")),
            ("li.ri", None, ("lir",) * 3),
        ):
            self.assertEqual(knot_trial(tuple(word.split(".")), base=base), expected)

    def test_never_infer_a_boundary_or_drop_stressed_i(self):
        self.assertEqual(knot_trial(("ke", "wi", "ri")), ("kewir",) * 3)
        self.assertEqual(knot_trial(("ke", "wi", "rí")), ("kewirí",) * 3)
        self.assertEqual(knot_trial(("mia", "li")), ("mial",) * 3)
        self.assertEqual(knot_trial(("pa", "si"), base="pas"), ("pasi",) * 3)
        with self.assertRaises(ValueError):
            knot_trial(("xe", "ma", "li"), base="xemar")
