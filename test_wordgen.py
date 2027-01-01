import unittest

from wordgen import REVIEWED, audition, sound_key, sound_pairs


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

    def test_thyvel(self):
        self.assertIn("Thyvél", REVIEWED)
        self.assertIn("Thivel", REVIEWED)
        self.assertEqual(sound_key("Thyvél"), sound_key("THYVE\u0301L"))
        self.assertEqual(len({sound_key(w) for w in ("Thivel", "Thyvel", "Thyvél")}), 3)

    def test_new_pairs_change_one_sound(self):
        self.assertTrue({"Renzo", "Pama"} <= set(REVIEWED))
        for seed in range(100):
            pairs = list(sound_pairs(seed))
            self.assertEqual(pairs, list(sound_pairs(seed)))
            used = {sound_key(w) for w in REVIEWED}
            used.update(sound_key(w) for _, w, _ in audition(seed))
            self.assertEqual(len(pairs), 8)
            for label, form, parts in pairs:
                self.assertNotIn(sound_key(form), used)
                used.add(sound_key(form))
                self.assertEqual(form.lower(), parts.replace("-", ""))
            for label in ("b/br", "t/tr", "s/z", "x/j"):
                a, b = label.split("/")
                left, right = [parts for key, _, parts in pairs if key == label]
                self.assertEqual(left.replace(a, b, 1), right)
                self.assertIn(b if len(b) == 2 else "-" + b, right)
