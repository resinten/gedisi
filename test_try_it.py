import unittest

from ferry_trial import bench_orders
from tense_trial import ENDINGS, HEADS, ferry_form
from try_it import reports, requests
from vocabulary import vocabulary


class BenchTest(unittest.TestCase):
    def test_learner_asks_for_different_actions(self):
        self.assertEqual([line for _, line in requests()], [
            "Ha xer mel ti?", "Ha kelen mi?", "Ha kelen mi xemali?",
            "Ha pihes ti mi?", "Ha arul mi?",
        ])
        w = vocabulary()
        stem = w["action.attempt"]
        self.assertEqual(stem, w["handling.test"])
        self.assertNotEqual(stem, w["vessel.boat"])
        self.assertIn(stem, HEADS)
        self.assertEqual([ferry_form(stem, e) for e in ENDINGS],
                         ["kelenas", "kelenor", "keleneth"])

    def test_reports_leave_room_for_someone_elses_knot(self):
        cases = {}
        for line, question, answer in reports():
            row = cases.setdefault(line, {})
            self.assertNotIn(question, row)
            row[question] = answer
        unknown = "Ke pespa mi."
        for line, answers in (
            ("Arul mi.", (unknown, unknown, unknown)),
            ("Pihesas Meren mi.", (unknown, unknown, unknown)),
            ("Pihesas Meren mi. Ke kelenas mi.", ("Ke.", "Ke.", unknown)),
            ("Kelenas mi.", ("Ia.", unknown, unknown)),
            ("Kelenas mi. Ke xemalas mi kegil.", ("Ia.", "Ke.", unknown)),
            ("Kelenas mi xemali.", (unknown, unknown, "Ia.")),
            ("Xemalas mi kegil.", ("Ia.", "Ia.", unknown)),
            ("Xemalas mi kegil. Ke kelenas mi xemali.", ("Ia.", "Ia.", "Ke.")),
        ):
            self.assertEqual(cases[line], {
                "Ha kelenas Vela?": answers[0],
                "Ha xemalas Vela kegil?": answers[1],
                "Ha kelenas Vela xemali?": answers[2],
            })

    def test_copying_can_preserve_a_vowel_lost_later(self):
        self.assertEqual(bench_orders("klelon"), ("kelelon", "kolon", "kelon", "kelen"))
        self.assertEqual(bench_orders("klolon"), ("kololon", "kolon", "kolon", "kolon"))
        self.assertEqual(bench_orders("klalis"), ("kalalis", "kilis", "kalis", "kalas"))
        self.assertEqual(bench_orders("kleles"), ("keleles", "keles", "keles", "keles"))
        self.assertEqual(bench_orders("klen"), ("kelen",) * 4)

    def test_trial_excludes_diphthongs_and_modern_words(self):
        for stem in ("kelen", "kalen", "kleulon", "klaen", "klelon mi", "klelón", "plim"):
            with self.assertRaises(ValueError):
                bench_orders(stem)
