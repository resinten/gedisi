import unittest

from vocabulary import person_or_animal, vocabulary


class OptionalGenderTest(unittest.TestCase):
    def test_single_r_at_the_boundary(self):
        self.assertEqual(person_or_animal("title.ruler", "masculine"), "virenzo")
        self.assertEqual(person_or_animal("title.ruler", "feminine"), "vorenzo")
        self.assertEqual(person_or_animal("title.ruler"), "renzo")
        self.assertEqual(vocabulary()["title.ruler"], "renzo")

    def test_bare_and_marked_nouns(self):
        for key, base in (("person.friend", "dil"), ("person.general", "mena"),
                          ("animal.dog", "pama")):
            self.assertEqual(person_or_animal(key), base)
            self.assertEqual(person_or_animal(key, "masculine"), "vir" + base)
            self.assertEqual(person_or_animal(key, "feminine"), "vo" + base)

    def test_no_stacking_or_agreement(self):
        for key in ("virenzo", "vodil", "person.indefinite", "person.speaker",
                    "motion.arrive", "water.sea"):
            with self.subTest(key=key), self.assertRaises(ValueError):
                person_or_animal(key, "feminine")
        with self.assertRaises(ValueError):
            person_or_animal("person.friend", "virvo")
