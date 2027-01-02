import unittest

from ferry_trial import SEA
from tense_trial import HEADS, attachment, collisions, inventory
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
