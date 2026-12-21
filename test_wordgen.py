import unittest

from wordgen import REVIEWED, audition, sound_key


class AuditionTest(unittest.TestCase):
    def test_rounds(self):
        reviewed = set(map(sound_key, REVIEWED))
        for seed in range(1000):
            rows = list(audition(seed))
            self.assertEqual(rows, list(audition(seed)))
            self.assertEqual(len(rows), 12)
            keys = {sound_key(word) for _, word, _ in rows}
            self.assertEqual(len(keys), 12)
            self.assertFalse(keys & reviewed)
            self.assertEqual(sum("eu" in key for key in keys), 2)
            for _, word, parts in rows:
                self.assertEqual(word.lower(), parts.replace("-", ""))

    def test_vowels(self):
        self.assertEqual(sound_key("Oeven"), sound_key("Aeven"))
        self.assertNotEqual(sound_key("Oeven"), sound_key("Euven"))
