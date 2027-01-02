import unittest

from ferry_trial import (FIRE, after_in, before_mi, compare, ending_orders, final_i, final_si,
                         final_ul, front_vowel_loss, glide_trial, grove_orders,
                         initial_kl, initial_kr, initial_pr,
                         kl_repairs, landing_i, medial_i, n_before_ni, needle_orders, or_orders,
                         owner_boundary, p_orders, pl_orders, pl_repairs, r_before_t,
                         request_boundary, route_orders, song_calls, stress_index, voicing_options, voicing_trial,
                         wait_orders, xer_boundary)


class FerryTrial(unittest.TestCase):
    def test_teaching_and_learning_collide_only_with_r_loss(self):
        teach = song_calls("xer", "tin", "ni")
        invite = song_calls("xe", "tin", "ni")
        self.assertEqual(teach, ("xer tin ni", "xe tin ni", "xer ti ni", "xe ti ni"))
        self.assertEqual(invite, ("xe tin ni", "xe tin ni", "xe ti ni", "xe ti ni"))
        self.assertEqual([a == b for a, b in zip(teach, invite)], [False, True, False, True])

    def test_teaching_boundaries_are_independent(self):
        self.assertEqual(song_calls("xer", "mel", "ni"), ("xer mel ni",) * 4)
        self.assertEqual(song_calls("xer", "tin", "ti"), ("xer tin ti", "xe tin ti") * 2)
        for call in (("xer", "tin", "we"), ("xer", "pilu", "ni"), ("x", "tin", "ni")):
            with self.assertRaises(ValueError):
                song_calls(*call)

    def test_copying_can_expose_the_first_l(self):
        self.assertEqual(grove_orders("klil"), ("kilil", "kinil"))
        self.assertEqual(grove_orders("kilil"), ("kinil", "kinil"))
        self.assertEqual(grove_orders("klel"), ("kelel", "kenel"))
        self.assertEqual(grove_orders("klal"), ("kalal", "kanal"))

    def test_grove_trial_needs_a_second_l(self):
        self.assertEqual(grove_orders("klir"), ("kilir", "kilir"))
        self.assertEqual(grove_orders("kalen"), ("kalen", "kalen"))
        for stem in ("kl", "klael", "klolon", "lir", "kal ti"):
            with self.assertRaises(ValueError):
                grove_orders(stem)

    def test_initial_fits(self):
        for word, expected in [(("li", "ri"), "lir"), (("me", "ri"), "mer"),
                               (("di", "li"), "dil")]:
            self.assertEqual(final_i(word), expected)

    def test_controls(self):
        for word in [("mi", "la"), ("ge", "di", "si"), ("li", "ri", "ven"),
                     ("ti", "bi"), ("lir",), ("kir",), ("mir",)]:
            self.assertEqual(final_i(word), "".join(word))

    def test_fire_exposes_overprediction(self):
        # A prediction under the hypothetical rule, never a spelling correction.
        self.assertEqual(final_i(FIRE), "mal")

    def test_order(self):
        self.assertEqual(compare(), {"compound first": "lirimali",
                                     "loss first": "lirmal",
                                     "short roots": "lirmali"})

    def test_ending_orders(self):
        # The reversive and pas+i control for the ending and preceding consonant.
        self.assertEqual(ending_orders(), {
            "tal+i": ("tal", "tali"),
            "mel+i": ("mel", "meli"),
            "xer+i": ("xer", "xeri"),
            "tal+en": ("talen", "talen"),
            "mar+i": ("mar", "mari"),
            "pas+i": ("pasi", "pasi"),
            "mewir+i": ("mewiri", "mewiri"),
            "kewir+i": ("kewiri", "kewiri"),
            "kajol+i": ("kajoli", "kajoli"),
        })

    def test_comparison_pair(self):
        # Notebook 07. A common final i fails to yield both table verbs.
        self.assertEqual(final_i(("ti", "ri")), "tir")
        self.assertEqual(final_i(("xu", "si")), "xusi")
        for form in [("tir",), ("xus",), ("ti", "ri", "mi"), ("xu", "si", "mi")]:
            self.assertEqual(final_i(form), "".join(form))

    def test_stress_and_hearing(self):
        self.assertEqual(stress_index(("thy", "vel")), 0)
        self.assertEqual(stress_index(("thy", "vél")), 1)
        self.assertEqual(stress_index(("thy", "ve\u0301l")), 1)
        self.assertEqual(final_i(("se", "li")), "sel")
        self.assertEqual(final_i(("se", "lí")), "selí")
        self.assertEqual(final_i(("se", "li\u0301")), "selí")
        self.assertEqual(final_i(("se", "le")), "sele")
        with self.assertRaises(ValueError):
            stress_index(("sé", "lí"))

    def test_market_family(self):
        # The same final ri that shortens in ma.ri survives in xe.ma.ri.
        self.assertEqual(final_i(("ma", "ri")), "mar")
        family = [final_i(("xe", "ma", ending)) for ending in ("ra", "re", "ri", "ro")]
        self.assertEqual(family, ["xemara", "xemare", "xemari", "xemaro"])

    def test_coin_citation_does_not_predict_the_stem(self):
        # Take 1 lists kavasi beside kavas. The proposed loss cannot derive one from the other.
        self.assertEqual(final_i(("ka", "va", "si")), "kavasi")
        self.assertEqual(final_i(("ka", "vas")), "kavas")

    def test_competing_cluster_repairs(self):
        # Even the two kla- designs favor different repairs.
        self.assertEqual(initial_kl("klanem"), ("lanem", "kalanem"))
        self.assertEqual(initial_kl("klevas"), ("levas", "kelevas"))
        self.assertEqual(initial_kl("klasin"), ("lasin", "kalasin"))
        self.assertEqual(initial_kl("klis"), ("lis", "kilis"))
        for stem in ("kl", "lanem", "kran", "aklanem", "klaen"):
            with self.assertRaises(ValueError):
                initial_kl(stem)

    def test_m_before_the_pronoun(self):
        for stem, noun in [("pim", ("pi", "mi")), ("xom", ("xo", "mi"))]:
            full, short = before_mi(stem)
            self.assertEqual(full, stem + "mi")
            self.assertEqual(short, final_i(noun))
            self.assertNotEqual(full, short)
        for stem in ("var", "mimos", "sel"):
            self.assertEqual(before_mi(stem), (stem + "mi", stem + "mi"))
        for bad in ("", "pim mi"):
            with self.assertRaises(ValueError):
                before_mi(bad)

    def test_near_and_far(self):
        # Notebook 16. A shared *-li would leave an extra l on the near call.
        self.assertEqual(final_i(("ro", "li")), "rol")
        self.assertEqual(final_i(("tu", "li")), "tul")
        self.assertEqual(final_i(("tu",)), "tu")
        self.assertEqual(final_i(("rol",)), "rol")

    def test_supper_length_trial(self):
        # Both rules treat the bench and knife alike despite the different targets.
        for word, short in [(("pe", "ne", "li"), "penel"), (("ko", "lu", "li"), "kolul"),
                            (("me", "wi", "ri"), "mewir"), (("ke", "wi", "ri"), "kewir")]:
            self.assertEqual(final_i(word), short + "i")
            self.assertEqual(final_i(word, include_longer=True), short)
        for word in [("li",), ("li", "ri"), ("pe", "né", "li"), ("pe", "ne", "lí"),
                     ("ge", "di", "si"), ("mi", "la"), ("lir",)]:
            self.assertEqual(final_i(word, include_longer=True), final_i(word))

    def test_owner_boundary(self):
        self.assertEqual(owner_boundary(("pe", "ne", "li"), "mi"), ("penel mi", "penelimi"))
        self.assertEqual(owner_boundary(("ko", "lu", "li"), "ti"), ("kolul ti", "koluliti"))
        for noun in [("mi", "mon"), ("pe", "nel"), ("ko", "lul"), ("pe", "ne", "lí")]:
            for owner in ("mi", "ti"):
                separate, joined = owner_boundary(noun, owner)
                self.assertEqual(separate.replace(" ", ""), joined)
        with self.assertRaises(ValueError):
            owner_boundary(("pe", "nel"), "miva")

    def test_request_boundary(self):
        for pronoun in ("mi", "ti"):
            initial = pronoun[0]
            self.assertEqual(request_boundary(pronoun, "ijar"),
                             (pronoun + "ijar", initial + "ijar", initial + "ijar"))
            self.assertEqual(request_boundary(pronoun, "aen"),
                             (pronoun + "aen", pronoun + "aen", initial + "aen"))
            for word in ("xolor", "penel"):
                self.assertEqual(request_boundary(pronoun, word), (pronoun + word,) * 3)
        for pair in [("mi", "ia"), ("lir", "aen"), ("ti", "ijar penel")]:
            with self.assertRaises(ValueError):
                request_boundary(*pair)

    def test_final_ul_costs(self):
        self.assertEqual(final_ul(("tu", "li")), ("tul", "tu", "tu"))
        self.assertEqual(final_ul(("ro", "li")), ("rol",) * 3)
        self.assertEqual(final_ul(("sul",)), ("sul", "su", "sul"))
        self.assertEqual(final_ul(("te", "lul")), ("telul", "telu", "telul"))
        self.assertEqual(final_ul(("ko", "lu", "li")), ("kolul", "kolu", "kolu"))
        self.assertEqual(final_ul(("ko", "lul")), ("kolul", "kolu", "kolul"))

    def test_final_ul_controls(self):
        for word in [("tu", "lí"), ("leul",), ("lir",), ("ge", "di", "si"), ("tu",)]:
            self.assertEqual(final_ul(word), ("".join(word),) * 3)
        self.assertEqual(final_ul(("tu\u0301", "li")), ("túl", "tú", "tú"))

    def test_location_boundary(self):
        self.assertEqual(after_in("mahar"), ("inmahar", "immahar", "imahar"))
        for noun in ("pasal", "pazos", "buku"):
            self.assertEqual(after_in(noun), ("in" + noun, "im" + noun, "im" + noun))
        for noun in ("ro", "dom", "telir", "amma"):
            self.assertEqual(after_in(noun), ("in" + noun,) * 3)
        for bad in ("", "in mahar"):
            with self.assertRaises(ValueError):
                after_in(bad)

    def test_wait_cluster(self):
        self.assertEqual(initial_kr("krimel"), ("rimel", "kimel", "kirimel"))
        self.assertNotIn("kemel", initial_kr("krimel"))
        self.assertEqual(initial_kr("krim")[0], "rim")
        self.assertEqual(initial_kr("kris")[2], "kiris")
        self.assertEqual(initial_kr("krigum")[1], "kigum")
        self.assertNotIn("karil", initial_kr("kril"))
        for stem in ("kr", "klis", "krael", "kemel"):
            with self.assertRaises(ValueError):
                initial_kr(stem)

    def test_gate_names_and_landing_fire(self):
        sea = ("li", "ri")
        self.assertEqual(front_vowel_loss(sea), "lir")
        self.assertEqual(front_vowel_loss(FIRE), "mali")
        self.assertEqual(front_vowel_loss(sea) + front_vowel_loss(FIRE), "lirmali")
        self.assertEqual(front_vowel_loss(sea + FIRE), "lirimali")
        self.assertEqual(compare()["loss first"], "lirmal")

    def test_front_vowel_costs(self):
        for word, expected in [(("me", "ri"), "mer"), (("di", "li"), "dil"),
                               (("ta", "li"), "tali"), (("me", "li"), "mel"),
                               (("xe", "ri"), "xer"), (("ro", "li"), "roli")]:
            self.assertEqual(front_vowel_loss(word), expected)
        for word in [("me", "lí"), ("mi", "la"), ("ge", "di", "si"), ("mae", "li"),
                     ("moe", "li"), ("mie", "ri"), ("meu", "li"), ("mia", "li")]:
            self.assertEqual(front_vowel_loss(word), "".join(word))
        self.assertEqual(front_vowel_loss(("me\u0301", "li")), "mél")

    def test_road_and_route(self):
        self.assertEqual(route_orders(("ta", "le")), ("tale", "tali", "tali"))
        self.assertEqual(route_orders(("ta", "li")), ("tali",) * 3)
        self.assertEqual(route_orders(("ma", "re")), ("mare", "mari", "mari"))
        self.assertEqual(route_orders(("ma", "ri")), ("mari",) * 3)

    def test_only_early_raising_feeds_loss(self):
        self.assertEqual(route_orders(("me", "le")), ("mele", "mel", "meli"))
        self.assertEqual(route_orders(("me", "li")), ("mel",) * 3)
        self.assertEqual(route_orders(("li", "ri")), ("lir",) * 3)
        self.assertEqual(route_orders(("me\u0301", "re")), ("mére", "mér", "méri"))

    def test_raising_controls(self):
        for word in (("ta", "lé"), ("ma", "ré"), ("ta", "ke"), ("pe", "ne", "le"),
                     ("lir",), ("mi", "la"), ("ge", "di", "si"), FIRE):
            self.assertEqual(route_orders(word), ("".join(word),) * 3)

    def test_gate_clusters(self):
        self.assertEqual(initial_pr("pragul"), ("ragul", "pagul", "paragul"))
        self.assertEqual(initial_pr("prihel"), ("rihel", "pihel", "pirihel"))
        self.assertNotIn("paxul", initial_pr("pragul"))
        self.assertNotIn("pihes", initial_pr("prihel"))

    def test_same_pri_three_repairs(self):
        self.assertEqual(initial_pr("prisin")[0], "risin")
        self.assertEqual(initial_pr("priyen")[1], "piyen")
        self.assertEqual(initial_pr("prihis")[2], "pirihis")
        for bad in ("pr", "praen", "prien", "preu", "krim", "paxul", "apri"):
            with self.assertRaises(ValueError):
                initial_pr(bad)

    def test_medial_i_and_the_knowledge_family(self):
        self.assertEqual(medial_i(("pe", "si", "pa")), ("pesipa", "pespa", "pespa"))
        self.assertEqual(medial_i(("pe", "si", "pa", "ni")), ("pesipani", "pespani", "pespani"))
        self.assertEqual(medial_i(("ri", "ti", "si")), ("ritisi", "ritsi", "ritisi"))
        self.assertEqual(medial_i(("ri", "ti", "sa")), ("ritisa", "ritsa", "ritisa"))
        self.assertEqual(medial_i(("pe", "si", "ka")), ("pesika", "peska", "peska"))

    def test_medial_i_controls(self):
        for word in (("ge", "di", "si"), ("lir",), ("mi", "la"), ("pes", "pa"),
                     ("pe", "sí", "pa"), ("pe", "si", "pá"), ("pe", "sia", "pa"),
                     ("pe", "si", "tha"), ("pe", "si", "pra"), ("pe", "si", "pya"),
                     ("pe", "si")):
            self.assertEqual(medial_i(word), ("".join(word),) * 3)
        self.assertEqual(medial_i(("pe", "si\u0301", "pa")), ("pesípa",) * 3)
        self.assertEqual(medial_i(("pe\u0301", "si", "pa")), ("pésipa", "péspa", "péspa"))
        self.assertEqual(medial_i(("pe", "si", "pyn")), ("pesipyn", "pespyn", "pespyn"))
        with self.assertRaises(ValueError):
            medial_i(("pe", "", "pa"))

    def test_xer_changes_the_position_of_the_vowel(self):
        self.assertEqual(xer_boundary(("pe", "si", "pa")), ("xer pespa", "xerpesipa"))
        self.assertEqual(xer_boundary(("me", "li")), ("xer mel", "xermeli"))
        self.assertEqual(xer_boundary(("pe", "sí", "pa")), ("xer pesípa", "xerpesípa"))

    def test_short_inputs_leave_the_boundary_undecided(self):
        for verb in (("pes", "pa"), ("mel",), ("tin",), ("tes",)):
            separate, joined = xer_boundary(verb)
            self.assertEqual(separate, "xer " + "".join(verb))
            self.assertEqual(joined, separate.replace(" ", ""))
        with self.assertRaises(ValueError):
            xer_boundary(())

    def test_newly_exposed_r_only_drops_late(self):
        for verb in ("tes", "tal"):
            full, short = "xer " + verb, "xe " + verb
            self.assertEqual(r_before_t(("xe", "ri"), verb), (full, full, short))
            self.assertEqual(r_before_t(("xer",), verb), (full, short, short))
        self.assertEqual(r_before_t(("ki", "ri"), "tel"), ("kir tel", "kir tel", "ki tel"))
        self.assertEqual(r_before_t(("kir",), "tel"), ("kir tel", "ki tel", "ki tel"))
        self.assertEqual(r_before_t(("ma", "har"), "ti"), ("mahar ti", "maha ti", "maha ti"))

    def test_r_loss_requires_a_boundary_with_plain_t(self):
        self.assertEqual(r_before_t(("xe", "ri"), "pespa"), ("xer pespa",) * 3)
        self.assertEqual(r_before_t(("lir",), "thyvél"), ("lir thyvél",) * 3)
        self.assertEqual(r_before_t(("xe", "ri\u0301"), "tal"), ("xerí tal",) * 3)
        self.assertEqual(r_before_t(("me", "li"), "ti"), ("mel ti",) * 3)
        for following in ("", "tal ni"):
            with self.assertRaises(ValueError):
                r_before_t(("xer",), following)

    def test_rounding_before_cluster_loss_avoids_one_merger(self):
        self.assertEqual(pl_orders("pledal"), ("pedal", "pedul", "pedul"))
        self.assertEqual(pl_orders("plifal"), ("pifal", "piful", "piful"))
        self.assertEqual(pl_orders("pifal"), ("pifal", "pifal", "piful"))
        self.assertEqual(pl_orders("plakal"), ("pakal", "pakul", "pakul"))
        self.assertEqual(pl_orders("pasal"), ("pasal", "pasal", "pasul"))

    def test_pl_trial_scope(self):
        for stem in ("pedul", "pledalal", "plal", "plédal", "pledál", "plaeal",
                     "pleral mi", "pralal", "mila", "lir"):
            with self.assertRaises(ValueError):
                pl_orders(stem)

    def test_wage_and_gift_under_si_loss(self):
        for first in ("po", "mu", "xu"):
            self.assertEqual(final_si((first, "si")), (first + "si", first + "s", first + "s"))
        self.assertEqual(final_si(("pa", "si")), ("pasi", "pas", "pasi"))
        self.assertEqual(final_si(("ka", "va", "si")), ("kavasi", "kavas", "kavasi"))
        self.assertEqual(final_si(("pi", "le", "si")), ("pilesi", "piles", "pilesi"))
        self.assertEqual(final_si(("ge", "di", "si")), ("gedisi", "gedis", "gedisi"))

    def test_si_boundaries_and_stress(self):
        self.assertEqual(final_si(("peu", "si")), ("peusi", "peus", "peusi"))
        self.assertEqual(final_si(("mo\u0301", "si")), ("mósi", "mós", "mós"))
        self.assertEqual(final_si(("po", "si\u0301")), ("posí",) * 3)
        for word in (("si",), ("pos",), ("li", "ri"), ("mi", "la"), ("xu", "si", "mi"),
                     ("pa", "sii"), ("pa", "lú", "si")):
            self.assertEqual(final_si(word), ("".join(word),) * 3)
        with self.assertRaises(ValueError):
            final_si(("po", ""))

    def test_glide_after_rounded_and_unrounded_vowels(self):
        self.assertEqual(glide_trial(("u", "us")), ("uus", "uyus", "uwus"))
        self.assertEqual(glide_trial(("mu", "un")), ("muun", "muyun", "muwun"))
        self.assertEqual(glide_trial(("ko", "ar")), ("koar", "koyar", "kowar"))
        self.assertEqual(glide_trial(("pe", "am")), ("peam", "peyam", "peyam"))
        self.assertEqual(glide_trial(("me", "ir")), ("meir", "meyir", "meyir"))
        self.assertEqual(glide_trial(("ko", "i\u0301s")), ("koís", "koyís", "kowís"))

    def test_glide_requires_two_simple_vowels_across_a_break(self):
        for word in (("u", "yus"), ("ko", "war"), ("thy", "vél"), ("pe", "yam"),
                     ("aen",), ("ia",), ("eu", "an"), ("me", "aen"), ("li", "ri"),
                     ("ge", "di", "si"), ("mi", "la"), ("lir",)):
            self.assertEqual(glide_trial(word), ("".join(word),) * 3)
        with self.assertRaises(ValueError):
            glide_trial(("u", ""))

    def test_early_weakening_blocks_i_loss_and_early_loss_protects_p(self):
        self.assertEqual(p_orders(("pe", "si", "pa")), ("pespa", "pesifa", "pespa"))
        self.assertEqual(p_orders(("pe", "si\u0301", "pa")), ("pesípa", "pesífa", "pesífa"))
        self.assertEqual(p_orders(("pe", "si", "ta")), ("pesta",) * 3)

    def test_weakening_costs(self):
        for left, right in (("mo", "pim"), ("pa", "pin"), ("e", "pin"),
                            ("ta", "pa"), ("xe", "pal"), ("pa", "pim")):
            weak = left + "f" + right[1:]
            self.assertEqual(p_orders((left, right)), (left + right, weak, weak))

    def test_p_requires_simple_flanking_vowels(self):
        for word in (("pes", "pa"), ("mo", "fim"), ("pa", "si"), ("mae", "pa"),
                     ("mo", "pie"), ("thy", "vél"), ("ge", "di", "si"), ("kir",)):
            self.assertEqual(p_orders(word), ("".join(word),) * 3)

    def test_kl_insertion_can_be_distinguished_only_away_from_e(self):
        self.assertEqual(kl_repairs("klus"), ("lus", "kulus", "kelus"))
        self.assertEqual(kl_repairs("klun"), ("lun", "kulun", "kelun"))
        self.assertEqual(kl_repairs("klis"), ("lis", "kilis", "kelis"))
        self.assertEqual(kl_repairs("klenos"), ("lenos", "kelenos", "kelenos"))

    def test_kl_collisions_and_scope(self):
        self.assertEqual(kl_repairs("klir")[0], "lir")  # duck would sound like sea
        self.assertEqual(kl_repairs("klos")[2], "kelos")  # broom like cliff
        for stem in ("kl", "kelus", "klia", "kleu", "Thyvél", "Brian"):
            with self.assertRaises(ValueError):
                kl_repairs(stem)

    def test_citation_vowel_shields_the_crocodile_only_early(self):
        self.assertEqual(or_orders(("ta", "sor")), ("tasor", "tasur", "tasur"))
        self.assertEqual(or_orders(("ta", "sor"), "a"), ("tasor", "tasor", "tasur"))
        self.assertEqual(or_orders(("ta", "sur")), ("tasur",) * 3)
        for stem, ending in ((("pu", "ror"), "i"), (("te", "lor"), "e"), (("me", "ror"), "o")):
            base = "".join(stem)
            self.assertEqual(or_orders(stem, ending), (base, base, base[:-2] + "ur"))
        self.assertEqual(or_orders(("xo", "lor")), ("xolor", "xolur", "xolur"))

    def test_raising_respects_stress_and_marked_endings(self):
        self.assertEqual(or_orders(("ta", "so\u0301r")), ("tasór",) * 3)
        for word in (("dor",), ("pu", "ro", "ri"), ("ta", "so", "ra"), ("mi", "la"),
                     ("thy", "vél"), ("ge", "di", "si"), ("li", "ri")):
            self.assertEqual(or_orders(word), ("".join(word),) * 3)
        with self.assertRaises(ValueError):
            or_orders(("ta", "sor"), "wen")

    def test_early_n_shortening_can_make_ready_sound_like_start(self):
        ready = n_before_ni(("ve", "len"), "ni")
        start = n_before_ni(("vel",), "ni")
        self.assertEqual(ready, ("velen ni", "vel ni", "vele ni"))
        self.assertEqual(start, ("vel ni",) * 3)
        self.assertEqual(n_before_ni(("ta", "len"), "ni"), ("talen ni", "tali ni", "tale ni"))
        self.assertEqual(n_before_ni(("mo", "ken"), "ni"), ("moken ni", "moke ni", "moke ni"))

    def test_n_shortening_respects_stress_and_the_pronoun(self):
        self.assertEqual(n_before_ni(("ve", "le\u0301n"), "ni"), ("velén ni", "velé ni", "velé ni"))
        for who in ("mi", "ti"):
            self.assertEqual(n_before_ni(("ve", "len"), who), ("velen " + who,) * 3)
        with self.assertRaises(ValueError):
            n_before_ni(("ve", "len"), "mi ni")
        with self.assertRaises(ValueError):
            n_before_ni(("vele", "n"), "ni")

    def test_voicing_scope(self):
        self.assertEqual(voicing_trial(("ren", "so")), ("renso", "renso", "renzo"))
        self.assertEqual(voicing_trial(("te", "xem")), ("texem", "tejem", "tejem"))
        self.assertEqual(voicing_trial(("pa", "sal")), ("pasal", "pazal", "pazal"))
        self.assertEqual(voicing_trial(("ta", "xo\u0301m")), ("taxóm", "tajóm", "tajóm"))
        for word in (("ren", "zo"), ("pa", "ma"), ("xom",), ("an", "sta"),
                     ("al", "so"), ("ge", "di", "si"), ("li", "r")):
            self.assertEqual(voicing_trial(word), ("".join(word),) * 3)

    def test_table_can_vary_by_pace_or_accent(self):
        word = ("pa", "sal")
        self.assertEqual(voicing_options(word), ("pasal",))
        for quick, accent in ((True, False), (False, True), (True, True)):
            self.assertEqual(voicing_options(word, quick=quick, voicing_accent=accent),
                             ("pasal", "pazal"))

    def test_recent_voicing_spreads_by_word(self):
        # Even another intervocalic s stays put in the limited trial.
        self.assertEqual(voicing_trial(("ta", "sur"))[1], "tazur")
        self.assertEqual(voicing_trial(("ta", "xom"))[1], "tajom")
        for word in (("ta", "sur"), ("ta", "xom"), ("pa", "zos"), ("te", "jem"),
                     ("ren", "zo"), ("pa", "ma"), ("ge", "di", "si"), ("lir",)):
            self.assertEqual(voicing_options(word, quick=True, voicing_accent=True),
                             ("".join(word),))

    def test_needle_stem_and_citation_have_different_chronologies(self):
        self.assertEqual(needle_orders(("klu", "ri")), ("kur", "kur", "ku"))
        self.assertEqual(needle_orders(("klur",)), ("kur", "ku", "ku"))
        self.assertEqual(needle_orders(("klu", "rí")), ("kurí",) * 3)
        self.assertEqual(needle_orders(("ku",)), ("ku",) * 3)

    def test_cost_of_the_needle_rules(self):
        self.assertEqual(needle_orders(("klir",)), ("kir",) * 3)
        self.assertEqual(needle_orders(("li", "ri")), ("lir",) * 3)
        self.assertEqual(needle_orders(("ta", "sur")), ("tasur", "tasu", "tasu"))
        self.assertEqual(needle_orders(("leu", "ri")), ("leur",) * 3)
        self.assertEqual(needle_orders(("ku", "ran")), ("kuran",) * 3)
        with self.assertRaises(ValueError):
            needle_orders(())

    def test_break_and_cold(self):
        self.assertEqual(pl_repairs("plim"), ("pim", "pilim", "pilim", "pelim"))
        self.assertEqual(pl_repairs("plam"), ("pam", "palam", "pilam", "pelam"))
        self.assertEqual(pl_repairs("plor"), ("por", "polor", "pilor", "pelor"))
        self.assertEqual(pl_repairs("plir")[-1], "pelir")
        self.assertNotIn("palin", pl_repairs("plin"))

    def test_pl_trials_require_a_cluster_and_simple_vowel(self):
        for stem in ("pim", "pilim", "klim", "pl", "pleum", "plia"):
            with self.subTest(stem=stem), self.assertRaises(ValueError):
                pl_repairs(stem)

    def test_weak_syllable_and_citation_ending_can_agree(self):
        self.assertEqual(landing_i(("ka", "le", "ni"), citation_i=True),
                         ("kaleni", "kalen", "kalen"))
        self.assertEqual(landing_i(("te", "ra", "si"), citation_i=True),
                         ("terasi", "teras", "teras"))

    def test_citation_is_independent_of_spelling_and_stress(self):
        self.assertEqual(landing_i(("mu", "ni"), citation_i=True), ("muni", "muni", "mun"))
        self.assertEqual(landing_i(("ge", "di", "si")), ("gedisi", "gedis", "gedisi"))
        self.assertEqual(landing_i(("te", "ra", "si")), ("terasi", "teras", "terasi"))
        self.assertEqual(landing_i(("te", "ra\u0301", "si")), ("terási",) * 3)
        for word in (("pa", "si"), ("li", "ri"), ("lir", "ma", "li"), ("ka", "le", "ní")):
            self.assertEqual(landing_i(word), ("".join(word),) * 3)
        with self.assertRaises(ValueError):
            landing_i(("ka", "len"), citation_i=True)

    def test_wait_and_glacier_do_not_distinguish_the_orders(self):
        self.assertEqual(wait_orders("krimel"), ("kimel", "kemel", "kemel"))
        self.assertEqual(wait_orders("krimer"), ("kimer", "kemer", "kemer"))
        self.assertEqual(wait_orders("krigum"), ("kigum",) * 3)

    def test_only_late_lowering_reaches_original_plain_k(self):
        self.assertEqual(wait_orders("kikel"), ("kikel", "kikel", "kekel"))
        self.assertEqual(wait_orders("kizes"), ("kizes", "kizes", "kezes"))
        for stem in ("kir", "krim", "krem", "krimél", "kriarel", "krimel mi"):
            with self.subTest(stem=stem), self.assertRaises(ValueError):
                wait_orders(stem)
