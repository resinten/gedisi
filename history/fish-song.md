# The fish that sang backward

*Proposed island practice, teaching exchange and sound trial*

The next time the [patched sail](empty-stitch.md) came in, the apprentice could sing the first half of the islanders’ song. Every time she heard it from the loft, the crew got as far as the turn in the channel and the point took the rest away.

“**Ha xer tin ti?**” Will you teach me?

The woman who had brought the green thread sat down beside her. They sang the first half together. The apprentice drew breath and came in a beat too soon.

“**Uyus!**” Again!

By the third trip through the opening, two men on the steps had joined in. By the fifth, the sailmaker was singing bass from under a sail.

The apprentice took down a [wooden fish](early-boat.md) from the loft cord. She put her thumb over its eye and held out the forked end.

“**Uyus pilam!**”

The woman sang just the ending. First a beat of quiet, then two notes close together. The apprentice sang it back. They tried the whole thing once and got to the end together.

“Who goes in the space?” asked the apprentice.

“At home? My mother. Here, I was rather hoping it would be you.”

The next morning a boy came up for his lesson. The apprentice started him at the tail.

## How far back?

Imagine a winter when the island boats tie up below the loft. The children on the landing can all sing as far as the point. Visitors teach them the missing passage first, running a finger from the fork of a wooden tail toward the head as they add earlier lines. Each time, the children get to finish on ground they know. Come spring the children can teach the song with their hands in their pockets.

[Take 2](https://github.com/resinten/sairlish/blob/71ccc9f6a2e46c2f533adbc10deb180d3f7d3277/spec/take2/lexicon.json) already gives **pilam** both “tail” and “last part.” Try two uses of that image. A token **behind** the fish gives *pilam levas*, “after the bell.” The tail **on** the fish belongs to the thing itself. In **Uyus pilam!** it picks out the closing phrase of the current call. At a stall, a seller could repeat just the price. If nobody knows where the ending begins, ask for [the whole call](bell.md).

Take **xer tin** “teach” from the same earlier design. Try giving the learner a turn. **Ha xer mel ti?** can be answered with [one demonstration](both-hands.md). Here **Ha xer tin ti?** asks the singer to stay and listen to the attempt. **Sel mi kehon.** “I hear the rhythm.” **Tin mi kehon.** “I’m learning the rhythm.” Borrow *kehon* from [Two Oar](../games/two-oar/calls.md). Neither statement tells us whether the learner can lead tomorrow.

Keep the [family’s pause](../culture/choir.md) open to different answers. The apprentice can join by invitation. She can also leave a beat for someone whose voice she has never heard.

## Who takes the first turn?

Try two short calls with the song and the students already in view. **Xer tin ni.** “We teach.” The two of us take the lead. **Xe tin ni!** “Let’s learn!” We ask for a turn as learners. Keep the light *r* audible.

Run `python ferry_trial.py` to try two earlier proposals together. Start with short **\*xer** or **\*xe**. Try losing [final r before plain t](dry-post.md) and shortening [n next to n](loose-end.md) independently. Give the remaining *n* to *ni*. Compare the sounds without the rise or fall of the voice.

| Trial input | Keep both | Lose r | Shorten n+n | Both changes |
|---|---|---|---|---|
| \*xer tin ni | xer tin ni | xe tin ni | xer ti ni | xe ti ni |
| \*xe tin ni | xe tin ni | xe tin ni | xe ti ni | xe ti ni |
| \*xer mel ni | xer mel ni | xer mel ni | xer mel ni | xer mel ni |
| \*xer tin ti | xer tin ti | xe tin ti | xer tin ti | xe tin ti |

Only the *r* loss makes the first two calls coincide. The *n* rule changes both in parallel. *Mel* has neither environment. With *ti* only the first boundary can change. These are proposed inputs and generated comparisons. Neither the matches nor the invented story establish that speakers made either change.

[Teach the ending first at camp](../learning/fish-song.md)
