# A beat for the bread

*Historical notebook 32 · proposed stall custom, dialogue and reconstruction*

The tide had taken the bottom step. The ferry apprentice still had time to buy bread if the baker’s cousin could find the end of the string.

“**Var mi kir puror.**”

“**Uyus!**”

“**VAR MI KIR PUROR!**”

Three heads came up at the [Two Oar table](../games/two-oar/calls.md). The cousin had heard her perfectly well the first time. She could even have sung it back to her, all in one long word.

“**Luma!**”

The players slowed down. The apprentice took a great breath.

“**Sel mi. Ke mofim mi.**” I heard you. I didn’t understand.

The cousin put a finger on the counter. “**Uyus luma.**”

The apprentice watched the hands at the next table.

“**Var.**” Left. “**Mi.**” Right.

A tile slid home.

“**Kir.**” Left. “**Puror.**” Right.

“**Kir puror?**”

“**Ia.**”

The cousin cut the string with her teeth. By the time the apprentice had both loaves under her arm the game was running away again.

At the next crossing the cousin had a whole queue of children. For the price of a heel of bread she would say their names so fast they couldn’t tell where one left off and the next began.

## How the table lent the stall a word

Suppose the bakers rent out the long board between batches. Visiting crews learn **Luma!** there when the taps get ahead of their hands. The same people work both sides of the board. A bare pace call carries across it easily. Put **uyus** first and the person who just spoke knows whose turn it is. Eventually the two words travel together even to a stall without a game.

Try **Uyus luma!** as one familiar request. The [loading call](bell.md) supplies the action to repeat. The table supplies a way to space it out. The pause gives the listener a chance to find the beginning of *kir* or *mir*. It lasts just this once. Leave open whether *luma* can follow other verbs this way.

The [Take 2 lexicon](https://github.com/resinten/sairlish/blob/71ccc9f6a2e46c2f533adbc10deb180d3f7d3277/spec/take2/lexicon.json) supplies *sel* “hear,” *mofim* “understand” and *pespa* “know.” Try leaving the current call understood after the first two, as with [an answer already in view](white-spoke.md). A stallholder can say all three of these in the same conversation.

| Line | What the stallholder can say |
|---|---|
| **Sel mi.** | I heard you. Your voice reached me over [the drum](one-sail.md#a-drum-at-the-faire). |
| **Mofim mi.** | I understand. You want two loaves. |
| **Ke pespa mi.** | I don’t know. The baker hasn’t told me how many are for sale. |

In a playable scene, let **Ha mofim ti?** ask whether the message got through. Even a confident listener can offer the wrong count. Let the customer answer the count itself before the stallholder ties the string. Try [the lesson](../learning/pace.md) with a friend.

## Did the p have time to weaken?

Try an earlier *p* for the *f* in **mofim**. In a word of two or three syllables, let the *p* starting the final syllable weaken to *f* between two simple vowels. Compare doing this before and after [the loss of unstressed i after s](white-spoke.md#where-did-the-sp-come-from). Run `python ferry_trial.py` for all three paths.

| Proposed input | Vowel loss alone | Weaken p first | Weaken p last | Comparison |
|---|---|---|---|---|
| \*mo.pim | mopim | mofim | mofim | understand |
| \*mo.fim | mofim | mofim | mofim | inherited f |
| \*pa.pin | papin | pafin | pafin | drum |
| \*e.pin | epin | efin | efin | mend |
| \*pe.si.pa | pespa | pesifa | pespa | know |
| \*pe.sí.pa | pesípa | pesífa | pesífa | stress holds i |
| \*pes.pa | pespa | pespa | pespa | inherited cluster |
| \*ta.pa | tapa | tafa | tafa | thanks |
| \*xe.pal | xepal | xefal | xefal | steal |
| \*pa.pim | papim | pafim | pafim | well, cistern |

Start with \*pe.si.pa. If *i* goes first, *s* stands next to *p* and shields it. If *p* weakens first, the resulting *f* lets *i* survive. Starting with \*pes.pa makes the order impossible to tell.

Both orders cost us *tapa* and *xepal*. Even limiting the change to positions before *i* would still cost Take 2 *papim*. For now carry **mofim** forward with inherited *f*. Take 2 also records *mofim* as its Take 1 root. The starred forms were invented for this comparison. Neither the generated matches nor the scene add independent evidence for the change.
