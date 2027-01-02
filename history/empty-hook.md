# The empty hook

*Historical notebook 21 · proposed departure custom and sound trial*

The tide had lifted *Thyvél* clear of the lowest step. The skipper went below to fetch the [chipped bowl](three-feet.md). Her thumb found the bare hook.

“**Penel kia?**” Where’s the bowl?

“**Tu!**” Here!

She could hear the boy very well through the deck. She could also hear him walking.

“Where’s here now?”

“**In mahar.**” In the bag.

“**Mahar kia?**” Where’s the bag?

There was a long enough silence for her to hear a gull dropping shells on the roof of the wash house.

“**In pasal.**” At the table.

“I put it down to get both hands on the line,” he said.

“I’ll take the line. You get our supper.”

## The last hand ashore

Imagine a landing where people wait to carry the supper bag aboard until the last hand has eaten. On a rising tide the boat can be a step higher every time you turn round. The person who packed the bag may already be below. The person who knows where it went may still be ashore.

Try a custom for the last sweep of the landing. Ask after one thing. Whoever packed it names the container. Call that name back as a question so the person who moved it can answer. A cook at the door can tell you where the bag went without ever seeing inside it.

> **Penel kia?** — **In mahar.**  
> **Mahar kia?** — **In pasal.**

One morning the bag changes hands halfway down the steps. The first answer still holds. The cook may have to ask the new carrier for the second. The practice gives the crew a reason to keep asking even when the first reply comes quickly.

## How the question gets shorter

The [Take 2 renderer](https://github.com/resinten/sairlish/blob/main/sairlish/take2_realizer.py) provisionally puts *kia* in the missing location’s place and skips its preposition. The [older lexicon](https://github.com/resinten/sairlish/blob/main/spec/take2/lexicon.json) gives *bi* for being present and *in* for “in, at.” Try a full exchange first.

- **Ha bi penel kia?** Where’s the bowl?
- **Bi penel in mahar.** The bowl is in the bag.
- **Ha bi penel in mahar?** Is the bowl in the bag?

Suppose the crew drops *ha bi* when everyone knows they’re looking for something, and answers with just the place. The item comes first so a hand already listening for *mahar* can join the exchange. With the two words reversed, [**Kia penel?**](three-feet.md) still asks for a choice. Both full questions begin with **Ha bi**.

At the [benches](basket.md), *tu* and *rol* work when the listener can tell where the speaker is. The [hearth lesson](hearth-hearing.md) offers a place by name, *in dom*. Bring the bag and table from [Two Oar](../games/two-oar/calls.md) into that pattern. During packing, **in mahar** points inside the bag. **In pasal** gives the table as a landmark. Look beside it as well as on top. A visitor asking for a tile at camp can use the [same two questions](../learning/where.md).

## A sound to listen for

Try Proto-Gedisi \*in as a separate word. Suppose speakers began closing their lips early before **m**, **p** or **b**, making the final **n** of *in* sound like **m**. Before *mahar* that makes two adjacent m’s. Try extending the [earlier m+m shortening](two-questions.md#where-the-two-ms-meet) to that new pair.

| Hypothetical input | Keep n | Change n to m before lip closure | Then shorten m+m |
|---|---|---|---|
| \*in mahar | inmahar | immahar | imahar |
| \*in pasal | inpasal | impasal | impasal |
| \*in pazos | inpazos | impazos | impazos |
| \*in ro | inro | inro | inro |
| \*in dom | indom | indom | indom |

The table and basket test the first change without creating a double **m**. The bag tests the order. If shortening happened first and stopped, the later change would leave *immahar*. Keep **in** separate and audible in the lesson.

Run `python ferry_trial.py` to compare the sequences. The spellings in the table omit spaces for comparison. Neither the invented departure nor these generated forms are independent evidence for a sound change.
