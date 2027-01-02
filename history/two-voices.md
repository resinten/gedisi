# Both of you, then

*Historical notebook 33 · proposed ferry custom, dialogue and sound trial*

“AY-leer!”

Two women came up the steps. The [baker’s cousin](loaf-beat.md) put a hand over the last bundle on the boat side of the [blue cord](oven-board.md).

“Two loaves,” said one.

“For the crossing,” said the other.

The cousin looked down at the two loaves. “Well, that’s what I’d have guessed too.”

The women turned out their pockets. One had a scrap of red-striped sailcloth wrapped round a fishhook. The other had a blue-striped scrap tucked into the lid of a little horn box. The blue stripe ran on across the frayed piece tied into the string round the bread.

The cousin tried the names again. **Aelir. Oelir.** Each woman said hers into the cousin’s good ear. She was delighted. She could do them both at once.

“**Ha kelus mi kia mun?**” she asked the woman with the box. What name shall I call?

“**Vela.**”

She had hardly got the word out when a small boy up on the sea wall called “**Vela!**” and waved a pair of wet stockings.

“There,” said Vela, taking the bread. “That’s how it sounds most of the day.”

Over the winter the cousin learned to do that boy so well that Vela once came all the way back up from the boat to see what he’d got into.

## A question that followed the customer home

Suppose the sail loft gives the baker strips from worn sails. When somebody pays before sailing, the baker tears a strip across a painted stripe. One half goes to sea and the other stays with the order. At collection the stripes and the two ragged edges should meet. The baker keeps the pairs for the loft to work into a mat when the season ends.

At first **Ha kelus mi kia mun?** is a practical question at payment. The baker will shout from the oven door when the loaves come out. A crew member may want the name everybody aboard knows. The cousin starts asking again when she sets places at supper. By the time two strangers ask it beside a quiet fire, nobody expects to raise their voice.

Try it as a courtesy. The person can give the very same name twice. In this telling both visitors say **AY-leer**. Ask them how to say it even if you’ve seen it written. A child who knows two grandmothers by one name could still listen for each [voice in the choir](../culture/choir.md).

## Three lines to take ashore

| Say | In this exchange | Pattern to reuse |
|---|---|---|
| **Is mi Brian.** | I’m Brian. | Put the speaker after *is* and give the name last. |
| **Mun ti?** | Your name? | Like [*penel ti*](wash-basket.md), “your bowl,” with a questioning rise. *Mun ko?* would ask whose name it is. |
| **Ha kelus mi kia mun?** | What should I call you? | Literally “I call out which name?” Substitute **Kelus mi Vela.** “I’ll call out Vela.” |

The [Take 2 lexicon](https://github.com/resinten/sairlish/blob/71ccc9f6a2e46c2f533adbc10deb180d3f7d3277/spec/take2/lexicon.json) lists *is* for identity, *mun* for name and *kelus* for calling, naming or summoning. Try *is* first in introductions. Keep *bi* for presence, as in **Bi puror.** “There’s bread.” Use *kelus* here for saying a name aloud. Leave granting a name and summoning someone for separate trials.

The new stretch from [*kia penel*](three-feet.md) is that the visitor knows the choices even when the baker doesn’t. Keep *kia mun* together where the answer goes. Start the full question with *ha*. The person being asked supplies the “you” in the English courtesy. A caller looking at a crew list could ask those same words about the next passenger.

In [the stall exercise](../learning/names.md) the buyer comes in person. Match the halves, use the requested call and let the buyer take the bread. A nickname can change at supper without changing who paid. A new puzzle comes up if the buyer sends someone else with the cloth.

## Why an e in kelus?

The earlier project records *klus* for CALL. [The two repairs tried for pay](four-coins.md) give *lus* and *kulus*. Try inserting a fixed *e* between *k* and *l* instead. Run `python ferry_trial.py` to compare the invented histories.

| Proposed input | Drop k | Copy vowel | Insert e | Take 2 target |
|---|---|---|---|---|
| \*klus | lus | kulus | kelus | kelus · call |
| \*klun | lun | kulun | kelun | kulun · die |
| \*klis | lis | kilis | kelis | kilis · love |
| \*klenos | lenos | kelenos | kelenos | kelenos · sponge |
| \*klir | lir | kilir | kelir | kilir · duck |
| \*klos | los | kolos | kelos | kolas · broom |

The sponge can’t distinguish the two insertions. The call and the duck can. Dropping *k* from the duck also gives **lir**, already sea. Inserting *e* in the broom gives the Take 2 word for cliff. Imagine asking for a broom aboard ship and hearing someone shout “Cliff!”

Across the 56 Take 2 entries with a recorded earlier *kl* root, dropping *k* matches 11 targets, copying matches 7 and inserting *e* matches 2. Only *kelus* uniquely favors fixed *e* among these three choices. Keep inherited \*ke.lus available. These counts compare earlier design decisions. The generated forms and the story give no independent evidence for a sound change.

<details><summary>Repeat the comparison with the linked lexicon saved as lexicon.json</summary>

```python
import json
from pathlib import Path
from ferry_trial import kl_repairs

entries = json.loads(Path("lexicon.json").read_text(encoding="utf-8"))["entries"]
rows = []
for entry in entries:
    root = (entry.get("take1") or {}).get("root") or ""
    if root.startswith("kl"):
        rows.append((kl_repairs(root), entry["form"]))
print(len(rows), [sum(forms[i] == target for forms, target in rows) for i in range(3)])
print([t for forms, t in rows if forms[2] == t and t not in forms[:2]])
```

</details>
