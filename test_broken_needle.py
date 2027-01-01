import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from broken_needle import practice, rounds


class NeedleLessonTest(unittest.TestCase):
    def test_reporting_a_break_does_not_name_the_borrower(self):
        answers = dict(rounds())
        self.assertEqual(answers["Say the needle is cold."], "pim ku.")
        self.assertEqual(answers["Report the break. Leave the cause open."], "pilim ku.")
        self.assertEqual(answers["You snapped it. Say you did."], "pilim mi ku.")
        self.assertEqual(answers["They ask who broke it. You don't know."], "ke pespa mi.")

    def test_identity_and_usefulness_can_vary_independently(self):
        answers = {p.split(".")[0]: a for p, a in rounds() if "Same needle?" in p}
        self.assertEqual(answers, {
            "The original, sews this hem": "xus ku. arul ku.",
            "The original, eye too small": "xus ku. ke arul ku.",
            "The spare, sews this hem": "tir ku. arul ku.",
            "The spare, eye too small": "tir ku. ke arul ku.",
        })

    def test_terms_and_perspective(self):
        turns = list(rounds())
        self.assertEqual([a for p, a in turns if "pieces" in p], ["ha koyis mi aen ku?"])
        self.assertEqual({p.split(".")[0]: a for p, a in turns if "State the debt" in p},
                         {"Borrower": "koyis mi aen ku.", "Lender": "koyis ti aen ku."})
        self.assertEqual([a for p, a in turns if "loan until dusk" in p], ["ia."])
        self.assertEqual([a for p, a in turns if "agreed replacement" in p], ["ke."])

    def test_two_answers_and_correction(self):
        prompts = [("Same needle? Will it work?", "tir ku. arul ku.")] * 3
        output = StringIO()
        with patch("broken_needle.rounds", return_value=prompts), redirect_stdout(output), \
                patch("builtins.input", side_effect=["TIR ku arul ku", "Tir ku.", "quit"]):
            practice()
        self.assertEqual(output.getvalue().splitlines()[-2:], ["Right!", "Tir ku. Arul ku."])
