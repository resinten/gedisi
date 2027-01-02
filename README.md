# Gedisi · Take 3

*Gedisi* means language. *Lir* means sea. Both stay.

We want to use Gedisi with friends at Renaissance faires and around a campfire. Sailing shapes its imagery and gives us a third setting for practice. A beginner should be able to buy lunch long before they learn why a ship has ancestors.

## Play around a table

[Two Oar Thief](games/two-oar/) is a rhythm game for four to six. Print the tiles or bring your own.

Try [Hold my place](learning/hold-my-place.md) between games. [The place beside the oar](history/kept-place.md) tells the story behind the two requests.

**Ha mobel mi le ti?** Can I play with you? Try [joining a game](learning/fifth-stool.md) with a friend and seven coins. Listen for two ways to say *pasal* in [The fifth stool](history/fifth-stool.md).

Try [Have you got it?](learning/take-over.md) with a friend and a pencil before pitching the tent.

Try [Two scraps](learning/two-scraps.md) at a faire. You can admire one pattern and go home with another.

Try [Just the ending](learning/fish-song.md) with two notes at camp. Take the same call to a stall to hear just the price again.

## Play in your browser

[The Third Oar](learning/third-oar.md) is a short branching story for one reader or two friends. Follow the links to choose your replies. No installation needed. Read [the Lost Ones](culture/lost-ones.md) afterward.

## Proto-Gedisi and world history

Explore [the four traditions and the drowned forests](culture/four-traditions.md) for a guide to drawing the homeland. [Class paths](culture/class-paths.md) turns the same landscape into four proposed apprenticeships and a shared MUD quest.

Trace [the old walk](learning/old-walk.md) with two coins and a piece of string. Find where the road ended before the sea came in.

[The ferry settlements](history/README.md) opens the historical notebook. Reconstructions are proposals. The field cards remain usable as written.

## Start here

1. Try [the two-person field card](learning/field-card.md) aloud. Swap roles and change the order. Then try [Back at camp](learning/return.md) with a borrowed blanket and [A second pair of hands](learning/second-pair.md) to fold it. In [A hand or a needle?](learning/needle.md), ask a friend to help mend it or lend you a tool.
2. Read [the sound and grammar decisions](design.md) and [the choir](culture/choir.md).
3. Run the number converter with Python 3.10+ and no dependencies.

```sh
python gedisi.py 47
python gedisi.py 'mir dor gam'
python gedisi.py 3B --base12
python -m unittest -v
```

All three inputs denote the same quantity. The converter covers whole numbers from zero through 20,735 decimal. The Python phrase builder accepts a small meaning record. It does not translate arbitrary English.

## A first dictionary

Try these with friends or use the solo practice commands.

| Lesson | Practice |
|---|---|
| [Sorry, I meant the next stall](learning/sorry.md) | `python intent.py` |
| [Let me try](learning/let-me-try.md) | `python try_it.py` |
| [Who answered?](learning/voices.md) | `python voices.py` |
| [Do you want more stew?](learning/seconds.md) | `python shares.py --seconds` |
| [Do we have enough?](learning/last-spoon.md) | `python shares.py --enough` |
| [One each or one between us?](learning/third-peg.md) | `python shares.py` |
| [Two for me, or two left?](learning/shared-gate.md) | `python counts.py` |
| [Under which table?](learning/bench-feet.md) | `python supper.py --under` |
| [Which bag?](learning/water-line.md) | `python supper.py --beside` |
| [Who gets the apple?](learning/second-knot.md) | `python supper.py --basket` |
| [Who’s playing?](learning/two-banks.md) | `python two_banks.py --listen` |
| [Who taught you?](learning/bog-song.md) | `python bog_song.py` |
| [Which boat goes there?](learning/two-runs.md) | `python two_runs.py` |
| [Is this the last stop?](learning/last-stop.md) | `python last_stop.py` |
| [Until when?](learning/bell-rope.md) | `python bell_rope.py` |
| [Before the bell](learning/early-boat.md) | `python early_boat.py` |
| [It broke](learning/broken-needle.md) | `python broken_needle.py` |
| [What should I call you?](learning/names.md) | `python names.py` |
| [May I take it?](learning/pickup.md) | `python gate.py --pickup` |
| [Three chairs](learning/three-chairs.md) | `python three_chairs.py` |
| [Who’s it for?](learning/pass-the-bowl.md) | `python supper.py` |
| [Whose bowl?](learning/wash-basket.md) | `python supper.py --wash` |
| [A clean bowl before we go](learning/turning-shelf.md) | `python supper.py --shelf` |
| [Which bowl?](learning/which-bowl.md) | `python supper.py --which` |
| [Where’s the bowl?](learning/where.md) | `python supper.py --where` |
| [Ready now?](learning/ready.md) | `python ready.py` |
| [Shall we go?](learning/gate.md) | `python gate.py` |
| [Come here!](learning/two-gates.md) | `python gate.py --meet` |
| [Whose call is it?](learning/two-lanes.md) | `python gate.py --course` |
| [Which way?](learning/fork.md) | `python gate.py --fork` |
| [Can I get through?](learning/crossing.md) | `python gate.py --cross` |
| [Do you know?](learning/witness.md) | `python gate.py --witness` |
| [Will you tell Brian?](learning/relay.md) | `python relay.py` |
| [Bring the bag here!](learning/loads.md) | `python gate.py --loads` |
| [One dry blanket](learning/dry-blanket.md) | `python supper.py --cloth` |
| [Was that my pay?](learning/wages.md) | `python wages.py` |
| [Say that again!](learning/bell.md) | `python bell.py` |
| [Give the number a beat](learning/pace.md) | `python pace.py` |

These programs use the [starter dictionary](lexicon/entries.csv). Each row has a stable meaning ID. Look up *xin* and you’ll find separate entries for sitting, making a home and remaining from a batch.

Keep the ID if a spelling changes. Add a row when a new sense needs its own example or contrast. The source column gives a path from the repository root. *Protected* marks a fixed form, *field* an existing teaching use, *trial* an audition in context and *proposal* a suggested sense. Only protected forms are locked. These labels record design decisions, with no claim of independent speaker testing.

## How we grow

For the March–April 2027 faire, build toward a first outing friends can manage together. Start with greetings, ordering food and correcting a count on the [field card](learning/field-card.md). As the culture grows, turn useful exchanges into short workbook exercises with a role swap and an answer a friend can check. Keep sound auditions separate from the words a beginner needs to memorize.

Start with a scene, write down the meanings that must stay distinct, then try the lines on a friend. Keep a record of mishearings, requests for clarification and newly improvised sentences. Count a successful exchange when the listener picks the right item and quantity without seeing the script.

The [earlier project](https://github.com/resinten/sairlish) supplies candidate vocabulary. The separate atlas prototype uses association 0.60 as a starting weight. A shared metaphor suggests kinship between words. Merging their meanings needs a separate decision. Keep historical reconstructions provisional until the modern words work aloud.
