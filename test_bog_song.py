import unittest

from bog_song import exchanges
from tense_trial import ENDINGS, HEADS, singer_orders


class BogSongTest(unittest.TestCase):
    def test_speaker_swap_and_reversed_teaching(self):
        self.assertEqual(exchanges("Meren", "Vela", "Brian"), (
            ("Xer tin ko ti?", "Xer tin Meren mi."),
            ("Kal ti le ko?", "Kal mi le Vela."),
            ("Xer tin ti ko?", "Xer tin mi Brian."),
        ))

    def test_singing_together_leaves_the_teacher_open(self):
        turns = exchanges(None, "Vela", "Meren", past=True)
        self.assertEqual(turns, (
            ("Xer tinas ko ti?", "Ke pespa mi."),
            ("Kalas ti le ko?", "Kalas mi le Vela."),
            ("Xer tinas ti ko?", "Xer tinas mi Meren."),
        ))
        known = exchanges("Vela", "Vela", "Meren", past=True)
        self.assertEqual(known[0][1], "Xer tinas Vela mi.")
        self.assertEqual(known[1:], turns[1:])

    def test_an_ending_can_hide_the_environment(self):
        self.assertIn("kal", HEADS)
        for ending in ENDINGS:
            self.assertEqual(singer_orders("kral", ending), ("kal", "kal" + ending, "kral" + ending))
        self.assertEqual(singer_orders("kril", "as"), ("kil", "kilas", "krilas"))
        self.assertEqual(singer_orders("krul", "as"), ("kul", "kulas", "krulas"))

    def test_other_codas_and_longer_words_keep_r(self):
        for stem in ("kran", "kal", "krarel", "krael", "kralas"):
            self.assertEqual(singer_orders(stem, "as"), (stem, stem + "as", stem + "as"))
