from contextlib import redirect_stdout
from io import StringIO
import runpy
import unittest
from unittest.mock import patch

from shares import seconds_rounds
from tense_trial import ENDINGS, HEADS, xer_overlaps
from vocabulary import vocabulary


class SecondsTest(unittest.TestCase):
    def test_desire_surplus_and_stock_can_change_separately(self):
        scenes = {}
        for scene, question, answer in seconds_rounds():
            self.assertTrue(question.startswith("Ha "))
            self.assertNotIn(question, scenes.setdefault(scene, {}))
            scenes[scene][question] = answer

        want = "Ha var ti xetal ponum?"
        spare = "Ha xetal ponum?"
        left = "Ha xin ponum?"
        first, claimed, changed, released, empty = scenes.values()
        self.assertEqual(first, {want: "Ke var mi xetal ponum.", spare: "Xetal ponum.",
                                 left: "Xin ponum."})
        self.assertEqual(claimed, first | {spare: "Ke xetal ponum."})
        self.assertEqual(changed, claimed | {want: "Var mi xetal ponum."})
        self.assertEqual(released, changed | {spare: "Xetal ponum."})
        self.assertEqual(empty, claimed | {left: "Ke xin ponum."})

    def test_repeat_replays_the_same_question_without_advancing_supper(self):
        turns = list(seconds_rounds())
        prompts = []
        answers = iter(reply for _, _, reply in turns)

        def respond(prompt):
            prompts.append(prompt.strip())
            return "UYUS!" if len(prompts) == 1 else next(answers)

        output = StringIO()
        with patch("sys.argv", ["shares.py", "--seconds"]), patch("random.shuffle"), \
                patch("builtins.input", side_effect=respond), redirect_stdout(output):
            runpy.run_module("shares", run_name="__main__")
        self.assertEqual(prompts, [turns[0][1]] + [q for _, q, _ in turns])
        self.assertTrue(output.getvalue().endswith("15 of 15 correct.\n"))

    def test_only_send_overlaps_with_spare_after_late_r_loss(self):
        w = vocabulary()
        self.assertIn(w["supply.spare"], HEADS)
        self.assertEqual(w["supply.spare"], w["meal.more"])
        self.assertEqual(w["motion.send"], "xer tal")
        overlaps = [("xer tal" + e, "xetal" + e) for e in ("", *ENDINGS)]
        self.assertEqual(xer_overlaps(("xer",)), ([], overlaps, overlaps))
        self.assertEqual(xer_overlaps(("xe", "ri")), ([], [], overlaps))
        with self.assertRaises(ValueError):
            xer_overlaps(("xe",))
