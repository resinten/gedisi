# The wet scrap

*Historical notebook 34 · proposed landing custom, dialogue and sound trial*

At the turn of the tide, Vela liked to sit on the second step from the bottom and let the sea wash the flour out of the seams of her apron. The boy came down with a [blue-striped scrap](two-voices.md) he’d caught against the pile with his foot.

“Two loaves,” he said.

“Did she give you both?”

“She tried to. I told her you’d lost this.”

He put the scrap back in Vela’s little horn box. When she reached for her apron the sea had got most of it through the gap between the steps.

“**Ha tasur ti puror?**” Will you take the bread?

“**Ke.**”

He lay down on the landing, got his arm through to the shoulder and worked the hem free of a nail.

“**Ia.** Now I will.”

This time Vela tucked the scrap into the cuff of his shirt. The boy went back up the steps to the same two loaves.

“**Ha tasur mi puror?**” May I take the bread?

“**Ke.**”

He looked down at his cuff.

“Give me a moment,” said the baker’s cousin. “I’ve only just got the string round them again.”

She tied the knot. “**Ia.**”

At the foot of the steps he held out the bread. Vela had both hands full of wet apron. She offered him her wrist.

“Both of them?” he asked.

## What the cuff came to mean

Suppose runners on this landing use their cuffs because they need both hands on the wet steps. At first the buyer tucks the cloth in while the runner holds a rail. Then the runner starts offering a wrist in answer to the request. A child can turn up a cuff to volunteer for the walk before the baker tears the cloth.

Imagine two routes for the words. At the [game table](../games/two-oar/calls.md), **tasur** names taking a tile. At the landing, a question about taking the bread comes to ask about the whole walk. **Ha tasur ti puror?** can get a yes while the loaf is still in the oven. Try the same offer of a wrist by the campfire when someone needs a bag carried. Friends can learn the question without the gesture.

In the other direction, a runner asking **Ha tasur mi puror?** with a hand poised over the bread gives the baker time to object. As with [asking for a seat](basket.md), the occasion supplies the request for leave. After the shift those same words might be checking the division of work. If the action is clear and permission is still in doubt, ask **Ha pihes ti mi?** “Will you let me?” The listener decides, just as at [the gate](wheel-track.md).

## Which thing did you take?

The [Take 2 lexicon](https://github.com/resinten/sairlish/blob/71ccc9f6a2e46c2f533adbc10deb180d3f7d3277/spec/take2/lexicon.json) gives *tasur* for taking hold, *pihes* for permitting and *kuran* for accepting or receiving. Try a path from accepting an offered scrap to accepting the work it stands for. Use [*mari*](both-hands.md) for one job. The object matters.

| Speaker | Proposed line | What the listener learns |
|---|---|---|
| Runner at the boat | **Kuran mi mari.** | I accept the job. The bread can still be ashore. |
| Baker at the stall | **Pihes mi ti.** | I’ll let you. The bundle can still be on the board. |
| Runner after pickup | **Kuran mi puror.** | I received the bread. Vela may still be waiting. |
| Runner back at the boat | **Pas mi puror do Vela.** | I handed the bread to Vela. |

Keep *kuran* (KOO-rahn) in the notebook for now. Its second syllable has the *ra* sound Brian has found uncomfortable in some words. **Ia** answers either question in [the first lesson](../learning/pickup.md). For a familiar shared duty, [**Miva**](third-bundle.md) still works for “My turn.”

In a playable scene, the tear identifies the order. Finding the scrap can earn Vela’s thanks while the bread stays on the shelf. Let the runner change his answer and the baker change hers separately. Even two yeses leave the [actual handoff](second-bowl.md) to play.

## Could the last vowel have sheltered the bread?

Take 2 replaced *tis* “take” with *tasur* to avoid a close group of sounds. It also kept *tasor* “crocodile.” Try an invented verb \*ta.sor and the old project noun *tasora*, divided here as \*ta.sor+a. Could the two have come apart?

Use two-syllable stems with first stress except for the marked control. Try raising *o* to *u* in unstressed word-final *or*. Remove only an explicitly marked citation vowel, either before or after raising. A plus marks that vowel. The dots divide the bare stem. Run `python ferry_trial.py` for the comparison.

| Trial input | Remove ending only | Raise first | Raise last | Comparison |
|---|---|---|---|---|
| \*ta.sor | tasor | tasur | tasur | take |
| \*ta.sor+a | tasor | tasor | tasur | crocodile |
| \*ta.sur | tasur | tasur | tasur | inherited alternative |
| \*pu.ror+i | puror | puror | purur | bread |
| \*te.lor+e | telor | telor | telur | storm |
| \*me.ror+o | meror | meror | merur | tooth |
| \*xo.lor | xolor | xolur | xolur | dry |
| \*pe.sor | pesor | pesur | pesur | defend |
| \*ta.sór | tasór | tasór | tasór | stress control |

Early raising sees the *r* at the end of the proposed verb. In the noun the *a* still stands in the way. The bread behaves like the crocodile. For that test we borrowed just the *i* of the old *plirori* and put it on the modern stem. The *a* of **mila** stays part of its stem.

Both orders cost us *xolor*. Even narrowing the change to final *sor* costs *pesor*. The experiment also assumes bare verbs at the time of raising, although earlier project citations had *-wen*. Keep **tasur** as a whole stem. The older designs supply comparisons. Neither the story nor the computed matches provide independent evidence for a reconstruction.
