# What the sea carried

*Historical notebook 29 · proposed landing practice, saying and sound trial*

On the crossing from [Sea Gate](dry-post.md) a wave broke over the bow of the tender. One fleece took most of it. At the far landing the boy carried it up the steps with his chin tucked over the top. Water came out of his shoes as he walked.

“**Pelu kirun.**” The wool’s heavy.

“**Pedul kirun.**” The wool’s wet, said Meren. “**Ha polen ti kirun?**” Will you weigh it?

The [visitor](white-spoke.md) balanced the fleece against a dozen little bronze fish. She strung them by their tails and hung the string from the rafter above the wool.

“How much water have I bought?” Meren asked.

The visitor felt inside the fold. “**Ke pespa mi.**” I don’t know.

A day under the eaves and the wool felt dry all the way through. On the same scales it took ten fish. The visitor slid two along the string and tied a knot between them and the other ten. Meren put down ten coins.

The boy held out his hand for the other two.

“You can take it up with the sea,” said Meren.

“I did. She said she carried it all the way across for nothing and I was a fool to do the same up the steps.”

## The fish on the string

Imagine the landing keeping both counts. The carrier earns a share for the load on the steps. The buyer pays for the wool once both parties agree it feels dry. Thread the first count onto a cord, then tie a knot after the tenth fish at the second weighing. Even after the buyer leaves, the two fish beyond the knot can speak for the boy. In this bargain one fish of dry wool costs one coin. The carrier’s rate is still open.

The difference between **dor** (twelve) and **dech** (ten) tells us how much weight the fleece lost. Nobody caught and weighed the water. Even a lock of wool left snagged on the rail would count toward the difference.

Try a saying that starts as an instruction. At a stall with two piles, **Polen xolor kirun!** means “Weigh the dry wool!” At a stall with one dripping fleece, the same words ask the seller to wait. A ferry family might take the line home. Someone wants to split the day’s earnings while a runner is still out with the [change](four-coins.md). The cook lays a hand over the coins. **Polen xolor kirun.** Wait until we know what we’ve got.

## One thing to check at a time

The [Take 2 lexicon](https://github.com/resinten/sairlish/blob/71ccc9f6a2e46c2f533adbc10deb180d3f7d3277/spec/take2/lexicon.json) supplies *pedul* “wet,” *xolor* “dry,” *pelu* “heavy,” *kimul* “light in weight” and *polen* “measure, weigh, compare, judge.” Keep the physical senses at the landing. A wet rag can be light. A dry blanket can be heavy. The act of weighing tells us neither how much effort a particular person feels nor what price they agreed to.

Use the [wash-house order](turning-shelf.md) for a condition inside a request. **Var mi aen xolor mimon.** “I want one dry blanket.” The word *aen* settles how many to pass. If two qualify, ask **Kia mimon?** “Which blanket?” If neither qualifies, try **Ke bi xolor mimon.** “There’s no dry blanket.” Try [the packing game](../learning/dry-blanket.md) at camp.

## A lost l and a surviving difference

Take 1 had *pledal* for wet. Losing the first *l* gives *pedal*, one vowel away from *pedul*. Could the old cluster have left a trace in the next syllable? Borrow the earlier designs as hypothetical inputs. Limit the trial to initially stressed stems like `ple.dal` and `pi.fal`, with *p* or *pl*, one simple vowel, one consonant and *al*.

1. Simplify *pl* to *p* alone.
2. First round the unstressed *a* to *u* in words beginning with *pl*, then simplify the cluster.
3. Simplify first. If the surviving *p* triggers rounding, it now catches words that always began with plain *p* too.

| Trial input | Loss alone | Round early | Round late | Take 2 target |
|---|---|---|---|---|
| \*ple.dal | pedal | pedul | pedul | pedul · wet |
| \*pli.fal | pifal | piful | piful | piful · season |
| \*pi.fal | pifal | pifal | piful | pifal · strange |
| \*pla.kal | pakal | pakul | pakul | pakal · haul |
| \*pa.sal | pasal | pasal | pasul | pasal · table |
| \*pe.sal | pesal | pesal | pesul | pesal · salty |

Only early rounding keeps “season” and “strange” apart here. It also loses “haul.” Across all 16 matching stems, the three columns reproduce 8, 9 and 2 Take 2 spellings respectively. The early rule gains two and loses one against simple cluster loss. We chose its scope after seeing *pedul* and *piful*. Keep an inherited \*pe.dul open. Neither the designs, the computed strings nor this story supply independent evidence. No modern form changes.

Run `python ferry_trial.py` for the six examples.

<details><summary>Repeat the full comparison with the linked lexicon saved as lexicon.json</summary>

```python
import json
from pathlib import Path
from ferry_trial import pl_orders

rows = []
for entry in json.loads(Path("lexicon.json").read_text(encoding="utf-8"))["entries"]:
    stem = entry.get("take1", {}).get("root", "")
    try:
        predictions = pl_orders(stem)
    except ValueError:  # Outside the trial shape.
        continue
    rows.append((predictions, entry["form"]))
print(len(rows), [sum(forms[i] == goal for forms, goal in rows) for i in range(3)])
```

</details>
