# Both hands

*Historical notebook 08 · a proposed sail-loft custom and speech trial*

By the time [the girl from the upper houses](blue-tail.md) came to work in the sail loft, she could sew a row of fish by feel. On her first morning the sailmaker cut one out of an old blanket and gave it to her.

“Turn it over.”

On the back, the cloth had gathered into little ridges between the fish.

“Now imagine the wind filling every one of those pockets.”

The ferry sail lay across the floor. She watched him lay a patch over a tear. When he took up the needle she put her hand over his.

“**Ha xer mel ti?**” Will you show me how?

“I thought I was.”

“If you do it on that one, what will I do when you’re done?”

He fetched a scrap and split it with his knife.

For the rest of the morning she worked beside him on scraps. Each time he stood up to take a look she picked up the cloth and held it against the window. By noon he could tell which patch was hers only by the little blue fish in the corner.

She knelt by the ferry sail. Before she had the first stitch in, the weight of the canvas pulled the patch sideways.

“**Ha xom ti polim?**” Will you hold the cloth?

He sat down on the floor. It took both his hands.

That evening the ferryman came to collect the sail. “Who mended it?”

“**Efin mi kamarel.**” I mended the sail.

“And what did you do all day?” he asked the sailmaker.

The sailmaker looked at his palms. The girl turned to him and grinned. “**Xom ti polim.**” You held the cloth.

## Why the demonstration moved to a scrap

Imagine that the loft began keeping a basket of torn offcuts by the door. With the next crossing due, an experienced hand could finish a small repair in the time it took to explain it. A learner who wanted a turn had to get the demonstration off the sail.

The [Take 2 lexicon](https://github.com/resinten/sairlish/blob/main/spec/take2/lexicon.json) gives *xer mel* a broad range from pointing something out to showing it. Try a local narrowing. Ask **Ha xer mel ti?** while a job is in view and the teacher reaches for a scrap. The words come to mean “show me how” even outside the loft. The scrap is a local courtesy. It needn’t travel with the phrase.

*Kajol* means help. A friend might help by finishing the job. Asking them to *xom* (hold) names the part you want them to take. Try [folding a blanket together](../learning/second-pair.md) before learning the rest.

## What she can say about the stitch

| Gedisi | Meaning here | What remains open |
|---|---|---|
| Mel mi lohon. | I see the pattern. | Can I repeat it? |
| Tin mi lohon. | I’m learning the pattern. | Can I recall it tomorrow? |
| Pespa mi lohon. | I know the pattern. | Can I sew it? |
| Arul mi. | I can do it. | Have I done it on this sail? |
| Efin mi kamarel. | I mended the sail. | Did I have help? |

These are separate claims. The speaker might know the pattern by touch. *Pespa* reports familiarity here and *arul* takes its task from the conversation. Neither encodes working alone. In a playable scene, let the apprentice mend the sail while the teacher holds it. Keep a demonstration on a scrap separate from the repair. The [line reader](../sail_loft.py) identifies a reported actor for the action named. It cannot certify the work.

## Which endings could the loft have lost?

Try the [earlier timing experiment](red-fish.md) on three further Take 2 pairs. An asterisk marks invented Proto-Gedisi inputs. In the first column of predictions, attach the noun ending before loss of final unstressed *i* after *l* or *r* in a two-syllable word. In the second, attach it afterward.

| Earlier input | Noun ending early | Noun ending late | Take 2 noun |
|---|---|---|---|
| \*mar + i → ma.ri | mar | mari | work |
| \*kewir + i → ke.wi.ri | kewiri | kewiri | knife |
| \*kajol + i → ka.jo.li | kajoli | kajoli | help |

The short pair *mar* “work” and *mari* “a job” could merge. The knife and help words each have three syllables after joining, so both histories predict the same result for them. They let us catch a rule that strips every final *ri* or *li* regardless of length. They cannot tell us when the ending arose. Keeping all three vowels also works if there was no loss at all.

Run `python ferry_trial.py` and `python -m unittest` from the repository root. The earlier design supplies comparison targets. The story, dialogue and generated predictions supply no independent evidence for the reconstruction.
