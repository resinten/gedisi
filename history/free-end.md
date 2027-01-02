# The free end

*Proposed ferry custom, story and sound trial*

The cook handed the apple pip back over the [wash bench](pip-whistle.md). The girl could get one good high note out of it. What she wanted was the little dip at the end, the one that made half the people on the landing turn to see who was calling them.

“**Ha xer mel ti?**” Will you show me how?

The cook whistled it through her teeth.

“On the pip.”

The cook took it back. She held it up against the white of her apron so the girl could see her thumb move. The note dipped.

“**Ha kelen mi?**” Can I have a go?

“**Ia.**”

The girl blew. A fleck of flour lifted off the apron.

Her brother put out his hand. “My turn.”

“She hasn’t done it yet,” the cook said.

“**Kelenas mi.**” I tried.

The girl put the pip in his palm. He got the dip straight away. On the steps below them a man turned round with a basket on his shoulder and walked all the way back up.

The children looked at one another.

“**Ha xer mel ti?**” the girl asked her brother.

“After you tell him what you want,” said the cook.

## Who gets the string?

Suppose the crews carrying [marked fruit](second-knot.md) have a winter routine. One hand ties an apple to the basket. A second hand tugs the knot while the first still has a palm under the fruit. Asking **Ha kelen mi xemali?** “May I test the knot?” gets you the free end of the cord.

In bad weather the baskets wait under cover. Children sit on the wash bench and take turns with a loop of string. The older child ties the knot, lets the next child pull it, then undoes it. One day she undoes it *before* she passes it over. Her little brother holds out his hand as usual. **Ha kelen mi?** There's nothing left to test. He wants to see whether he can tie it himself.

Try letting the shorter request travel with that gesture, first to the [sail loft](both-hands.md), then to anything a friend can show you. A turn ends when the learner hands the thing on. If a good whistle were the price of passing the pip, the quietest child could keep the whole bench waiting all winter.

## What the words commit you to

[Take 2](https://github.com/resinten/sairlish/blob/71ccc9f6a2e46c2f533adbc10deb180d3f7d3277/spec/take2/lexicon.json) gives *kelen* a direct object and covers trying, testing and tasting. It also supplies *kelene* “attempt” and *keleni* “test.” Try one verb here. Name a finished knot to test it. After a demonstration, leave the task understood to attempt it. If both readings are plausible, show the loose string or name the knot. Leave tasting and the two nouns open.

The invitation comes from the moment, as when a runner asks to [pick up the bread](wet-scrap.md). **Ha pihes ti mi?** asks the person who decides for leave. **Ha arul mi?** asks for a judgment of my ability. Either question could get a yes before I touch the string.

In a playable scene record who showed the knot, who had permission, who tried, who tied the apple and who tested the knot separately. A child who drops the string still gets credit for trying. A child who only pulled the finished knot can tell the crew whether it held.

## Which vowel survives?

Take 2 regenerated *kelen* from the earlier design *klelon*. Treat the old spelling as a hypothetical input. The [vowel copying trial](two-voices.md) breaks up initial *kl* by copying the following vowel between the two consonants. That gives *ke.le.lon*. What if speakers shorten two successive *l* + vowel sequences to one?

Run `python ferry_trial.py`. Compare deleting the first sequence just before or just after copying, then try deleting the second after copying. Leave the last consonant in place. “Early” and “late” refer only to the order of these two changes.

| Input | Copy only | Lose first early | Lose first late | Lose second late | Take 2 comparison |
|---|---|---|---|---|---|
| \*klelon | kelelon | kolon | kelon | kelen | kelen · try |
| \*klolon | kololon | kolon | kolon | kolon | konon · stone |
| \*klalis | kalalis | kilis | kalis | kalas | kalakis · voice |
| \*kleles | keleles | keles | keles | keles | geles · surrender |
| \*klen | kelen | kelen | kelen | kelen | sul · 144 |

Losing *le* early lets *o* supply the new first vowel. Losing it late leaves the copied *e* behind and gives *kelon*, already “spine” in Take 2. Losing *lo* instead gives the desired *kelen* but misses all three other long targets. The short control has only one *l* and reaches *kelen* by copying alone. Keep **sul** for twelve dozen.

For now leave inherited \*ke.len open. The earlier spelling, this invented routine and the generated strings give no independent evidence for a particular descent.

[Try the knot at camp](../learning/let-me-try.md)
