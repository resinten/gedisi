# The bowl on the post

*Proposed landing story, custom and sound trial*

By the time the keeper and the woman from the boats got down the [path from the bog](old-walk.md), the ferry had come in. The last man ashore turned a bowl upside down on the mooring post. The woman stepped aboard to take her turn at the tiller.

The keeper pointed uphill. A girl was coming down with a fiddle case nearly as long as she was. Every few yards she changed hands.

“**Ha kemel ti tu do levas?**” Will you wait here until the bell?

“**Ia.** She can take her time.”

A second sail came round the point. The keeper knew the patch.

“**Ha kulor kalen tu?**” Does the boat stop here?

“**Ke.**”

It went straight past. The keeper picked up her basket to board the ferry. The woman tapped the bottom of the bowl.

“**Ha kinil pelel tu?**” Does the trip end here?

“**Ia.**”

“But you said you’d wait for her.”

“I will. She’s going back the other way.”

The keeper sat down. She had promised the fiddler at the river mouth a basket of early apples. Now she would have to wait for the evening boat.

The girl set the case down beside her.

“Did you learn [the song](bog-song.md) up at the grove?” the keeper asked.

“Most of it. Would you listen?”

The keeper glanced at the bell. “How much have you got left?”

“Just the ending.”

“Plenty of time, then.”

The girl opened the case. “I’ve got it down to two.”

## When the bowl turns

Suppose a ferry family feeds its crew at the far end of each run. The cook sets a bowl upright on the post when the broth is ready. The last passenger ashore turns it over so the cook knows to bring the pot down. On days when the crew eats aboard and goes straight back, that small signal saves a cook with a hot pot a trip through a crowd.

Passengers start looking for the turned bowl to find out whether they can stay aboard. Eventually the family sets it out even on mornings when nobody cooks. A bowl already upside down tells you the run ended. An upright one can still be waiting for the last passenger. At another landing, ask the crew.

Try **pelel** for one trip, counting from the first departure to the last stop. Someone can board halfway through. A return run counts separately even if the crew, the passengers and the boat are all the same. A **tali** is the [course you choose](tide-road.md). You can change course around a shoal and still finish the same trip.

The [old road](old-walk.md) gave *kinil* a place to end. Now let the trip itself end there. Borrow [Two Oar’s](../games/two-oar/calls.md) **Kulor!** “Stop!” for a vehicle coming to a halt. Keep [*kemel*](bell-rope.md) for holding off and *moken* for [reaching the agreed place](two-gates.md). A boat may wait offshore before it arrives. In a playable scene, let the player learn that a run has ended without removing the boat or deciding who boards next.

## Would the trip sound like the bowl?

[Take 2](https://github.com/resinten/sairlish/blob/71ccc9f6a2e46c2f533adbc10deb180d3f7d3277/spec/take2/lexicon.json) supplies both *pelel* “journey” and *penel* “bowl.” The [grove trial](old-walk.md) copied the vowel in **\*klil** to give *kilil*, then changed the first *l* to *n* to give *kinil*. How far does that change reach?

Run `python ferry_trial.py`. In all three trials, first copy the vowel in an initial *kl* cluster. In a word with one consonant, a vowel, *l*, a vowel and final *l*, try changing the middle *l* to *n* under three conditions.

| Proposed input | Only after copying | Any initial k | Any single initial consonant |
|---|---|---|---|
| \*klil · finish | kinil | kinil | kinil |
| \*kilil · longer control | kilil | kinil | kinil |
| \*kolul · spoon | kolul | konul | konul |
| \*pelel · trip | pelel | pelel | penel |
| \*penel · bowl | penel | penel | penel |
| \*telul · rim | telul | telul | tenul |

The spoon exposes a cost even under the earlier *k* restriction. The widest change makes a trip and a bowl sound alike. Restricting it to newly copied vowels preserves these particular words, but still predicts *kenel* for the earlier gold probe *klel*. Leave the ancestry open. The story, table and exercise are constructed examples and supply no independent evidence of a sound change.

[Try the boat and cart exchange](../learning/last-stop.md)
