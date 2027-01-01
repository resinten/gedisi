# One stone, three calls

*Historical notebook 31 · proposed loading custom, dialogue and sound trial*

The boy spent [his coin](breakfast.md) on a little brass bell for the neck of the supper bag. At the next landing he found out what a large bell could do.

“**Xer tes kir** —”

The keeper rang for the last passengers.

“— **tu!**”

The boy had two of something to bring down. There were bags under the bench and blankets on it.

“**Sel mi levas!**” I heard the bell!

“So did I,” the skipper called.

The apprentice leaned out over the rail with a flat white stone in her hand. “**Uyus!**”

“**Xer tes kir mimon tu!**” Bring two blankets here!

“**Kir mimon?**” the boy called back. Two blankets?

“**Ia.**”

The apprentice held the stone out to him. He took it, went up the steps and came back with a blanket under each arm. He dropped the stone in the little wooden bowl by the mast.

“**Xer tes kir mimon tu!**”

“I did!”

The apprentice opened her other hand. There was another white stone in it.

“Those were for the twins,” said the skipper. “These are for their grandmothers.”

## What gets repeated

Imagine a winter crossing when families bring their bedding down at the last bell. Each household gives the apprentice one beach stone for a trip up the steps. She holds it out until the runner calls back the load correctly. The runner takes it along and drops it in the bowl on delivery. At the far bank the children return the stones to the tide. One winter a child spends every crossing looking for a particular white stone to come home.

Try borrowing *uyus* from a lesson at the oars. A child copies the stroke the instructor just made. At the landing the apprentice needs the skipper to copy the sound she just made. While the same stone is out, **Uyus!** asks for the call again. By the time the runners are buying bread at the faire they can say it with both hands in their pockets.

The [Take 2 lexicon](https://github.com/resinten/sairlish/blob/71ccc9f6a2e46c2f533adbc10deb180d3f7d3277/spec/take2/lexicon.json) gives *uyus* “repeat, copy, imitate, do again.” Try leaving its object understood immediately after speech. The last words supply it. Outside that exchange, especially after a demonstration, the intended action could still be ambiguous.

| What you need | Try | What happens next |
|---|---|---|
| Tell someone what reached you | **Sel mi levas.** I heard the bell. | They know what you heard. They may have heard it too. |
| Hear the words again | **Uyus!** Say that again! | The speaker repeats the whole call. |
| Check a guess | **Kir mahar?** Two bags? | The speaker confirms or corrects the guess. |
| Learn the movement | **Ha xer mel ti?** Will you show me how? | A friend can [demonstrate on a scrap](both-hands.md). |
| Start another game | **Revel?** Again? | Friends can agree to play [Two Oar](../games/two-oar/calls.md) again. |

For [the camp exercise](../learning/bell.md) the caller stays at one post, so [*tu*](dry-post.md) keeps its place. Let a new stone open an errand even when its words match the last one exactly. For a playable scene, track which stone is out, whether the load has been confirmed and whether anyone carried it. Counting utterances would turn the first call and its repetition into two errands. Discarding identical sentences would leave their grandmothers cold.

## Where does the y come from?

Say **uyus** in two beats, **OO-yooss**, with the *y* of *yes* as in *peyam*. Try a hypothetical earlier break between two vowels in one word. Leave it open, insert *y*, or insert *w* after plain *o* and *u* and *y* elsewhere. The dot marks an input syllable break. Read the first column of outputs with that break intact even where the spelling resembles a vowel pair.

| Input | No glide | Insert y | Vowel decides | Take 2 comparison |
|---|---|---|---|---|
| \*u.us | uus | uyus | uwus | uyus · repeat |
| \*mu.un | muun | muyun | muwun | muyun · few |
| \*pe.am | peam | peyam | peyam | peyam · oar |
| \*ko.is | kois | koyis | kowis | koyis · owe |
| \*me.ir | meir | meyir | meyir | mewir · bench |
| \*ko.ar | koar | koyar | kowar | koyar · nose and kowar · pack |
| \*u.yus | uyus | uyus | uyus | inherited glide |
| \*aen | aen | aen | aen | one syllable |

Both insertion rules miss the bench. More tellingly, removing the middle consonant from *koyar* and *kowar* gives the very same input. No single choice based on the surrounding vowels can recover both. Keep inherited \*u.yus available. The test accepts an explicit break and never splits *ae*, *eu* or another vowel pair on its own. The soft vowel in *Thyvél* stays outside it.

Run `python ferry_trial.py` for the table. Across the 81 Take 2 entries checked below, inserting *y* restores 37 spellings and choosing by vowel restores 36. Five pairs collapse to identical inputs. These are design comparisons after deliberately removing a letter. Neither they nor the story supply independent evidence for a Proto-Gedisi change.

<details><summary>Repeat the comparison with the linked lexicon saved as lexicon.json</summary>

```python
import json
import re
from collections import defaultdict
from pathlib import Path
from ferry_trial import glide_trial

rows = []
groups = defaultdict(set)
for entry in json.loads(Path("lexicon.json").read_text(encoding="utf-8"))["entries"]:
    form = entry["form"]
    match = re.fullmatch(r"([^aeiou]*[aeiou])[yw]([aeiou][^aeiou]*)", form)
    if match:
        groups[match.groups()].add(form)
        rows.append((glide_trial(match.groups()), form))
print(len(rows), [sum(forms[i] == target for forms, target in rows) for i in (1, 2)])
print([sorted(forms) for forms in groups.values() if len(forms) > 1])
```

</details>
