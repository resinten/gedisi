# The second low note

*Proposed bog grove story, local custom and sound trial*

By the time Meren’s pupils had grey hair, the [islanders’ song](fish-song.md) had made it over the ridge. The wool buyers sang it on the road home. At the edge of the bog they stopped to hear how the people there finished it.

One autumn a woman from the boats sat down beside the keeper on the last dry stretch of the [old walk](../culture/four-traditions.md#where-the-old-walk-goes). They sang the high note together. The keeper came down on the third beat. The woman came down on the fourth.

“**Ha xer tinas ko ti?**” the keeper asked. Who taught you?

“**Xer tinas Meren mi.**” Meren taught me.

“Meren taught me too. She must have changed it.”

The woman shook her head. Meren had made her sing the ending alone a dozen times. There was a space after the high note. Meren had put a finger to the girl’s lips to keep it there.

“She put her finger on my mouth too,” said the keeper. “After the low one.”

“**Ha kalas ti le ko?**” Who did you sing with?

“**Kalas mi le Vela.**” I sang with Vela.

The woman knew Vela. On the boat you could always tell when she was about to sing. She cleared her throat twice, once for herself and once, the crew said, to get the gulls out of the way.

They tried again. This time the woman let the keeper sing the third beat and listened for Vela on the fourth.

“Well?” the keeper asked.

“I heard her clear her throat.”

“Twice?”

“Once.”

From somewhere well out on the moss came a second, very small cough.

## A question at the end of the walk

Imagine the singers coming back each autumn. At first the keeper asks who taught each ending so she can send a pupil to the right house. Then she starts asking who took the other low note. A visitor taught by Vela might have sung beside Meren. Two pupils of Meren can carry complementary parts for years without meeting.

Try **Le ko?** “With whom?” as the keeper’s short follow-up once the singing is clear. At supper a child can use it after hearing that a friend played Two Oar. The question travels easily because [le](fifth-stool.md) already introduces a companion. A teacher can fill both roles. Give the visitor a chance to name each one.

On the map, leave a place to sit where the old path disappears under moss. The same walk once reached the trees below the channel. The stopping place needs no new proper name. For a playable scene let a visitor supply a different teacher, an ending or a companion independently. A player who heard one cough can report it without having to identify [a voice in the choir](../culture/choir.md).

## Could the song have lost an r?

The [Take 2 lexicon](https://github.com/resinten/sairlish/blob/71ccc9f6a2e46c2f533adbc10deb180d3f7d3277/spec/take2/lexicon.json) records the earlier design root *kral* and uses *karam* for “sing.” Try **kal** as a short alternative. It avoids the middle *ra* in *karam* that can feel awkward in [longer words](../design.md#sound-auditions-03-and-04). Listen especially for confusion with **tal** “go.”

Narrow the [kr experiment](last-hand.md) to words where the tongue has to make both *r* and *l* in one syllable. For this trial the entire word must be *kr*, one simple vowel and *l*. Drop the *r* once. If the [time call](tide-marks.md) has already joined, the longer word escapes. Run `python tense_trial.py`.

| Proposed input | Bare | Lose r before joining as | Join as first |
|---|---|---|---|
| \*kral · sing | kal | kalas | kralas |
| \*kril · sleep | kil | kilas | krilas |
| \*krul · win | kul | kulas | krulas |
| \*kran · accept | kran | kranas | kranas |
| \*kal · sing, short alternative | kal | kalas | kalas |

The cost is audible even without endings. *Kil* and *kul* already mean “thing” and “good” in Take 2, which gives *karil* and *kurul* for “sleep” and “win.” The control *kran* keeps its *r* because it ends in *n*, leaving the vowel in *kuran* “accept” unexplained. Keep both histories for *kal* open. The lesson builds **kalas** from the trial stem. That choice, the story and the generated forms provide no independent evidence for a sound change.

[Ask who taught you at camp](../learning/bog-song.md)
