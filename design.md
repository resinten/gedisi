# Design notebook · 01

## Sound brief

Celtic and Gaelic sounds lead. A secondary Arabic and Hebrew influence, especially the quality the designer hears in Spanish, is welcome. This is an original language. We can audition that influence through the balance of vowels, h and ch before expanding the inventory.

| Spelling | Reading | Status |
|---|---|---|
| x | /ʃ/ as in ship | requested |
| c | /tʃ/ as in church | requested |
| ch | /x/ as in loch | requested |
| i | /i/ as in see | confirmed in lir, mir, kir and Gedisi |
| ae | /eɪ/ as in lane | aen rhymes with lane |
| oe | /eɪ/ like ae | trial merger, reserve for historical spellings and names |
| ie | /ɪə/ as in near without r | still open |
| ia | /aɪ.ə/ in Brian (BRY-uhn) | name reading, test productive use separately |
| a, e, o, u | /a ɛ o u/ | trial values |
| g, r | hard g and a light tap, English r welcome | trial values |

The three anchor readings are aen (AYN), lir (LEER) and Gedisi (GEH-dee-see). Try first-syllable stress for ordinary roots. Give names their speakers’ pronunciation. Brian keeps its initial br and two syllables.

Before extending ia to everyday words, try Ia (yes) aloud as EYE-uh, ee-ah and yah. The field card spelling stays unchanged. For new roots prefer ae over oe and never rely on that spelling distinction to tell two meanings apart.

Lir (sea), mir (three) and kir (two) rhyme with English leer, meer and keer. Test the counting pair aloud against background noise at a faire.

## Sound audition 01

Brian selected Aelir, Charen, Miravel, Oeren and especially Belach, which sounded magical. Keep all five unassigned. The spelling Oeren is a favorite even while its vowel remains provisional.

Run [wordgen.py](wordgen.py) with an optional integer seed. The short list samples hand-written syllable patterns with twice as many slots for Belach, including a softer ending for comparison. These are stylistic probes. They are not derived words or established ancestors. The generator folds oe into ae when screening duplicates within a round and against the anchors. Check the full lexicon before adopting any form.

Take 2 used sh in shal. Write xal for six to retain the sound. Try dech for ten with the new loch sound. Compare dec aloud before freezing it. Avoid blindly respelling old x words.

Sound audition only, no meanings assigned yet. Try caen / chaen / xaen, then hiel / hoel. Ask a friend to repeat them after one hearing.

## Everyday grammar · working proposal

Use verb–subject–object order. Put ha first for a yes/no question, ke before the verb for negation. Use both in that order. Keep verbs unchanged across speakers. Put a number before a noun and leave the noun bare.

Use light agglutination. For the first lessons allow at most one productive affix per word, favoring a suffix. The field card needs zero. If a form starts to repeat syllables like gar-ga-ra-rul, try separate words and read the whole line at normal speed. Keep poetic distinctions optional.

## Translation contract

Preserve quantities as integers between parsing and speech. Decimal 12, dozenal 10 and dor all map to the same value. Never infer the base of an unmarked input from its digits. The CLI defaults to decimal for digit strings. A future English parser must distinguish one order for three loaves from three orders for one loaf.

Retain the Take 2 order aen, kir, mir, mila and the place words dor, sul, bel. Fractions, ordinals, larger values and currency subdivisions are future work. Test roles, polarity and amounts independently of spelling.
