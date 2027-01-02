import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from names import Visitor, practice


class NameTest(unittest.TestCase):
    def play(self, visitors, parcel, *answers):
        output = StringIO()
        with patch("builtins.input", side_effect=answers), redirect_stdout(output):
            practice("McKay Lee", visitors, parcel)
        return output.getvalue()

    def test_familiar_name_is_not_a_handoff(self):
        pair = (Visitor("Aelir", "Aelir", "red"), Visitor("Oelir", "Vela", "blue"))
        questions = ["Mun ti?", "Ha kelus mi kia mun?"] * 2
        for order, side, wrong in ((pair, "right", "left"), (pair[::-1], "left", "right")):
            result = self.play(order, "blue", "Mun ko?", *questions, wrong, side, "Oelir", "vela!")
            self.assertIn("Is mi McKay Lee.", result)
            self.assertIn("Try Mun ti?", result)
            self.assertIn("Keep the bread", result)
            self.assertIn("Try Vela", result)
            self.assertIn("Oelir takes the bread", result)
            self.assertEqual(result.count("takes the bread"), 1)

    def test_identical_names_and_calls_still_need_the_matching_cloth(self):
        pair = (Visitor("Brian", "Brian", "red"), Visitor("Brian", "Brian", "blue"))
        questions = ["mun ti", "ha kelus mi kia mun"] * 2
        result = self.play(pair, "red", *questions, "right", "quit")
        self.assertIn("Keep the bread", result)
        self.assertNotIn("takes the bread", result)
        result = self.play(pair, "red", *questions, "left", "Brian")
        self.assertIn("Brian takes the bread", result)
