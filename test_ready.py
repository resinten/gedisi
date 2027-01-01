import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from ready import practice


class ReadyTest(unittest.TestCase):
    def play(self, crew_first, *lines):
        output = StringIO()
        with patch("builtins.input", side_effect=lines), redirect_stdout(output):
            practice(crew_first)
        return output.getvalue().splitlines()[3:]

    def test_two_orders_and_explicit_recheck(self):
        for first, crew, bag in ((True, "Ia.", "Ke velen."), (False, "Ke velen.", "Ia.")):
            replies = self.play(first, "Ha velen ni?", "Ha velen mahar tu kewar?",
                                "Ha velen ni tu kewar?", "quit")
            self.assertEqual(replies, [crew, bag, crew])

    def test_a_wait_changes_the_answer_to_the_same_question(self):
        for first, ask in ((True, "Ha velen mahar?"), (False, "Ha velen ni?")):
            replies = self.play(first, ask, "Ha velen?", "Xe kemel ni!", "Ha velen tu kewar?", "quit")
            self.assertEqual(replies[:2], ["Ke velen."] * 2)
            self.assertEqual(replies[-1], "Ia.")

    def test_ready_does_not_commit_the_group(self):
        replies = self.play(False, "Ha tal ni?", "Xe kemel ni!", "Ha velen ni?", "Ha velen mahar?",
                            "Ha tal ni tu kewar?", "Xe kemel ni!", "HA TAL NI")
        self.assertEqual(replies[0], "Ke. Xe kemel ni!")
        self.assertEqual(replies[2:5], ["Ia.", "Ia.", "Ke. Xe kemel ni!"])
        self.assertEqual(replies[-1], "Ia. You carry the bag aboard together.")

    def test_no_default_subject_or_start_by_accident(self):
        replies = self.play(True, "Ha velen?", "Ha vel ni?", "Ha velen mahar?",
                            "Ha tal ni?", "Ha velen tu kewar?", "quit")
        for i in (0, 1, 4):
            self.assertIn("Name the crew", replies[i])
        self.assertEqual(replies[2], "Ke velen.")
