import unittest

from ferry_trial import initial_kr, tree_orders, voicing_options
from supper import beside_rounds
from vocabulary import vocabulary


class WaterLineTest(unittest.TestCase):
    def test_rising_water_changes_only_the_water_clue(self):
        turns = {(scene, prompt): reply for scene, prompt, reply in beside_rounds()}
        low = "Water beside B. Bench beside A."
        high = "Water beside AB. Bench beside A."
        self.assertEqual(turns[low, "Kia miji? Tura mer."], "B")
        self.assertEqual(turns[high, "Kia miji? Tura mer."], "Kia miji?")
        for scene in (low, high):
            self.assertEqual(turns[scene, "Kia miji? Tura mewir."], "A")
            self.assertEqual(turns[scene, "Point out A. Kia miji?"], "Tura mewir.")
        self.assertNotIn((high, "Point out B. Kia miji?"), turns)

    def test_a_spoken_clue_must_pick_out_the_intended_item(self):
        rows = list(beside_rounds())
        turns = {(scene, prompt): reply for scene, prompt, reply in rows}
        self.assertEqual(len(turns), len(rows))
        self.assertEqual(turns["Tree beside AB. Table beside B.", "Kia mahar? Tura miji."],
                         "Kia mahar?")
        for scene, prompt, reply in rows:
            if prompt.startswith("Point out "):
                target, question = prompt.removeprefix("Point out ").split(". ")
                self.assertEqual(turns[scene, f"{question} {reply}"], target)
            elif reply in ("A", "B"):
                question, clue = prompt.split("? ")
                self.assertEqual(turns[scene, f"Point out {reply}. {question}?"], clue)
            else:
                self.assertEqual(reply, prompt.split("? ")[0] + "?")

    def test_forest_and_topic_only_coincide_in_the_late_trials(self):
        w = vocabulary()
        self.assertEqual(tree_orders(("mi", "xi")), (w["plant.tree"],) * 3)
        forest = tree_orders(("mi", "xi"), collective=True)
        topic = tree_orders(("mi", "xas"))
        self.assertEqual(forest, ("mijas", "mixas", "mijas"))
        self.assertEqual(topic, ("mixas", "mixas", "mijas"))
        self.assertEqual(tree_orders(("mi", "ji"), collective=True), (w["land.forest"],) * 3)
        self.assertEqual(tree_orders(("i", "xin")), ("ijin",) * 3)
        self.assertEqual(tree_orders(("ta", "xom")), ("taxom", "taxom", "tajom"))
        self.assertEqual(voicing_options(("ta", "xom"), quick=True), ("taxom",))

    def test_never_guess_a_collective_from_a_finished_word(self):
        for bad in (("mi", "xas"), ("mi", "xin"), ("mi", "xi", "as"), ("mii", "xi")):
            with self.assertRaises(ValueError):
                tree_orders(bad, collective=True)

    def test_seed_fruit_and_count_remain_distinct(self):
        w = vocabulary()
        self.assertEqual(initial_kr("krim")[0], w["plant.seed"])
        self.assertEqual([w[k] for k in ("number.three", "plant.seed", "food.tree_fruit")],
                         ["mir", "rim", "kegil"])
