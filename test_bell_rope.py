import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from bell_rope import practice, rounds


class BellRopeTest(unittest.TestCase):
    def test_agreement_tracks_the_event_and_switches_the_speaker(self):
        cases = {}
        for turn in rounds():
            if len(turn) != 3 or turn[1][1] == "Ke.":
                continue
            ask, agreement, check = turn
            self.assertEqual(ask[1], "Do kia?")
            cue = agreement[0].split(".")[0]
            cases[cue, check[0].split(".")[0]] = (agreement[1], check[1])
        bell = "Kemel mi tu do levas."
        friend = "Kemel mi tu do moken ti."
        self.assertEqual(cases, {
            ("Do levas", "The bell rings first"): (bell, "Ke."),
            ("Do levas", "Your friend returns before the bell"): (bell, "Ia."),
            ("Do moken mi", "The bell rings first"): (friend, "Ia."),
            ("Do moken mi", "Your friend returns before the bell"): (friend, "Ke."),
        })

    def test_refusal_and_coming_at_the_bell(self):
        declined, coming, *_ = rounds()
        self.assertEqual([answer for _, answer in declined], ["Do kia?", "Ke.", "Ke."])
        self.assertTrue(coming[0][0].startswith("Tes tu in levas!"))
        self.assertEqual([answer for _, answer in coming], ["Ia.", "Ke."])

    def test_correction_keeps_the_two_people_distinct(self):
        output = StringIO()
        with patch("bell_rope.shuffle", lambda turns: turns.reverse()), \
                patch("builtins.input", side_effect=["DO KIA", "Kemel mi tu do moken mi.", "quit"]), \
                redirect_stdout(output):
            practice()
        self.assertEqual(output.getvalue().splitlines()[-2:], ["Right!", "Kemel mi tu do moken ti."])
