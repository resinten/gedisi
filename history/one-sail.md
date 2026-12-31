# How many sails?

*Historical notebook 09 · proposed crossing, local expression and camp lesson*

On the first crossing after [the repair](both-hands.md), the apprentice climbed the headland to watch *Thyvél* take the wind. The patch held, pale against the old canvas. She watched until the boat was a thumb’s length across and the patch had disappeared.

At supper a passenger told her that just as they rounded the point, the sail had made a sound like a bedsheet shaken out over a sleeping man. He did a fair imitation with his napkin.

By morning three people had come to the loft to tell her about the noise. She had the basket of scraps out when the sailmaker came in.

“How many sails did you mend?”

“One.”

“How many times did it make that sound?”

She went back down the hill.

“**Ha sel ti kamarel?**” Did you hear the sail?

The cook’s daughter shook her head. “**Sel mi xidis.**” I heard the story.

So had the other two. All three sent her back to the man with the napkin.

He’d heard it once. When the ferry came in they spread the sail out together. Every stitch held.

## What the landing remembers

Imagine that after a winter of hearing the same news at every door, the loft starts asking “How many sails?” whenever a report grows in the telling. The question eventually follows the crews ashore. At a faire, three friends say a stall has sold its last loaf. How many of them asked the baker?

The ferry’s name **Thyvél** (thih-VEHL) is a [sound trial](../design.md) in this telling. Hearing someone call *Thyvél!* from the landing doesn’t mean you heard the boat. The caller may still be waiting for it to come into sight.

## A drum at the faire

Start with **sel** (sell), **pafin** (PAH-feen, drum) and **xidis** (SHEE-deess, account or news). Keep the sound and the news separate by naming what reached you.

| Say | Meaning in this conversation |
|---|---|
| Ha sel ti pafin? | Did you hear the drum? |
| Sel mi pafin. | I heard the drum. |
| Sel mi xidis. | I heard about it. |
| Ke sel mi pafin. | I didn’t hear the drum. |

One friend steps out of earshot. Use a cup as a drum and tap it twice for the other friend. Have that listener go tell the first friend what happened. Ask each **Ha sel ti pafin?** Then switch places and change the number of taps.

<details><summary>Who could tell you how the second tap sounded?</summary>

The listener can say **Sel mi pafin.** The friend who came back can say **Ke sel mi pafin. Sel mi xidis.** Both might know the count. Only the listener heard the taps in this round.

Try it once more with both friends present. Tell one of them about it afterward. That friend can truthfully say **Sel mi pafin. Sel mi xidis.** Hearing an account alone leaves the question of direct hearing open.

</details>

## What the words preserve

The [Take 2 lexicon](https://github.com/resinten/sairlish/blob/main/spec/take2/lexicon.json) supplies *sel* “hear,” *sele* “sound,” *xidis* “story, news, account,” and *pespa* “know.” It offers *xer pespa* for informing someone. Keep the teller’s act separate from the listener’s. Try *sel mi xidis* as a short answer when everyone already knows the topic. No ending is required to explain how you know.

*Mel mi kamarel* reports seeing the sail. *Pespa mi xidis* says I know the story. Neither identifies a witness to the sound. In the [line reader](../sail_loft.py), a question, a denial and a claim about another object must stay distinct. In a playable scene, three people repeating the passenger’s account still point to one source. The words alone cannot establish who told them.

## What if the last vowel carried the beat?

The [first trial](README.md#reconstruction-trial-01) assumes unstressed final *i* disappears after *l* or *r* in a two-syllable word. With exceptional stress available, we can check that assumption directly. An asterisk marks an invented input.

| Input | Prediction | Reason |
|---|---|---|
| \*se.li | sel | The first syllable carries the beat. |
| \*se.lí | selí | The final vowel carries the beat. |
| \*se.le | sele | The final vowel is *e*. |

An inherited short \*sel works just as well. Modern stress in *Thyvél* tells us nothing about how early speakers stressed these words. Neither the story nor the model outputs provide independent evidence. Run `python -m unittest test_ferry_trial test_sail_loft test_wordgen` to check the proposals.
