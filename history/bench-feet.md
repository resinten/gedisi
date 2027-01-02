# Between the four feet

*Proposed landing custom, story and sound trial*

Before the boatwoman went inland she gave the boy the [three pips in sailcloth](water-line.md) to look after. He fitted the little packet into a bowl, put a second bowl over it, tucked the pair beneath the picking bench and went off to try the echo under the bridge with his fiddle.

When he came back there were two benches at the landing. The fruit pickers had brought theirs down to eat with the crew.

“**Rim kia?**” Where are the seeds?

“**In penel.**” In the bowl.

“**Penel kia?**” Where’s the bowl?

“**Mivu mewir.**” Under the bench.

The boy sat on the crew’s bench. The boatwoman sat on the one with two long legs.

“**Mivu kia mewir?**” Under which bench?

“**Mivu rol mewir.**” Under that bench.

She put her head down between her knees. She could see the boy’s boots and, beyond them, a hen.

“**Ha bi penel mivu tu mewir?**” Is the bowl under this bench?

He came round to look. There was still a curl of apple peel caught on one of the long legs.

“**Bi as penel mivu tu mewir.**” The bowl *was* under this bench.

They walked back up to the tree. Four little square holes held water from the last tide. Between them sat the two bowls. The boy took the top one off.

“**Mir rim.**” Three seeds.

On the way down he asked her how far inland she meant to go.

“Two days up the river. Then a day on foot.”

He took the packet out of the bowl and tied it to the handle of her bag with the [string from the apple](second-knot.md).

“Why there?” she asked.

“I’m quite sure you’re taking the bag.”

## The last person to lift

Imagine a winter crossing when crews start lashing baskets beneath the seats to keep the footboards clear. The whole seat can be lifted out with the baskets still hanging from it. A child raised aboard might expect to find supper under the same seat ashore. On picking days a crew can move the [orchard bench](water-line.md) half a dozen times while the pickers leave their bowls in the shade.

Try a custom for the last person to take hold of a bench. After the lift, look between the four marks on the ground. Call out anything still there. The person at the other end checks what came up with the seat. The two reports give a child a reason to ask both *where was it?* and *where is it now?*

[Take 2](https://github.com/resinten/sairlish/blob/71ccc9f6a2e46c2f533adbc10deb180d3f7d3277/spec/take2/lexicon.json) lists **mivu** “under, beneath” as a noun. Suppose the crew once called the sheltered space beneath a seat its *mivu*. A hand looking for a bundle might hear “in the space beneath the bench.” Try shortening that reply to **Mivu mewir.** Over time a speaker could use *mivu* before any landmark overhead, even a table with nowhere to lash a basket.

Keep this use narrow. A bowl downhill from the bench may be lower without being under it. Leave **hi**, the earlier word for “down,” out of this exchange. In a playable crossing, track the packet inside the bowl separately from whatever holds the bowl. Looking under a seat tells you where to search. Check for a fastening or someone carrying the bowl before moving it with the seat.

## Could the first word have worn away?

Test an alternative to shortening the reply by leaving out a whole word. Start with proposed **\*in mivu**. Try the [empty hook changes](empty-hook.md) first. Before *m*, *n* becomes *m*, then the two adjacent *m* sounds shorten to one. That gives *in mivu → immivu → imivu*. Suppose the noun carries the stress and the first vowel of *imivu* is weak. Could the first weak *i* now disappear?

Run `python ferry_trial.py`. Compare keeping it, losing it just before *mi* where the vowel repeats, and losing it before *m* plus any simple vowel. Each column shows sounds without spaces.

| Proposed input | After joining | Lose i before mi | Lose i before m + vowel |
|---|---|---|---|
| \*in mivu | imivu | mivu | mivu |
| \*in miji | imiji | miji | miji |
| \*in mewir | imewir | imewir | mewir |
| \*in mahar | imahar | imahar | mahar |
| \*in penel | impenel | impenel | impenel |

Even the narrow change makes “at the tree” sound like the bare tree noun. The wider change also hides the difference between the bag and **in mahar** “in the bag.” Before *penel*, the *p* blocks both losses. Keep **in** audible in ordinary location replies. A change in the use of *mivu* alone costs less, and an older standalone relation remains possible. These invented scenes and generated forms supply no independent evidence for a reconstruction.

[Move the table at camp](../learning/bench-feet.md)
