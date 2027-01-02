import unittest

from supper import choice_rounds, cloth_rounds, location_rounds, rounds, shelf_rounds, wash_rounds
from vocabulary import vocabulary


class SupperTest(unittest.TestCase):
    def test_different_hands(self):
        answers = {question: answer for label, handoff, question, answer in rounds()
                   if label == "Penel do Brian." and handoff == "Pas mi penel do ti."}
        self.assertEqual(answers, {"Penel do ko?": "Do Brian.",
                                   "Ha pas mi penel do ko?": "Do mi."})

    def test_cook_gets_a_spoon_via_brian(self):
        turns = list(rounds())
        self.assertIn(("Kolul do mi.", "Pas mi kolul do Brian.",
                       "Kolul do ko?", "Do ti."), turns)
        self.assertIn(("Kolul do mi.", "Pas mi kolul do Brian.",
                       "Ha pas mi kolul do ko?", "Do Brian."), turns)

    def test_roles_vary_independently(self):
        turns = list(rounds())
        self.assertEqual(len(turns), 24)
        self.assertEqual(len({turn[:3] for turn in turns}), 24)
        # Changing the handoff must leave the intended user alone, and vice versa.
        for item in ("penel", "kolul"):
            for person, reply in (("mi", "Do ti."), ("ti", "Do mi."), ("Brian", "Do Brian.")):
                users = [a for label, _, q, a in turns
                         if label == f"{item.capitalize()} do {person}."
                         and q == f"{item.capitalize()} do ko?"]
                self.assertEqual(users, [reply] * 2)
                recipients = [a for _, handoff, q, a in turns
                              if handoff == f"Pas mi {item} do {person}."
                              and q == f"Ha pas mi {item} do ko?"]
                self.assertEqual(recipients, [] if person == "mi" else [reply] * 3)

    def test_shared_marker(self):
        forms = vocabulary()
        self.assertEqual({forms["relation." + role] for role in
                          ("intended", "recipient", "purpose")}, {"do"})

    def test_borrowed_bowl(self):
        answers = {(scene, question): answer for scene, question, answer in wash_rounds()}
        self.assertEqual(len(answers), 36)
        for washer, reply in (("friend", "Kolal ti penel."), ("you", "Kolal mi penel.")):
            scene = f"Owner = Brian, diner = you, washer = {washer}."
            self.assertEqual(answers[scene, "Penel ko?"], "Penel Brian.")
            self.assertEqual(answers[scene, "Penel do ko?"], "Penel do mi.")
            self.assertEqual(answers[scene, "Ha kolal ko penel?"], reply)

    def test_swap_owner_and_diner(self):
        answers = {(scene, question): answer for scene, question, answer in wash_rounds()}
        for owner, diner, mine, meal in (("you", "friend", "mi", "ti"),
                                         ("friend", "you", "ti", "mi")):
            scene = f"Owner = {owner}, diner = {diner}, washer = Brian."
            self.assertEqual(answers[scene, "Penel ko?"], f"Penel {mine}.")
            self.assertEqual(answers[scene, "Penel do ko?"], f"Penel do {meal}.")
            self.assertEqual(answers[scene, "Ha kolal ko penel?"], "Kolal Brian penel.")

    def test_wet_clean_bowl_and_dry_dirty_bowl(self):
        responses = {prompt: answer for scene, prompt, answer in shelf_rounds()
                     if scene == "Clean = A, dry = B. Pointing at A."}
        self.assertEqual(responses, {
            "Var mi aen ijar penel.": "A", "Ha ijar penel?": "Ia",
            "Var mi aen xolor penel.": "B", "Ha xolor penel?": "Ke",
            "Ha kolal ti penel?": "wash",
        })

    def test_independent_conditions(self):
        turns = list(shelf_rounds())
        self.assertEqual(len(turns), 20)
        self.assertEqual(len({(s, q) for s, q, _ in turns}), 20)
        for clean in "AB":
            for dry in "AB":
                scene = f"Clean = {clean}, dry = {dry}. Pointing at A."
                replies = {q: a for s, q, a in turns if s == scene}
                self.assertEqual(replies["Ha kolal ti penel?"], "wash")
                for word, target in (("ijar", clean), ("xolor", dry)):
                    self.assertEqual(replies[f"Var mi aen {word} penel."], target)
                    self.assertEqual(replies[f"Ha {word} penel?"], "Ia" if target == "A" else "Ke")

    def test_follow_one_bowl(self):
        answers = {(people, bowls): answer for scene, people, bowls, answer in choice_rounds()
                   if scene == "Friend by B, you by A. You: Kia penel? Friend: Rol penel."}
        self.assertEqual(answers, {
            ("Stay put.", "Leave bowls."): "A Tu penel.",
            ("Swap places.", "Leave bowls."): "A Rol penel.",
            ("Stay put.", "Swap bowls."): "A Rol penel.",
            ("Swap places.", "Swap bowls."): "A Tu penel.",
        })

    def test_selection_precedes_movement(self):
        turns = list(choice_rounds())
        self.assertEqual(len({turn[:3] for turn in turns}), 16)
        for scene, people, bowls, answer in turns:
            friend_by_a = scene.startswith("Friend by A")
            this = scene.endswith("Friend: Tu penel.")
            self.assertEqual(answer[0], "A" if friend_by_a == this else "B")
            # Starting opposite one another reverses the call. One swap cancels that.
            one_swap = (people == "Swap places.") != (bowls == "Swap bowls.")
            self.assertEqual(answer[2:], "Tu penel." if this == one_swap else "Rol penel.")

    def test_same_words_different_question(self):
        scene = "Choose the far bowl. Pack it in the bag. Leave the bag at the table."
        answers = {q: a for job, q, a in location_rounds() if job == scene}
        self.assertEqual(answers, {"Kia penel?": "Rol penel.", "Penel kia?": "In mahar.",
                                   "Mahar kia?": "In pasal."})

    def test_move_container_without_repacking(self):
        turns = list(location_rounds())
        answers = {(job, q): a for job, q, a in turns}
        self.assertEqual(len(turns), 24)
        self.assertEqual(len(answers), 24)
        for choice, label in [("near", "Tu penel."), ("far", "Rol penel.")]:
            for container, word in [("bag", "mahar"), ("basket", "pazos")]:
                for place, reply in [("at the table", "In pasal."), ("in the tent", "In ro.")]:
                    job = (f"Choose the {choice} bowl. Pack it in the {container}. "
                           f"Leave the {container} {place}.")
                    self.assertEqual(answers[job, "Kia penel?"], label)
                    self.assertEqual(answers[job, "Penel kia?"], f"In {word}.")
                    self.assertEqual(answers[job, f"{word.capitalize()} kia?"], reply)

    def test_blankets_can_both_fit_or_neither(self):
        turns = list(cloth_rounds())
        answers = {(s, q): a for s, q, a in turns}
        self.assertEqual(len(turns), len(answers))
        self.assertEqual(len(turns), 28)
        for state, opposite, word in (("dry", "wet", "xolor"), ("wet", "dry", "pedul"),
                                       ("heavy", "light", "pelu"), ("light", "heavy", "kimul")):
            request = f"Var mi aen {word} mimon."
            self.assertEqual(answers[f"A is {state}. B is {opposite}.", request], "A")
            self.assertEqual(answers[f"A is {opposite}. B is {state}.", request], "B")
            self.assertEqual(answers[f"A is {state}. B is {state}.", request], "Kia mimon?")
            self.assertEqual(answers[f"A is {opposite}. B is {opposite}.", request],
                             f"Ke bi {word} mimon.")

    def test_wet_heavy_and_weigh_are_distinct(self):
        for moisture in ("dry", "wet"):
            for weight in ("light", "heavy"):
                scene = f"One {moisture}, {weight} blanket. Before packing."
                answers = {q: a for s, q, a in cloth_rounds() if s == scene}
                self.assertEqual(answers, {"Ha pedul mimon?": "Ia" if moisture == "wet" else "Ke",
                                           "Ha pelu mimon?": "Ia" if weight == "heavy" else "Ke",
                                           "Ha polen ti mimon?": "weigh"})
