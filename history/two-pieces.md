# Both pieces

*Historical notebook 39 · proposed ferry custom and speech trial*

The first thing the sailmaker wanted back was the point.

After [the trip upriver](second-blanket.md) he took to keeping a saucer by the loft door. One morning a woman came in with the eye of a borrowed needle still hanging on its thread. She had found it like that when she unrolled the ferry blanket. She put the broken end in the saucer.

“**Pilim ku.**” The needle broke.

She laid a good needle beside it.

“Where’s the rest?”

“I brought you a whole one.”

“My daughter sleeps under that blanket.”

They spread the wool against the window. There was the point, three fish along from the eye. The sailmaker laid the pieces end to end in the saucer. The woman picked up the good needle.

“**Ha koyis mi aen ku?**” Do I owe you a needle?

“**Ke.**” No.

She offered it anyway. “Till the boat comes back.”

At dusk she found her needle waiting in the saucer, threaded with just enough blue to finish a tail.

## Why the point came first

Imagine a crew taking over a bunk at the turn of the tide. The quickest useful warning is **Pilim ku.** “The needle broke.” Someone can start looking for the point while the last person who used the needle is still out on the water. The loft begins asking for that report first. In time even the person who snapped it might start with those two words and add **Pilim mi ku.** “I broke the needle.”

The [Take 2 lexicon](https://github.com/resinten/sairlish/blob/71ccc9f6a2e46c2f533adbc10deb180d3f7d3277/spec/take2/lexicon.json) gives **pilim** a transitive use. Try a second use with the thing that broke as subject. Both follow verb-first order. **Pilim ku** leaves the cause open, including the possibility that the speaker did it. **Pilim mi ku** names a cause and leaves intent open. Limit the experiment to this verb.

## Three questions at the saucer

- **Ha xus ku?** Is it the same needle? With both pieces fitted together, try **Xus ku.** They belong to the one needle that went out. A new needle from the same maker gets **Tir ku.**
- **Ha arul ku?** Will the needle do? Extend [the cart at the gate](wheel-track.md) to a tool faced with a job. A fine needle can pass through linen and still have too small an eye for the sailmaker’s wool.
- **Ha koyis mi aen ku?** Do I owe one needle? Ask after the pieces are back. The borrower may agree to supply another even if nobody knows how the first one broke.

The [earlier blanket and tile trial](blue-tail.md) tracks the return of a particular object. Here both pieces can be accounted for while a separate promise remains open. If a replacement was agreed, handing over a spare *on loan* still leaves it due. In the story the lender waives replacement and becomes the borrower of the spare.

## How did the l survive?

Take 2 records *plim* as the older project root for BREAK. Try it as a Proto-Gedisi input. [Dropping l](two-weights.md) gives **pim**, already [cold](../learning/cold.md). Compare copying the vowel after *pl* with putting a fixed *i* or *e* between the consonants. Run `python ferry_trial.py`.

| Proposed input | Drop l | Copy vowel | Insert i | Insert e | Take 2 target |
|---|---|---|---|---|---|
| \*plim | pim | pilim | pilim | pelim | pilim · break |
| \*plam | pam | palam | pilam | pelam | pilam · tail |
| \*plor | por | polor | pilor | pelor | pilor · field |
| \*plir | pir | pilir | pilir | pelir | pelir · true |
| \*plan | pan | palan | pilan | pelan | pelan · find |
| \*plin | pin | pilin | pilin | pelin | palin · follow |

The needle alone can’t distinguish a copied vowel from fixed *i*. The tail and field can. Even the three roots beginning *pli* want three different vowels in the gap.

Across all 22 Take 2 entries whose recorded earlier root is *pl* plus one simple vowel and one consonant, dropping *l* matches zero targets, copying matches one, fixed *i* matches three and fixed *e* matches two. Leave inherited \*pi.lim open. These counts compare design choices. Neither the story nor the generated matches give independent evidence for a sound law.

<details><summary>Repeat with the linked Take 2 file saved as lexicon.json</summary>

```python
import json
import re
from pathlib import Path
from ferry_trial import pl_repairs

pairs = []
for entry in json.loads(Path("lexicon.json").read_text(encoding="utf-8"))["entries"]:
    root = (entry.get("take1") or {}).get("root") or ""
    if re.fullmatch("pl[aeiou][bcdfghjklmnprstvwxz]", root):
        pairs.append((pl_repairs(root), entry["form"]))
print(len(pairs), [sum(forms[i] == target for forms, target in pairs) for i in range(4)])
```

</details>

[Try both reports at camp](../learning/broken-needle.md)
