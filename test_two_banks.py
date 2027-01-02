from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import wave

from tense_trial import ENDINGS, ferry_form, fiddle_orders
from two_banks import BEAT, RATE, cue, exchange, phrase
from vocabulary import vocabulary


class TwoBanksTest(unittest.TestCase):
    def test_move_the_music_and_keep_the_players(self):
        self.assertEqual(exchange(3, 4, "Vela", "Meren"), (
            ("Kia talo?", "Rol talo."),
            ("Ha xer kal ko kafil?", "Xer kal Meren kafil."),
        ))
        self.assertEqual(exchange(4, 4, "Vela", "Meren"), (
            ("Kia talo?", "Tu talo."),
            ("Ha xer kal ko kafil?", "Xer kal Vela kafil."),
        ))

    def test_identifying_the_bank_leaves_the_player_open(self):
        self.assertEqual(exchange(4, 3, "Vela", None)[1][1], "Ke pespa mi.")
        self.assertEqual(exchange(4, 4, "Vela", None)[1][1], "Xer kal Vela kafil.")

    def test_cue_plays_both_endings_in_order(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "test.wav"
            for low in (3, 4):
                cue(path, low)
                with wave.open(str(path)) as audio:
                    self.assertEqual(audio.getparams()[:4], (1, 2, RATE, 9 * BEAT))
                    beats = [audio.readframes(BEAT) for _ in range(9)]
                self.assertEqual(beats[4], bytes(2 * BEAT))
                click, high = beats[:2]
                early, late = beats[:4], beats[5:]
                if low == 4:
                    early, late = late, early
                bass = early[2]
                self.assertEqual(len({click, high, bass}), 3)
                self.assertEqual(early, [click, high, bass, click])
                self.assertEqual(late, [click, high, click, bass])
        with self.assertRaises(ValueError):
            phrase(2)

    def test_boundary_order_can_erase_a_distinction(self):
        self.assertEqual(fiddle_orders("xer", "kral"), ("xe kal", "xer kal"))
        self.assertEqual(fiddle_orders("xe", "kral"), ("xe kal",) * 2)
        self.assertEqual(fiddle_orders("xer", "kal"), ("xer kal",) * 2)
        self.assertEqual(fiddle_orders("xer", "kril"), ("xe kil", "xer kil"))
        self.assertEqual(fiddle_orders("xer", "kran"), ("xe kran",) * 2)
        for pair in (("xer", "kralas"), ("xer", "krael"), ("xe", "kr"), ("ke", "kral")):
            with self.assertRaises(ValueError):
                fiddle_orders(*pair)

    def test_only_the_singing_verb_takes_time(self):
        w = vocabulary()
        marker, stem = w["music.play"].split()
        self.assertEqual(stem, w["music.sing"])
        self.assertEqual([marker + " " + ferry_form(stem, ending) for ending in ENDINGS],
                         ["xer kalas", "xer kalor", "xer kaleth"])
        self.assertEqual(w["game.play"], "mobel")
