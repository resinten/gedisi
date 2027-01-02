import unittest

from sail_loft import hear


class SailLoftTest(unittest.TestCase):
    def test_requests(self):
        for text, action in [("Ha xer mel ti?", "show"),
                             ("Ha xom ti mimon?", "hold")]:
            line = hear(text, speaker="guest", listener="friend")
            self.assertEqual((line.action, line.actor), (action, "friend"))
            self.assertTrue(line.question)
            self.assertIsNone(line.reported_worker(action))
            self.assertIsNone(line.reported_worker("fold"))

    def test_teaching_hearing_and_learning_a_rhythm(self):
        context = dict(speaker="guest", listener="singer")
        ask = hear("Ha xer tin ti?", **context)
        self.assertEqual((ask.action, ask.actor), ("teach", "singer"))
        self.assertIsNone(ask.reported_worker("teach"))
        taught = hear("Xer tin mi.", speaker="singer", listener="guest")
        self.assertEqual(taught.reported_worker("teach"), "singer")
        self.assertIsNone(taught.reported_worker("learn"))
        heard = hear("Sel mi kehon.", **context)
        self.assertTrue(heard.hearing_claim("guest", "kehon"))
        self.assertIsNone(heard.reported_worker("learn"))
        self.assertEqual(hear("Tin mi kehon.", **context).reported_worker("learn"), "guest")
        for line in ("Ha xe tin ti?", "Ha xer ti tin?", "Ha xer sel ti?"):
            with self.assertRaises(ValueError):
                hear(line, **context)

    def test_same_work_from_either_side(self):
        for speaker, listener, holder, folder in [
            ("friend", "guest", "mi", "ti"),
            ("guest", "friend", "ti", "mi"),
        ]:
            context = dict(speaker=speaker, listener=listener)
            support = hear(f"Xom {holder} mimon.", **context)
            job = hear(f"Xaher {folder} mimon.", **context)
            self.assertEqual(support.reported_worker("hold"), "friend")
            self.assertIsNone(support.reported_worker("fold"))
            self.assertEqual(job.reported_worker("fold"), "guest")
            self.assertIsNone(job.reported_worker("hold"))
        demo = hear("Xer mel mi.", speaker="friend", listener="guest")
        self.assertEqual(demo.reported_worker("show"), "friend")
        self.assertIsNone(demo.reported_worker("fold"))

    def test_camp_retelling(self):
        context = dict(speaker="guest", listener="friend")
        for text in ["Ha xaher mi mimon?", "Ke xaher mi mimon."]:
            self.assertIsNone(hear(text, **context).reported_worker("fold"))
        self.assertEqual(hear("Xaher ti mimon.", **context).reported_worker("fold"),
                         "friend")
        self.assertEqual(hear("Ha xom ti polim?", **context).noun, "polim")

    def test_skill_is_not_a_repair(self):
        context = dict(speaker="apprentice", listener="sailmaker")
        for text, action in [("Mel mi lohon.", "see"), ("Tin mi lohon.", "learn"),
                             ("Pespa mi lohon.", "know"), ("Arul mi.", "can"),
                             ("Xom ti polim.", "hold")]:
            line = hear(text, **context)
            self.assertEqual(line.action, action)
            self.assertIsNone(line.reported_worker("mend"))
        for text in ["Ha efin ti kamarel?", "Ke efin ti kamarel.",
                     "Ha ke efin ti kamarel?"]:
            self.assertIsNone(hear(text, **context).reported_worker("mend"))
        self.assertEqual(hear("Efin mi kamarel.", **context).reported_worker("mend"),
                         "apprentice")

    def test_no_guessing(self):
        for text in ["Ha xer mel ti.", "Xom mimon.", "Xaher mi.", "Mel mi.",
                     "Arul mi kamarel.", "Xom ti mimon do ti.", "Ia."]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                hear(text, speaker="guest", listener="friend")


class CrossingTest(unittest.TestCase):
    def test_what_the_apprentice_heard(self):
        # The account and the sound can both reach the same person.
        context = dict(speaker="apprentice", listener="passenger")
        for text, sail, account in [
            ("Sel mi kamarel.", True, None),
            ("Ke sel mi kamarel.", False, None),
            ("Sel mi xidis.", None, True),
            ("Ke sel mi xidis.", None, False),
            ("Ha sel mi kamarel?", None, None),
            ("Ha ke sel mi xidis?", None, None),
            ("Mel mi kamarel.", None, None),
            ("Pespa mi xidis.", None, None),
            ("Sel ti kamarel.", None, None),
        ]:
            with self.subTest(text=text):
                line = hear(text, **context)
                self.assertIs(line.hearing_claim("apprentice", "kamarel"), sail)
                self.assertIs(line.hearing_claim("apprentice", "xidis"), account)

    def test_swap_speakers_at_the_drum(self):
        first = hear("Sel mi pafin.", speaker="guest", listener="friend")
        echo = hear("Sel ti pafin.", speaker="friend", listener="guest")
        self.assertEqual(first, echo)
        self.assertIs(first.hearing_claim("guest", "pafin"), True)
        self.assertIsNone(first.hearing_claim("friend", "pafin"))
        self.assertIsNone(first.hearing_claim("guest", "xidis"))
        self.assertIsNone(hear("Ha sel ti pafin?", speaker="friend", listener="guest")
                          .hearing_claim("guest", "pafin"))


class MendingTest(unittest.TestCase):
    def test_name_both_participants_across_a_speaker_change(self):
        ask = hear("Ha efin ti mimon le mi?", speaker="child", listener="baker")
        self.assertEqual((ask.actor, ask.noun, ask.companion), ("baker", "mimon", "child"))
        self.assertIsNone(ask.reported_worker("mend"))
        reply = hear("Efin mi mimon le ti.", speaker="baker", listener="child")
        self.assertEqual(reply.reported_worker("mend"), "baker")
        self.assertEqual(reply.companion, "child")
        self.assertIsNone(hear("Efin mi mimon.", speaker="child", listener="baker").companion)

    def test_keep_company_and_loan_apart(self):
        for line in ("Ha efin ti mimon le ku?", "Ha efin ti mimon le ti?",
                     "Ha efin ti le mi?", "Ha kirom mi ku lo ti?", "Ha efin ti mimon lo mi?"):
            with self.subTest(line=line), self.assertRaises(ValueError):
                hear(line, speaker="child", listener="baker")
