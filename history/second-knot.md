# The second knot

*Proposed river mouth story, meal custom and reconstruction*

By the time the pupil got the [basket of early apples](two-banks.md) across, the teacher had put away his fiddle. He took the apple off the string.

“**Ha xer tal ko pazos?**” Who sent the basket?

“The keeper up at the grove.”

“**Ha xom ko pazos?**” Who carried the basket?

“**Xom mi pazos.**” I carried it.

“Then how did you manage the fiddle?”

The boy looked back across the river. On the far bank the keeper was walking up and down with his fiddle case over her head.

“Ah,” said the boy. “I did wonder why she kept waving.”

He remembered the rest of the message. “She said to tell you your sister can play either part too.”

The teacher bit into the apple. The first bite came away pink. He tried another from the basket. White all through. He turned the apples over until he found one with the same red freckles round the stalk as the one on the string.

He pulled the string free and tied the second freckled apple to the handle of the boy’s supper bag.

“**Kegil do ko?**” Who’s the apple for?

“Your boatwoman. She knows where the tree is.”

“Does she want the apple?”

“She wants the pips.”

The boy started down the steps. The teacher called after him.

“What are you bringing back?”

The boy counted on his fingers. “The pips go to the boatwoman. The bag comes home with me.”

Across the water the keeper began to wave again.

## Who gets the knot?

Suppose the river families send their children out to gather early fruit. A grower looking for a particular tree sends one apple back with the pickers, tied outside the bag so someone can show it to the right person before the cook cuts it up. A stem sometimes pulls free on the crossing. The child presents an empty loop and a handful of apples. The cook asks **Xemali do ko?** “Who’s the knot for?” Knowing the name gives them someone to ask which apple to put aside.

Try the question a generation later at the ferry supper. A cook has kept a heel of bread under a bowl for a late arrival. An island child lifts the bowl and asks **Xemali do ko?** The cook answers with the boatwoman’s name. Nobody has tied up bread in that kitchen for years.

[Take 2](https://github.com/resinten/sairlish/blob/71ccc9f6a2e46c2f533adbc10deb180d3f7d3277/spec/take2/lexicon.json) supplies *xemal* “tie,” *xemali* “knot” and *kegil* for several tree fruits. Try **Xemal mi kegil.** “I tie the apple on.” Keep **xemar** for trading. The proposed new sense of **xemali** is a portion someone has singled out. Use it only when the group knows which portion is at issue. One could set aside a worker’s agreed breakfast this way. Calling it a knot leaves open whether it was a [gift](last-coin.md).

On the way out, the basket and its special apple were both for the teacher. On the way back, the boy has his supper and the boatwoman has a claim on the fruit. In a playable scene let the player learn the name, move the fruit and pass on the bag separately. A loose loop can prompt a question. It can’t identify the apple on its own.

## What kept the last vowel?

Try two explanations for why *xemali* might survive the [wider loss of final i](second-bowl.md). Run `python ferry_trial.py`. Begin with two or more syllables, stress on the first and final *li* or *ri*. The baseline drops the last vowel.

- **Vowel environment.** Spare the vowel if the preceding syllable ends in simple *a*. This extends the question about [fire and sea](two-gates.md) to longer words.
- **Relative age.** Run the baseline before forming new nouns from verbs. Explicitly try *xemal* + *i*, *xemar* + *i* and *kewir* + *i* as late formations. Treat the bench and fiddle as older whole words. The inputs borrow earlier design spellings. The dates are invented.

| Proposed input | Wide loss | Spare after a + l/r | Form three nouns late |
|---|---|---|---|
| \*xe.ma.li · knot | xemal | xemali | xemali |
| \*xe.ma.ri · goods | xemar | xemari | xemari |
| \*ke.wi.ri · knife | kewir | kewir | kewiri |
| \*me.wi.ri · bench | mewir | mewir | mewir |
| \*ka.fi.li · fiddle | kafil | kafil | kafil |
| \*ma.li · fire | mal | mali | mal |
| \*li.ri · sea | lir | lir | lir |

The knot and the goods give the same answer under both alternatives. The knife and bench differ only in their first consonant. The vowel account loses the distinction between *kewir* “cut” and *kewiri* “knife.” Later formation can save the knife but still gives *mal* for fire. Combining both repairs would fit this small table by construction. Leave the history open and keep **mali** and **lir** intact. Neither the story nor the generated comparisons supply independent evidence.

[Pass the basket at camp](../learning/second-knot.md)
