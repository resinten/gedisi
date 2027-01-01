import unittest

from supper import rounds, wash_rounds
from vocabulary import vocabulary


class SupperTest(unittest.TestCase):
    def test_different_hands(self):
        answers = {question: answer for label, handoff, question, answer in rounds()
                   if label == "Penel do Brian." and handoff == "Pas mi penel do ti."}
        self.assertEqual(answers, {"Penel do ko?": "Do Brian.",
                                   "Pas mi penel do ko?": "Do mi."})

    def test_cook_gets_a_spoon_via_brian(self):
        turns = list(rounds())
        self.assertIn(("Kolul do mi.", "Pas mi kolul do Brian.",
                       "Kolul do ko?", "Do ti."), turns)
        self.assertIn(("Kolul do mi.", "Pas mi kolul do Brian.",
                       "Pas mi kolul do ko?", "Do Brian."), turns)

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
                              and q == f"Pas mi {item} do ko?"]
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
            self.assertEqual(answers[scene, "Kolal ko penel?"], reply)

    def test_swap_owner_and_diner(self):
        answers = {(scene, question): answer for scene, question, answer in wash_rounds()}
        for owner, diner, mine, meal in (("you", "friend", "mi", "ti"),
                                         ("friend", "you", "ti", "mi")):
            scene = f"Owner = {owner}, diner = {diner}, washer = Brian."
            self.assertEqual(answers[scene, "Penel ko?"], f"Penel {mine}.")
            self.assertEqual(answers[scene, "Penel do ko?"], f"Penel do {meal}.")
            self.assertEqual(answers[scene, "Kolal ko penel?"], "Kolal Brian penel.")
