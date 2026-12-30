# The second blue tail

*Historical notebook 07 · proposed custom, dialogue and reconstruction*

The winter after [the blanket came home](red-fish.md), a girl came down from the upper houses to learn the little running stitch that made the scales. She got as far as the seventh fish and stopped.

“Have you any blue?”

“We’ve plenty of red now,” said the cook’s daughter.

“But how will he know which way to swim?”

By spring half the blankets that went out on the ferry had one blue tail.

That autumn the cook’s daughter lent hers to a crew sleeping aboard. When the boy brought the bedding ashore he had two rolls under his arms. He offered her the thicker one.

“**Ha xus mimon?**” Is it the same blanket?

He looked at the binding. “**Xus lohon.**” Same pattern.

She made him feel inside the hem. He knew the lump he was looking for. He’d sewn his first patch there and knotted the thread nine times to keep it in.

“**Tir mimon.**” Different blanket.

He held up the other roll. “This one’s nearly worn through.”

“**Talen xus mimon.**” Bring back the same blanket.

“Why?”

“I want to show your sister how much better you’ve got.”

## When a repair becomes a pattern

Suppose the boat crews once answered a question about a blanket by describing its border. Once other households copied the blue tail, that answer could send the warmest bedding to the wrong door. Try a local habit of repeating the comparison with the noun changed. **Xus** says what matches and **tir** says what differs. The noun tells you what to check against the loan.

The [Take 2 lexicon](https://github.com/resinten/sairlish/blob/main/spec/take2/lexicon.json) uses *xus* for both “similar” and “identical,” *tir* for “other” and *lohon* for a pattern. Keep the [table words](../games/two-oar/calls.md). In this particular exchange *xus mimon* singles out the original blanket because both speakers know which loan they mean. Outside that setting a bare *xus* can still mean “alike.”

Try the reverse. A torn border comes off and a row of birds goes on. **Tir lohon. Xus mimon.** Different pattern. Same blanket. The two clauses also work as a [lesson with tiles](../learning/return.md#the-hidden-dot).

## Could the two verbs have shared an ending?

Try reconstructing both with a final unstressed *i*. The [first sound trial](README.md#reconstruction-trial-01) gives \*ti.ri → *tir* but \*xu.si → *xusi*. Only the first has the right consonant for loss. The longer Take 2 forms *tirimi* “difference” and *xusimi* “similarity” would both survive intact. Their medial vowels tell us little about the ends of free verbs.

For now keep short \*tir and \*xus as the simpler proposal. The rule leaves both alone. The invented pair tests a prediction and supplies no independent evidence for either ancestry. No learner needs an ending here.

## At the landing

For a scene with one loan, record which object went out. Keep that identity through a repair. A copy gets its own identity even if it carries the very same design. A carrier can settle the loan by handing the original to the lender. A matching border, a spoken assurance and a delivery to the wrong house all leave it open.

The [comparison trial](../ferry_match.py) takes the two observations and the actual recipient. It assumes the caller supplies the original from this loan and knows which object came back. It cannot identify a blanket from its stitching. Run `python -m unittest test_ferry_match test_ferry_trial` to check the scene and the sound predictions.
