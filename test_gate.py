import unittest

from gate import meeting_rounds, rounds, spoken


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

    def test_motion_and_speaker_change(self):
        answers = dict(meeting_rounds())
        self.assertEqual(answers["Say: Come here!"], "Tes tu!")
        self.assertEqual(answers["Say: I'm coming."], "Tes mi.")
        self.assertEqual(answers["Say: I'm going."], "Tal mi.")
        self.assertEqual(answers["Say: I've arrived."], "Moken mi.")
        self.assertEqual(answers["Say: I'm waiting here."], "Kemel mi tu.")
        self.assertEqual(answers["Say: Are you waiting there?"], "Ha kemel ti rol?")

    def test_call_before_and_after_a_walk(self):
        turns = list(meeting_rounds())
        answers = dict(turns)
        self.assertEqual(len(turns), 20)
        self.assertEqual(len(answers), len(turns))
        for start, other, first, second in [
            ("Sea", "Fire", "In Lir Xir.", "In Mali Xir."),
            ("Fire", "Sea", "In Mali Xir.", "In Lir Xir."),
        ]:
            call = f"Friend at {start} Gate calls: Tes tu!"
            walk = f"{call} Friend walks to {other} Gate."
            self.assertEqual(answers[f"{call} Friend stays."], first)
            self.assertEqual(answers[f"{walk} No new call."], first)
            self.assertEqual(answers[f"{walk} Calls again: Tes tu!"], second)
            for name, reply in ((start, first), (other, second)):
                self.assertEqual(answers[f"{walk} Sets the meeting at {name} Gate."], reply)

    def test_later_sighting_cannot_locate_an_earlier_call(self):
        answers = dict(meeting_rounds())
        first = "First call from an unknown gate: Tes tu!"
        self.assertEqual(answers[first], "Kia xir?")
        for name in ("Sea", "Fire"):
            self.assertEqual(answers[f"{first} You now see your friend at {name} Gate."],
                             "Kia xir?")
        self.assertEqual(answers["Two possible gates. Friend says: In xir."], "Kia xir?")
