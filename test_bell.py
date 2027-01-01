import unittest

from bell import Errand


class BellTest(unittest.TestCase):
    def test_same_noise_different_cargo(self):
        bags = Errand(2, "bag")
        blankets = Errand(2, "blanket")
        self.assertEqual(bags.call("item"), "Xer tes kir [bell] tu!")
        self.assertEqual(bags.call("item"), blankets.call("item"))
        self.assertEqual(bags.respond("uyus"), "Xer tes kir mahar tu!")
        self.assertEqual(blankets.respond("Uyus!"), "Xer tes kir mimon tu!")
        self.assertEqual(blankets.call("count"), "Xer tes [bell] mimon tu!")

    def test_hearing_showing_and_repeating_leave_the_stone(self):
        job = Errand(1, "blanket")
        self.assertIn("bell", job.respond("Sel mi levas."))
        self.assertIn("scrap", job.respond("Ha xer mel ti?"))
        for _ in range(2):
            self.assertEqual(job.respond("Uyus!"), "Xer tes aen mimon tu!")
        self.assertFalse(job.confirmed)
        job.respond("carry")
        self.assertFalse(job.delivered)

    def test_correction_needs_a_fresh_check(self):
        job = Errand(3, "bag")
        for wrong in ("Kir mahar?", "Mir mimon?"):
            self.assertEqual(job.respond("Mir mahar?"), "Ia.")
            self.assertEqual(job.respond(wrong), "Ke. Xer tes mir mahar tu!")
            job.respond("carry")
            self.assertFalse(job.delivered)
        for incomplete in ("mir", "mahar", "Ia.", "Revel?", "kir aen mahar"):
            job.respond(incomplete)
            self.assertFalse(job.confirmed)

    def test_one_delivery_per_stone_even_when_calls_match(self):
        first, second = Errand(2, "blanket"), Errand(2, "blanket")
        self.assertEqual(first.call(), second.call())
        for job in (first, second):
            self.assertFalse(job.delivered)
            self.assertEqual(job.respond(" KIR  mimon "), "Ia.")
            self.assertEqual(job.respond("Uyus!"), job.call())
            self.assertEqual(job.respond("carry"), "Into the boat: 2 blankets.")
            self.assertTrue(job.delivered)
            self.assertEqual(job.respond("Uyus!"), job.call())
            self.assertIn("over", job.respond("carry"))

    def test_lesson_limits(self):
        for count, item in ((True, "bag"), (4, "bag"), (0, "bag"), (1, "wool")):
            with self.assertRaises(ValueError):
                Errand(count, item)
