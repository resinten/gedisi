import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from pace import beats, practice


class PaceTest(unittest.TestCase):
    def test_repack_one_order_with_two_quiet_beats_per_cycle(self):
        for count, number in ((2, "kir"), (3, "mir")):
            self.assertEqual(beats(count), ("Var mi", number + " puror.", "", ""))
            self.assertEqual(beats(count, True), ("Var", "mi", "", "", number, "puror.", "", ""))
        with self.assertRaises(ValueError):
            beats(12)

    def listen(self, *replies):
        output = StringIO()
        with patch("builtins.input", side_effect=replies), patch("pace.sleep") as wait, redirect_stdout(output):
            practice(3)
        return output.getvalue(), [call.args[0] for call in wait.call_args_list]

    def test_slow_the_voice_for_one_repeat_only(self):
        output, times = self.listen("UYUS luma!", "Uyus", "Mir puror?")
        self.assertEqual(times, [0.75] * (4 + 8 + 4))
        self.assertEqual(output.count("Left   Var mi"), 2)
        self.assertEqual(output.count("Left   mir"), 1)
        self.assertTrue(output.endswith("Ia.\n"))

    def test_slow_the_table_then_the_voice(self):
        output, times = self.listen("Luma!", "Uyus luma!", "quit")
        self.assertEqual(times, [0.75] * 4 + [1.0] * (4 + 8))
        self.assertEqual(output.count("Right  mir puror."), 2)
        self.assertFalse(output.endswith("Ia.\n"))

    def test_only_matching_count_confirms(self):
        output, times = self.listen("Sel mi.", "Ke mofim mi.", "Mofim mi.", "Kir puror?", "Mir puror?")
        self.assertIn("Ha mofim ti?", output)
        self.assertIn("Ke.\n", output)
        self.assertEqual(output.count("Ia."), 1)
        self.assertTrue(output.endswith("Ia.\n"))
        self.assertEqual(times, [0.75] * 8)
