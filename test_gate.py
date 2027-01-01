import unittest

from gate import rounds, spoken


class GateTest(unittest.TestCase):
    def test_same_action_five_intentions(self):
        answers = dict(rounds())
        self.assertEqual(answers["Are you going?"], "Ha tal ti?")
        self.assertEqual(answers["Shall we go?"], "Ha tal ni?")
        self.assertEqual(answers["Let's go!"], "Xe tal ni!")
        self.assertEqual(answers["We're going."], "Tal ni.")
        self.assertEqual(answers["Go!"], "Tal!")

    def test_time_and_meeting_place(self):
        answers = dict(rounds())
        self.assertEqual(answers["Shall we go now?"], "Ha tal ni tu kewar?")
        self.assertEqual(answers["Let's wait at the gate!"], "Xe kemel ni in xir!")
        self.assertEqual(answers["Are you waiting at the gate?"], "Ha kemel ti in xir?")
        self.assertEqual(answers["Wait!"], "Kemel!")

    def test_no_contrast_needs_punctuation(self):
        turns = list(rounds())
        self.assertEqual(len(turns), 20)
        self.assertEqual(len(dict(turns)), 20)
        self.assertEqual(len({tuple(spoken(line)) for _, line in turns}), 20)
        self.assertEqual(spoken("  XE   kemel ni  "), spoken("Xe kemel ni!"))
        self.assertNotEqual(spoken("Kemel ni."), spoken("Ke mel ni."))
