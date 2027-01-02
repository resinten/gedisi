import unittest

from gate import (course_rounds, crossing_rounds, fork_rounds, load_rounds, meeting_rounds, pickup_rounds,
                  rounds, spoken, witness_rounds)


class GateTest(unittest.TestCase):
    def test_same_action_five_intentions(self):
        answers = dict(rounds())
        self.assertEqual(answers["Are you going?"], "Ha tal ti?")
        self.assertEqual(answers["Shall we go?"], "Ha tal ni?")
        self.assertEqual(answers["Let's go!"], "Xe tal ni!")
        self.assertEqual(answers["We're going."], "Tal ni.")
        self.assertEqual(answers["Go!"], "Tal!")

    def test_time_and_meeting_place(self):
        answers = dict(rounds())
        self.assertEqual(answers["Shall we go now?"], "Ha tal ni tu kewar?")
        self.assertEqual(answers["Let's wait at the gate!"], "Xe kemel ni in xir!")
        self.assertEqual(answers["Are you waiting at the gate?"], "Ha kemel ti in xir?")
        self.assertEqual(answers["Wait!"], "Kemel!")

    def test_no_contrast_needs_punctuation(self):
        turns = list(rounds())
        self.assertEqual(len(turns), 20)
        self.assertEqual(len(dict(turns)), 20)
        self.assertEqual(len({tuple(spoken(line)) for _, line in turns}), 20)
        self.assertEqual(spoken("  XE   kemel ni  "), spoken("Xe kemel ni!"))
        self.assertNotEqual(spoken("Kemel ni."), spoken("Ke mel ni."))

    def test_motion_and_speaker_change(self):
        answers = dict(meeting_rounds())
        self.assertEqual(answers["Say: Come here!"], "Tes tu!")
        self.assertEqual(answers["Say: I'm coming."], "Tes mi.")
        self.assertEqual(answers["Say: I'm going."], "Tal mi.")
        self.assertEqual(answers["Say: I've arrived."], "Moken mi.")
        self.assertEqual(answers["Say: I'm waiting here."], "Kemel mi tu.")
        self.assertEqual(answers["Say: Are you waiting there?"], "Ha kemel ti rol?")

    def test_call_before_and_after_a_walk(self):
        turns = list(meeting_rounds())
        answers = dict(turns)
        self.assertEqual(len(turns), 20)
        self.assertEqual(len(answers), len(turns))
        for start, other, first, second in [
            ("Sea", "Fire", "In Lir Xir.", "In Mali Xir."),
            ("Fire", "Sea", "In Mali Xir.", "In Lir Xir."),
        ]:
            call = f"Friend at {start} Gate calls: Tes tu!"
            walk = f"{call} Friend walks to {other} Gate."
            self.assertEqual(answers[f"{call} Friend stays."], first)
            self.assertEqual(answers[f"{walk} No new call."], first)
            self.assertEqual(answers[f"{walk} Calls again: Tes tu!"], second)
            for name, reply in ((start, first), (other, second)):
                self.assertEqual(answers[f"{walk} Sets the meeting at {name} Gate."], reply)

    def test_later_sighting_cannot_locate_an_earlier_call(self):
        answers = dict(meeting_rounds())
        first = "First call from an unknown gate: Tes tu!"
        self.assertEqual(answers[first], "Kia xir?")
        for name in ("Sea", "Fire"):
            self.assertEqual(answers[f"{first} You now see your friend at {name} Gate."],
                             "Kia xir?")
        self.assertEqual(answers["Two possible gates. Friend says: In xir."], "Kia xir?")

    def test_course_owner_and_route_are_different_questions(self):
        turns = dict(course_rounds())
        self.assertEqual(turns["Say: Whose call is it?"], "Tali ko?")
        self.assertEqual(turns["Say: My call. Use two words."], "Tali mi.")
        self.assertEqual(turns["Leader: Tali mi. Kemel mi do levas. The bell rings."],
                         "Kia tali do kalen?")

    def test_wind_alone_does_not_change_the_announced_turn(self):
        turns = dict(course_rounds())
        for side, first, other, check in (
            ("left", "Tibor mi.", "Rekamor mi.", "Ha tibor ti?"),
            ("right", "Rekamor mi.", "Tibor mi.", "Ha rekamor ti?"),
        ):
            self.assertEqual(turns[f"Say: I'll go {side}."], first)
            self.assertEqual(turns[f"Leader: {first} Wind turns. No further words."], check)
            self.assertEqual(turns[f"Leader: {other} Wind turns. Leader: {first}"], check)
            self.assertEqual(turns[f"Leader: {first} Then: Ke {first.lower()}"],
                             "Kia tali do kalen?")

    def test_destination_and_location(self):
        answers = dict(fork_rounds())
        self.assertEqual(answers["Say: Which way to Fire Gate?"], "Kia tali do Mali Xir?")
        self.assertEqual(answers["Say: I'm going to Fire Gate."], "Tal mi do Mali Xir.")
        self.assertEqual(answers["Say: I'm waiting at Fire Gate."], "Kemel mi in Mali Xir.")

    def test_reverse_the_guide_only(self):
        turns = list(fork_rounds())
        answers = dict(turns)
        self.assertEqual(len(turns), 30)
        self.assertEqual(len(answers), len(turns))
        # Keep the walker facing a left branch to Fire Gate. The guide turns around.
        beside = "Stand beside the walker facing ahead. Your left: Fire. Your right: Sea."
        opposite = "Face the walker. Your left: Sea. Your right: Fire."
        for layout in (beside, opposite):
            fire = layout + " Kia tali do Mali Xir?"
            sea = layout + " Kia tali do Lir Xir?"
            self.assertEqual(answers[fire], "Tibi.")
            self.assertEqual(answers[sea], "Rekam.")
            self.assertEqual(answers[fire + " Walker checks: Ha tibi mi?"], "Ia. Tibi.")
            self.assertEqual(answers[fire + " Walker checks: Ha rekam mi?"], "Ke. Tibi.")

    def test_switch_paths_without_switching_gates(self):
        answers = dict(fork_rounds())
        prompt = "Face the walker. Your left: Fire. Your right: Sea. Kia tali do Mali Xir?"
        self.assertEqual(answers[prompt], "Rekam.")
        self.assertEqual(answers[prompt + " Walker checks: Ha tibi mi?"], "Ke. Rekam.")
        self.assertEqual(answers[prompt + " Walker checks: Ha rekam mi?"], "Ia. Rekam.")

    def test_gate_questions(self):
        turns = list(crossing_rounds())
        answers = dict(turns)
        self.assertEqual(len(answers), len(turns))
        self.assertEqual(len(turns), 29)
        self.assertEqual(answers["Say: Do I pass through the gate?"], "Ha paxul mi xir?")
        self.assertEqual(answers["Say: Will you let me through?"], "Ha pihes ti mi?")
        self.assertEqual(answers["Say: Can I get through?"], "Ha arul mi?")

    def test_permission_and_ground_vary_independently(self):
        answers = dict(crossing_rounds())
        questions = ("Ha pihes ti mi?", "Ha arul mi?", "Ha pihes ti xotan?", "Ha arul xotan?")
        for scene, expected in (
            ("Both have passes. Firm for both.",
             ("Pihes mi ti.", "Arul ti.", "Pihes mi xotan.", "Arul xotan.")),
            ("Walkers only. Mud stops wheels only.",
             ("Pihes mi ti.", "Arul ti.", "Ke pihes mi xotan.", "Ke arul xotan.")),
            ("Both have passes. Mud stops wheels only.",
             ("Pihes mi ti.", "Arul ti.", "Pihes mi xotan.", "Ke arul xotan.")),
            ("Walkers only. Firm for both.",
             ("Pihes mi ti.", "Arul ti.", "Ke pihes mi xotan.", "Arul xotan.")),
            ("Closed for unloading. Firm for both.",
             ("Ke pihes mi ti.", "Arul ti.", "Ke pihes mi xotan.", "Arul xotan.")),
            ("Both have passes. Tide blocks both.",
             ("Pihes mi ti.", "Ke arul ti.", "Pihes mi xotan.", "Ke arul xotan.")),
        ):
            with self.subTest(scene=scene):
                self.assertEqual(tuple(answers[f"{scene} {q}"] for q in questions), expected)

    def test_witness_prompts(self):
        turns = list(witness_rounds())
        answers = dict(turns)
        self.assertEqual(len(answers), len(turns))
        self.assertEqual(len(turns), 30)
        self.assertEqual(answers["Say: Did the cart pass through the gate?"], "Ha paxul xotan xir?")
        self.assertEqual(answers["Say: Did you see the cart?"], "Ha mel ti xotan?")
        self.assertEqual(answers["Say: Did you hear the news?"], "Ha sel ti xidis?")
        self.assertEqual(answers["Say: I don't know."], "Ke pespa mi.")
        self.assertEqual(answers["Say: I didn't see the cart."], "Ke mel mi xotan.")
        self.assertEqual(answers["Say: I heard the news."], "Sel mi xidis.")

    def test_keep_the_two_witnesses_separate(self):
        answers = dict(witness_rounds())
        scene = ('Sea Gate: "Ke pespa mi. Ke mel mi xotan. Sel mi xidis." '
                 'Fire Gate: "Ia. Mel mi xotan."')
        for gate, result, sight, news in (("Sea", "Ke pespa mi.", "Ke.", "Ia."),
                                          ("Fire", "Ia.", "Ia.", "Ke pespa mi.")):
            source = f"{scene} According to {gate} Gate: "
            self.assertEqual(answers[source + "Did the cart get through?"], result)
            self.assertEqual(answers[source + "Did they see the cart?"], sight)
            self.assertEqual(answers[source + "Did they hear the news?"], news)

    def test_sighting_alone_leaves_outcome_open(self):
        answers = dict(witness_rounds())
        for report, expected in (("Ke. Mel mi xotan.", "Ke."),
                                 ("Ke pespa mi. Mel mi xotan. Ke sel mi xidis.", "Ke pespa mi."),
                                 ("Ia. Ke mel mi xotan. Sel mi xidis.", "Ia.")):
            matching = [a for q, a in answers.items() if q.startswith(f'Sea Gate: "{report}"')
                        and q.endswith("According to Sea Gate: Did the cart get through?")]
            self.assertEqual(matching, [expected])

    def test_load_calls(self):
        turns = list(load_rounds())
        answers = dict(turns)
        self.assertEqual(len(answers), len(turns))
        self.assertEqual(len(turns), 32)
        self.assertEqual(answers["Say: Bring the wool here!"], "Xer tes kirun tu!")
        self.assertEqual(answers["Say: I'm carrying the bag."], "Xom mi mahar.")
        self.assertEqual(answers["Say: Send the bag to Sea Gate!"], "Xer tal mahar do Lir Xir!")

    def test_only_the_named_load_moves(self):
        answers = dict(load_rounds())
        for first, second, old, new in (("Sea", "Fire", "Lir", "Mali"),
                                        ("Fire", "Sea", "Mali", "Lir")):
            start = f"Meren at {first} Gate: Xer tes kirun tu! Meren walks to {second} Gate. "
            wool = " Destination for the wool?"
            bag = " Destination for the bag?"
            original = f"Do {old} Xir."
            self.assertEqual(answers[start + "No new call." + wool], original)
            self.assertEqual(answers[start + "There: Xer tes kirun tu!" + wool], f"Do {new} Xir.")
            unknown = "Later, from an unknown gate: "
            self.assertEqual(answers[start + unknown + "Xer tes kirun tu!" + wool], "Kia xir?")
            for call, expected in (("There: Xer tes mahar tu!", f"Do {new} Xir."),
                                   (f"There: Xer tal mahar do {old} Xir!", original),
                                   (unknown + "Xer tes mahar tu!", "Kia xir?")):
                self.assertEqual(answers[start + call + wool], original)
                self.assertEqual(answers[start + call + bag], expected)

    def test_arrival_and_recipient(self):
        answers = dict(load_rounds())
        for item, noun in (("bag", "mahar"), ("wool", "kirun")):
            start = f"You reached the post with the {item}. "
            question = f" Meren: Ha pas ti {noun} do mi?"
            for event in ("You still hold it.", "You handed it to Brian."):
                self.assertEqual(answers[start + event + question], f"Ke pas mi {noun} do ti.")
            self.assertEqual(answers[start + "You handed it to Meren." + question],
                             f"Pas mi {noun} do ti.")

    def test_pickup_changes_only_the_person(self):
        answers = dict(pickup_rounds())
        for item, noun in (("bread", "puror"), ("bag", "mahar"), ("blanket", "mimon")):
            self.assertEqual(answers[f"Say: May I take the {item}?"], f"Ha tasur mi {noun}?")
            self.assertEqual(answers[f"Say: Will you take the {item}?"], f"Ha tasur ti {noun}?")

    def test_permission_and_accepting_the_job_are_independent(self):
        turns = list(pickup_rounds())
        answers = dict(turns)
        self.assertEqual(len(answers), len(turns))
        job = "Vela to boy: Ha tasur ti puror? Boy: "
        pickup = "Boy to baker: Ha tasur mi puror? Baker: "
        for scene, accepted, allowed in (
            (job + "Ia. " + pickup + "Ke.", "Ia.", "Ke."),
            (job + "Ke. " + pickup + "Ia.", "Ke.", "Ia."),
            (job + "Ia.", "Ia.", "Ke pespa mi."),
            (pickup + "Ke.", "Ke pespa mi.", "Ke."),
        ):
            self.assertEqual(answers[scene + " Did he agree to run Vela's errand?"], accepted)
            self.assertEqual(answers[scene + " Did the baker allow him to take the bread?"], allowed)
