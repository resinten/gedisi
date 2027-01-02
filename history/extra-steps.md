# The extra steps

*Proposed ferry custom, story and language trial*

The man set his basket on the [wash bench](free-end.md). The boy could still see the weave in the skin of his shoulder.

“**Ha varas ti kelus mi?**” Did you mean to call me over?

“**Lufe. Ke varas mi kelus ti.**” Sorry. I didn’t mean to call you.

The boy slipped a hand under one handle. The man let him take that end. At the edge of the water the boy leaned out over the boat.

“I thought you were one step lower.”

The man looked down the steps. A little floating fringe of apple blossom had come up over the tread where he’d been standing.

“You owe me one less than you thought.”

They lowered the basket into the boat. The boy was back up by the bench when he heard the high note with the little dip at the end. He ran down again.

The man held out his hand.

“**Ha kelen mi?**” Can I have a go?

The boy looked at the pip in his palm. “How did you do it without one?”

## How far do you carry?

Suppose the fruit crews have a way of settling a wasted climb. If you call a laden carrier back by mistake, offer to take one handle as far down as they got the first time. The river gets a say. On the flood you might reach the boat first. On the ebb the carrier takes over at the old tread even if there are six more to go.

Imagine **Lufe mi.** “I’m sorry” shortening to **Lufe.** as the caller steps round to the other handle. At the stalls the word can travel on its own. Someone who has come out from behind the wrong counter can hear an apology even when there’s nothing to carry.

## From wanting to meaning to

At breakfast **Var mi puror.** means “I want bread.” Now put the crew round a basket before the first trip. **Var mi xom pazos.** “I want to carry the basket.” When the crew divide the jobs this way every morning, the person who says that gets a handle. A wish comes to tell the others what the speaker plans to do. After a mix-up **Varas mi xom pazos.** can explain what I meant to do even if somebody else took it.

Try that reading when the speaker names a plan for the subject’s own action. Only *var* takes the time ending. In **Ke varas mi kelus ti.** the boy denies having meant to call the carrier. The carrier can still have heard the whistle perfectly.

The [earlier lexicon](https://github.com/resinten/sairlish/blob/71ccc9f6a2e46c2f533adbc10deb180d3f7d3277/spec/take2/lexicon.json) already pairs *var* “want” with “intend.” Leave the noun *vari* “purpose” aside. Take *lufe* “be sorry” for the courtesy. Keep asking pardon (*toshol*), regret (*kivas*) and pity (*tesin*) separate and outside the lesson.

Take 2 also gives *kelus* both naming and summoning. In this trial *mun ti* names what I called out, as at the [bread stall](two-voices.md). With *ti* alone I called **you** over, possibly with a whistle. Track the name spoken, the person intended and the person who [answered](return-word.md) separately. Someone rehearsing your name can say it, mean to summon nobody and still get a reply.

## Can the first beat disappear?

Take 2 records *klus* as the earlier design for *kelus*. Compare proposed inherited \*ke.lus with \*klus gaining a fixed *e* as in the [initial cluster trial](two-voices.md). Suppose fast speakers collapse two identical *ke* syllables across a word boundary. Would the order matter?

Run `python ferry_trial.py`. Dots mark supplied syllables. The outputs ignore pauses and pitch.

| Input | Keep both | Merge before insertion | Merge after insertion |
|---|---|---|---|
| ke klus | kekelus | kekelus | kelus |
| ke ke.lus | kekelus | kelus | kelus |
| ke ke.lu.sas | kekelusas | kelusas | kelusas |
| ke ke.len | kekelen | kelen | kelen |
| ke ke.mel | kekemel | kemel | kemel |
| ke ku.gi.len | kekugilen | kekugilen | kekugilen |
| ke va.ras | kevaras | kevaras | kevaras |

Only the cluster input escapes an early merger. A late one makes “I didn’t call out your name” sound just like “I called out your name” in this model. It also costs the negative before “try” and “wait.” Keep both beats in ordinary speech. The story and generated comparisons supply no independent evidence for either ancestry or for a merger.

[Try it at two neighbouring stalls](../learning/sorry.md)
