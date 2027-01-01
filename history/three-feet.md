# Two birds with three feet

*Historical notebook 20 · proposed ferry practice and reconstruction*

The next time *Thyvél* came in, the [wash house](turning-shelf.md) had two bowls with a three-footed bird on the bottom.

“I thought that was your mark,” said the apprentice.

“It is. I used to make bowls.”

“Which one did you make?”

“Both.”

The skipper ran a thumb round the rims. She set the chipped one by the apprentice and took the sound one down to the boat. A moment later she came back up the steps and set it at her end of the shelf. The apprentice stood at the other end with the chipped bowl.

“**Kia penel?**” asked the apprentice. Which bowl?

“**Rol penel.**” That bowl.

The apprentice laid a finger on the chip. “**Ha tu penel?**” This bowl?

“**Ia.**”

Below, a small brass hook held the bowl upright against the boards beside the skipper’s berth. The chip sat neatly over the shank. The sound bowl had swung like a bell with every lift of the boat.

## A finger on the rim

Imagine a habit among the crews loading the boats. A hand on the steps names the piece of gear they want. The hand on the landing touches it and asks back before lifting it. From below you can see a finger land on a rim more easily than you can follow a gesture in the air. If the wrong piece starts down the steps, both hands are already full.

At the [supper benches](basket.md), *tu* and *rol* name places. Try a shift from indicating the near or far end of the shelf to choosing the gear at that end. In a request the call moves in front of the item, where a listener already expects a description like *ijar* (clean). A crew member can now walk into a stall at the faire and ask **Var mi rol penel.** “I want that bowl.”

The two people can agree while using opposite words. Keep the bowl still and let the speaker change. A helper who copies the skipper’s **rol** from the other end will reach for the wrong one.

## What the bird tells you

The [Take 2 lexicon](https://github.com/resinten/sairlish/blob/main/spec/take2/lexicon.json) gives *tu* and *rol* for near and far, *telul* for an edge or rim and *minar* for a hook. Its [question list](https://github.com/resinten/sairlish/blob/main/spec/take2/data.py) gives *kia* for “what.” Try “which” when the speaker supplies a noun and both people can see the choices. The choice readings of all three calls are proposals.

| At the landing | What to look for |
|---|---|
| **Kia penel?** | Which bowl to take |
| **Penel ko?** | [Whose bowl](wash-basket.md) it is |
| **Xus lohon. Tir penel.** | Same pattern. Different bowl. |
| **Tu telul.** | This rim, under my finger |
| **Rol minar.** | That hook, across the cabin |

Neither the bird nor the fit of the hook settles who owns the bowl. The [two blankets](blue-tail.md) pose the same problem. Try [the exchange](../learning/which-bowl.md) with two unmarked bowls before adding a story about either one.

## Could the near call have lost its l?

[Notebook 16](basket.md#a-tempting-pair-of-endings) tried matching earlier place calls \*tu.li and \*ro.li. Losing unstressed final *i* would leave *tul* beside *rol*. Try one more step. Perhaps final *l* disappeared after *u*. Compare that with losing it only when the preceding change **just exposed** the ending *ul*.

Run `python ferry_trial.py`. Hold the [wider final-i trial](second-bowl.md#can-one-sound-change-give-us-the-bowl-and-spoon) constant across the columns. All inputs are hypothetical.

| Input | Keep l | Lose l after u | Only newly exposed ul | Modern target |
|---|---|---|---|---|
| \*tu.li | tul | tu | tu | tu · near |
| \*ro.li | rol | rol | rol | rol · far |
| \*sul | sul | su | sul | sul · 144 |
| \*te.lul | telul | telu | telul | telul · rim |
| \*ko.lu.li | kolul | kolu | kolu | kolul · spoon |
| \*ko.lul | kolul | kolu | kolul | kolul · spoon |

The broad change costs us a [place value](../design.md#translation-contract). The narrower one spares it but makes the spoon depend on which stem we start with. Keep the short calls \*tu and \*rol available as the simpler account. Leave the modern forms alone. The invented scene and computed outputs offer no independent evidence for a particular history.
