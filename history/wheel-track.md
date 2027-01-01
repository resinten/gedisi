# The wheel track

*Historical notebook 25 · proposed Sea Gate custom, dialogue and reconstruction*

The tide had gone out. Children were digging little harbors in the wheel ruts where [the fish had been](tide-road.md). A carter came down with a load of wool.

“**Ha paxul mi xir?**” Can I pass through the gate?

“**Ia.**” The keeper lifted the rope.

The carter took six steps. On the seventh he was still walking and the cart had stopped. He went back for the pin that had pulled out of the shaft. By the time he found it the mud was up to the hubs.

“I asked you if I could get through.”

“And you did,” said the keeper. “Twice.”

The keeper’s daughter came down off the fence with a shovel. She charged them each half a loaf.

## What the keeper could lift

Imagine that the next winter the keeper’s daughter hangs an old wheel on a peg beside the post. A carter coming down the hill can see the rope and the wheel together. The keeper raises the rope when the landing crew can spare the lane. Her daughter turns the white spoke up once she’s seen a loaded cart make it all the way across the soft stretch. A falling tide can leave a worse road than the one it covered. She turns the spoke down again whenever the sea comes back through the gate.

At first a spoke down means only that nobody has brought a load across yet. On a day when nobody tries, the daughter can’t answer the carter’s second question. A child who looked only at the wheel could spend half the morning waiting for someone to go first.

For a playable scene, let a visitor go round by [Fire Gate](two-gates.md) and see a cart come through from the other side. They can come back with news worth a heel of bread. Keep the last observed crossing, the present ground and the keeper’s decision separate.

## Two questions under one rope

At the [supper bench](basket.md) a standing guest can ask **Ha xin mi tu?** “May I sit here?” The same courtesy invites the keeper to hear **Ha paxul mi xir?** as a request. Literally the carter asks “Do I pass through the gate?” The words alone leave room for a misunderstanding.

Try giving *pihes* “permit” a person or a cart as its object. **Ha pihes ti mi?** “Will you let me through?” The person who can lift the rope comes right after the verb. The keeper can answer **Pihes mi ti.** “I’ll let you through.”

In the [sail loft](both-hands.md) **Arul mi.** means “I can do it.” The task is already in view. At the gate a carter can point to the ruts and ask **Ha arul mi?** “Can I make it?” Suppose the children start asking the same question of the cart. The cart has no skill to acquire. **Ha arul xotan?** comes to ask whether *this load can get through today*. An empty cart might get a different answer.

Carry the two questions to a crowded faire. The host can offer you a way in and still have to move a bench to fit your cart. Try [the two-friend lesson](../learning/crossing.md) with a bag for the load. The ordinary seat request still works.

## Two stubborn beginnings

The [Take 2 lexicon](https://github.com/resinten/sairlish/blob/71ccc9f6a2e46c2f533adbc10deb180d3f7d3277/spec/take2/lexicon.json) supplies *paxul* “cross,” *pihes* “permit,” *arul* “be able” and *xotan* “cart.” It marks both gate verbs as regenerated. Borrow the older design roots as hypothetical Proto-Gedisi inputs. Extend [the three treatments of initial kr](last-hand.md) to *pr* without changing the rest of the word.

| Input | Drop p | Drop r | Copy vowel | Take 2 target |
|---|---|---|---|---|
| \*pragul | ragul | pagul | paragul | paxul · cross |
| \*prihel | rihel | pihel | pirihel | pihes · permit |
| \*prihis | rihis | pihis | pirihis | pirihis · haunt |
| \*priyen | riyen | piyen | piriyen | piyen · flesh |
| \*prisin | risin | pisin | pirisin | risin · bamboo |

Dropping *r* gets both verbs started. It still leaves *g* where we want *x* in one and *l* where we want *s* in the other. A general change of *agul* to *axul* would also turn *tagul* “fight” into *taxul*. Changing final *hel* to *hes* would cost *tohel* “canyon.” Keep the simpler inputs \*paxul and \*pihes open.

Run `python ferry_trial.py` for the table. As a check on the selection, the full set of 65 *pr* roots gives 8 exact matches for dropping *p*, 5 for dropping *r*, 6 for copying and 46 for none. Even *pri* gives three different outcomes. These counts describe spelling matches between two design versions. Neither those versions, the generated examples nor the story provide independent historical evidence.

<details><summary>Repeat the comparison with the linked lexicon saved as lexicon.json</summary>

Run this Python from the Gedisi repository root.

```python
import json
from pathlib import Path
from ferry_trial import initial_pr

entries = json.loads(Path("lexicon.json").read_text(encoding="utf-8"))["entries"]
pairs = [(entry["take1"]["root"], entry["form"]) for entry in entries
         if entry.get("take1", {}).get("root", "").startswith("pr")]
print(len(pairs))
for i in range(3):
    print(sum(initial_pr(root)[i] == target for root, target in pairs))
print(sum(target not in initial_pr(root) for root, target in pairs))
```

</details>
