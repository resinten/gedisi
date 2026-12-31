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
            self.assertEqual(sum(label == "contrast" for label, _, _ in rows), 2)
            first, second = [parts for label, _, parts in rows if label == "f/th"]
            self.assertTrue(first.startswith("f"))
            self.assertTrue(second.startswith("th"))
            self.assertEqual(first[1:], second[2:])
            self.assertNotIn("t-h", second)
            for _, word, parts in rows:
                self.assertEqual(word.lower(), parts.replace("-", ""))

    def test_vowels(self):
        self.assertEqual(sound_key("Oeven"), sound_key("Aeven"))
        self.assertNotEqual(sound_key("Oeven"), sound_key("Euven"))
