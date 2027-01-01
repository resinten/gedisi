# The dry post

*Historical notebook 28 · proposed landing custom, dialogue and sound trial*

The boy stood the [oar Meren had given him](return-word.md) against the Sea Gate post. Meren plucked a curl of wool from his sleeve and caught it in the highest of the keeper’s tide marks.

“**Xer tes kirun tu!**” Bring the wool here!

By the time he and the apprentice came down from Fire Gate with the fleeces slung between them, the sea had taken the tender halfway across the flats. Meren walked beside it with a line over her shoulder.

“**Xer tes mahar tu!**” Bring the bag here!

They lashed the oar across the posts and hung the fleeces from it. The apprentice stayed to mind them. He ran down the beach.

Meren took the supper bag and gave him the line.

“Where’s the wool?”

“Where you left the little bit.”

She looked up the beach. A trickle had begun to cut through the sand behind them. She put the bread back in the bag.

“How much farther would you say the sea wants us to walk today?”

He looked at the trickle. “Both ways?”

Meren called to the crew to bring the tender in on the rising water. The boy tossed the line aboard. They ate on the gate step while the sea brought the boat back to the wool.

## A place for each load

Imagine the crews borrowing the [children’s post game](two-gates.md) for days when the water keeps changing the length of the carry. A curl in a notch tells the next shift where the wool should come. A loop of worn cord does the same for rope. Several marks can hang at one gate. A crew can send for its rope farther down the beach and keep its wool up out of the wash.

Let that practice travel inland with the wool sellers. Even at a fair with no tide marks, **tu** in a call fixes a place for the thing named. To move that meeting place, call for the same load again. Someone who hears a new call for the wool through the crowd but can’t place it asks **Kia xir?** “Which gate?” The old mark may already be out of date.

The [Take 2 lexicon](https://github.com/resinten/sairlish/blob/71ccc9f6a2e46c2f533adbc10deb180d3f7d3277/spec/take2/lexicon.json) pairs *tes* “come” with *xer tes* “bring, fetch” and *tal* “go” with *xer tal* “send, move.” Try teaching the pairs whole. One person can send a load, another carry it and a third receive it.

| At the landing | What the listener learns |
|---|---|
| **Xer tes mahar tu!** Bring the bag here! | The place of this call is the bag’s goal. |
| **Xer tal mahar do Lir Xir!** Send the bag to Sea Gate! | The named gate gives the goal. A runner can take it. |
| **Xom mi mahar.** I’m carrying the bag. | The speaker supports the bag on the walk. Its destination is open. |
| **Pas mi mahar do ti.** I handed you the bag. | In this account the listener received it. |

Take 2 already gives *xom* both “hold” and “carry.” The walk supplies the motion. On the [supper bench](basket.md) the same verb can save a seat. Keep [*talen*](red-fish.md) for the return trip.

For a playable scene, give each bundle a planned destination, a current location and a holder. A call changes the plan. Walking with the bag changes its location. Handing Meren the bag changes its holder even if both people stay on the same step. Try [the two loads](../learning/loads.md) with a friend.

## Can a runner spare the r?

In **Xer tal mahar do Lir Xir!**, losing the *r* before *t* would give the same opening as **Xe tal ni!** “Let’s go!” The rest of the line still distinguishes the two calls. Would the timing of that loss matter?

Take the [separate words](return-word.md#did-xer-take-the-first-beat) account. Compare a short proto-form \*xer with a deliberately longer test input \*xe.ri. The long input happens to match the [artifact trial](red-fish.md#a-route-that-could-disappear). It gives us a vowel to remove without assuming that “make” came from “artifact.”

Run `python ferry_trial.py`. All three columns apply [restricted final *i* loss](two-gates.md#why-does-the-fire-keep-its-vowel). The last two also drop word-final *r* before a following plain *t*, excluding *th*.

| Trial input | Keep *r* | Drop *r* first | Drop *r* last |
|---|---|---|---|
| \*xe.ri tes | xer tes | xer tes | xe tes |
| \*xe.ri tal | xer tal | xer tal | xe tal |
| \*xer tal | xer tal | xe tal | xe tal |
| \*ki.ri tel | kir tel | kir tel | ki tel |
| \*kir tel | kir tel | ki tel | ki tel |
| \*ma.har ti | mahar ti | maha ti | maha ti |
| \*xe.ri pespa | xer pespa | xer pespa | xer pespa |

Early loss spares an *r* still covered by *i*. That escape would require long inputs for both *xer* and *kir* in [*kir tel*](../games/two-oar/calls.md) “two earth tiles.” Even then we’d have to explain *mahar ti* “your bag.” Keep the audible *r* in the lesson and leave the proto-form open. The invented scene and computed strings give no independent evidence for either chronology.
