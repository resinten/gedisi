# The first beat

*Proposed Sea Gate story and history of a question*

On the morning the [white spoke](wheel-track.md) finally went up, the baker sent his youngest down the slip with a basket. The ferry lay a shout away, waiting for the tide to float her off the mud.

“**Ha var ko puror?**” Who wants bread?

“**Ia!**” Yes!

The girl put down the basket. She could pick out her brother’s voice in a gale.

“I know you do. Who else?”

Three hands went up. Her brother had put up both of his.

She pointed at him. “**Ha var ti kos puror?**” How many loaves do you want?

“**Var mi kir puror.**” I want two loaves.

He put one hand down to take the line. The third hand on the boat came down too.

“**Ha var ti puror?**” she called to its owner. Do you want bread?

“**Ke.**” No.

“Then what was the hand for?”

“I was waving to my daughter.”

The girl waved back.

## Whose turn to speak?

Suppose the crew once called **Ha!** on its own to get a face turned their way. A hand on shore looked up and waited. The boat could then ask for a name, a count or a simple yes. As children took the calls into the bakehouse, the pause grew shorter. Eventually they used *ha* even with someone already looking at them across the table. In this proposal the old attention call has become the first beat of a full question.

The reply starts without *ha*. In a short exchange both people can already see what needs filling in. [**Mun ti?**](../learning/names.md) “Your name?” and [**Le ko?**](../learning/bog-song.md) “With whom?” work with a rise in the voice.

Try the same opening in the [seed questions](shared-gate.md). The [Take 2 renderer](https://github.com/resinten/sairlish/blob/71ccc9f6a2e46c2f533adbc10deb180d3f7d3277/sairlish/take2_realizer.py) already put *ha* at the front of an interrogative chain. That design also fits an inherited question marker with no earlier attention call. The story and generated trials give no independent evidence for either origin.

## Could the gate swallow a question?

At the gate, **Ha arul xotan?** asks whether the cart can get through. **Arul xotan.** reports that it can. Try weakening the initial *h* of a proposed unstressed marker and merging two identical *a* vowels where the marker meets the verb. Compare the sounds alone, ignoring pauses and pitch. Run `python ferry_trial.py`.

| Proposed input | Keep both | Lose h | Merge aa | Both changes |
|---|---|---|---|---|
| \*ha arul | haarul | aarul | harul | arul |
| \*ha ijar | haijar | aijar | haijar | aijar |
| \*ha var | havar | avar | havar | avar |

Only the first row loses every segment that distinguishes the question from the report. Neither change alone does it. Keep **hah AH-rool** in [the crossing lesson](../learning/crossing.md). A friend can answer a question about the cart without anyone moving it.
