import unittest

from ferry_trial import FIRE, compare, final_i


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
