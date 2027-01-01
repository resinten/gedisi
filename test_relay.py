import unittest

from relay import relay_rounds


class RelayTest(unittest.TestCase):
    def test_same_request_on_opposite_trips(self):
        first, last = relay_rounds("wool", "Fire", "away")
        self.assertIn("Ha xer pespa ti Brian?", first[0])
        self.assertIn("Ha xer pespa ti Brian?", last[0])
        self.assertEqual(first[1], "Ia.")
        self.assertEqual(last[1], "Ke xer pespa mi Brian.")

    def test_delivery_without_reply(self):
        trip = list(relay_rounds("bag", "Sea", "silent"))
        self.assertEqual([answer for _, answer in trip],
                         ["Ia.", "Bi mahar in Lir Xir.", "Xer pespa mi Brian.", "Ke kugilen Brian."])
        self.assertEqual(trip[-1][0], "Ha kugilen Brian?")

    def test_hearing_is_a_reply_but_leaves_the_gate_open(self):
        trip = list(relay_rounds("wool", "Fire", "heard"))
        self.assertIn("Sel mi xidis.", trip[2][0])
        self.assertEqual([answer for _, answer in trip], [
            "Ia.", "Bi kirun in Mali Xir.", "Kia xir?", "Xer pespa mi Brian.",
            "Kugilen Brian.", "Ke pespa mi.",
        ])

    def test_quote_the_buyer_even_when_the_runner_corrected_him(self):
        for gate, right, wrong in (("Fire", "Mali", "Lir"), ("Sea", "Lir", "Mali")):
            for item, noun in (("wool", "kirun"), ("bag", "mahar")):
                message = f"Bi {noun} in {right} Xir."
                for scene in ("matched", "mistaken", "corrected"):
                    with self.subTest(scene=scene, item=item, gate=gate):
                        trip = list(relay_rounds(item, gate, scene))
                        self.assertEqual(trip[1][1], message)
                        if scene == "matched":
                            self.assertEqual(len(trip), 6)
                        else:
                            self.assertIn(f"In {wrong} Xir.", trip[3][0])
                            self.assertEqual(trip[3][1], message)
                        last = wrong if scene == "mistaken" else right
                        self.assertEqual(trip[-1][1], f"In {last} Xir.")
                        self.assertEqual(trip[-2][1], "Kugilen Brian.")
