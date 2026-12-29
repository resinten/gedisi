import unittest

from ferry_trial import FIRE, compare, ending_orders, final_i


class FerryTrial(unittest.TestCase):
    def test_initial_fits(self):
        for word, expected in [(("li", "ri"), "lir"), (("me", "ri"), "mer"),
                               (("di", "li"), "dil")]:
            self.assertEqual(final_i(word), expected)

    def test_controls(self):
        for word in [("mi", "la"), ("ge", "di", "si"), ("li", "ri", "ven"),
                     ("ti", "bi"), ("lir",), ("kir",), ("mir",)]:
            self.assertEqual(final_i(word), "".join(word))

    def test_fire_exposes_overprediction(self):
        # A prediction under the hypothetical rule, never a spelling correction.
        self.assertEqual(final_i(FIRE), "mal")

    def test_order(self):
        self.assertEqual(compare(), {"compound first": "lirimali",
                                     "loss first": "lirmal",
                                     "short roots": "lirmali"})

    def test_ending_orders(self):
        # The reversive is a control. Only the three nouns merge with stems.
        self.assertEqual(ending_orders(), {
            "tal+i": ("tal", "tali"),
            "mel+i": ("mel", "meli"),
            "xer+i": ("xer", "xeri"),
            "tal+en": ("talen", "talen"),
        })
