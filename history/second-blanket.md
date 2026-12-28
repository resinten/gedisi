# The second blanket

*Historical notebook 05 · proposed ferry custom and speech trial*

The morning after [the hearing](hearth-hearing.md), the sailmaker brought the second blanket down to the boat.

“Can I keep it till the next crossing? The woman coming upriver with me lost her bundle over the side.”

The cook’s daughter took a corner of the blanket and pulled. Two fingers went straight through the binding.

“Who’s bringing it back?”

“I am.”

“Then you’d better take a needle.”

Three days upriver, his guest sat up late working a row of little red fish along the torn edge. In the morning he offered her a length of good sailcloth for the work.

“Those are for the woman who lent you the blanket. You can pay me for the needle. I broke it.”

## What traveled with the blanket

Imagine a winter when the two banks began sending bedding home on whichever boat came first. The person sleeping under a blanket, the person carrying it and the person who owed it back could all be different. At departure the keeper asked the two people making the bargain to say it once each. The boat could leave as soon as both named the same journey for the cloth.

Over time, try letting that repeated exchange narrow the meaning of *kirom* at the ferry. The [Take 2 lexicon](https://github.com/resinten/sairlish/blob/main/spec/take2/lexicon.json) groups lend, borrow, rent and hire together. Here **kirom** (KEE-rom) means a loan of the very thing that must come back. Leave paid hire outside this lesson. The red fish are a gift. The blanket is still the sailmaker’s to return.

## At camp

| Speaker | Gedisi | English |
|---|---|---|
| Sailmaker | Ha kirom mi mimon lo ti? | Can I borrow the blanket from you? |
| Cook’s daughter | Ia. Kirom mi mimon do ti. | Yes. I’ll lend you the blanket. |

**Mimon** (MEE-mon) means blanket. Follow the cloth on its outward trip. With *mi* as subject, **do ti** sends it to you and **lo ti** brings it from you. The question alone leaves both people free to walk away.

Keep the speaker fixed. If the sailmaker says **Kirom mi mimon do ti**, now the cook’s daughter owes it back. Try either line with a blanket between friends. Before anyone touches it, have the listener point to whoever will bring it back tomorrow. Switch speakers and try to keep the same person responsible.

## Limits of the proposal

*Pas* (give or hand over) can describe the handoff. *Xom* (hold or keep) fits someone minding the bundle on the boat. Neither alone tells us who owes a return. *Talen* (return) describes the later trip back. A general debt (*koyis*, owe) needn’t involve returning the same object.

This trial revives directional *do* and *lo* only with *kirom* and a personal pronoun. It leaves the purpose reading of *do* in the game intact. No new suffix or sound rule is proposed. The earlier design supplies candidate words. The ferry story and [executable exchanges](../test_ferry_loan.py) illustrate a possible development and supply no independent evidence for it.

Run `python -m unittest test_ferry_loan` from the repository root. The [trial](../ferry_loan.py) reads one complete clause at a time, so enter the answer without *Ia.* It checks who owes which item back under the proposed convention. It cannot tell whether friends hear the difference over a busy fire.
