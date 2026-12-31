# The last loaf went twice

*Historical notebook 10 · proposed market custom and speech trial*

Three friends told the apprentice that the baker had sold his last loaf.

“[How many sails?](one-sail.md)” she asked.

“One,” they admitted.

She went down to the oven. Five loaves sat on the cooling board. There was a length of blue cord between the third and fourth.

“**Mel mi fen puror.**” I see five loaves.

“So do I,” said the baker.

“**Ha bi puror do xemare?**” Is there any bread left to buy?

“**Bi kir puror do xemare.**” There are two loaves for sale.

She bought both. The baker lifted the cord and began to coil it.

“Then what did you sell my friends?”

“The last loaf of the morning batch. They were kind enough to tell everybody. I’ve had the whole afternoon to myself.”

At dusk the tide brought *Thyvél* home. The skipper came in with an empty basket and went out with three loaves. No money changed hands. She’d paid before she sailed.

## The cord on the board

Imagine that ferry crews began paying on the outward trip so someone would bake for them even when the tide brought them back after the stalls closed. On the landing side of the cord the baker put what he owed the boats. On the street side he put what anyone could buy. Both sides needed air while the bread cooled.

A child sent to count bread for supper learned to ask which side to count. Try a shift in the local question. At first *do xemare* describes why a loaf was put on the street side. Later a traveler can ask **Ha bi puror do xemare?** even at a stall with no cord. The question still works if the baker keeps the loaves out of sight.

The [field card](../learning/field-card.md#the-cord-on-the-board) lets two friends run the stall with five counters. Only the baker knows how many belong to the crew.

## What the baker counts

The [Take 2 lexicon](https://github.com/resinten/sairlish/blob/main/spec/take2/lexicon.json) uses *bi* for existence and builds possession by adding an owner. Here **Ha bi puror?** just asks whether there’s bread. A customer might understand an offer from the setting. The baker can still truthfully answer yes when every loaf is spoken for.

*Xom* can mean holding something for someone. Take 2 also offers *shalti* for keeping, *xin* for remaining and *xetal* for surplus. A prepaid loaf can remain on the board without being surplus. Keep *xin* for [dwelling](hearth-hearing.md) in the beginner lessons.

*Xemar* covers buying and selling. Try **puror do xemare** (“bread for sale”) on the pattern of [*kora do Kir Peyam*](../games/two-oar/calls.md) (“tiles for Two Oar”). The noun *xemare* names the activity. The phrase leaves price, payment and the identities of buyer and seller open. In this exchange “left” comes from arriving late.

## The four endings

Take 2 groups *xemara* (trader), *xemare* (exchange or sale), *xemari* (goods) and *xemaro* (market). Teach just *xemare* here. A noisy stall is a poor place to introduce four words that differ only at the end.

Would the [proposed loss of final i](README.md#reconstruction-trial-01) turn the goods back into the verb? With initial stress, hypothetical \*xe.ma.ri keeps its last vowel because it has three syllables. Compare \*ma.ri → *mar* in [the loft trial](both-hands.md). This comparison tests length alone. It implies no shared root. All four trade words also survive if there was no loss. Their generated forms cannot decide the history.

Run `python -m unittest test_gedisi.BreadStallTest test_ferry_trial`. The [stall model](../gedisi.py) covers one board with two groups of loaves. A new sale can draw only from the street side. A customer asking for three has yet to buy anything.
