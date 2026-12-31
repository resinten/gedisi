# Gedisi · Take 3

*Gedisi* means language. *Lir* means sea. Both stay.

We want to use Gedisi with friends at Renaissance faires and around a campfire. Sailing shapes its imagery and gives us a third setting for practice. A beginner should be able to buy lunch long before they learn why a ship has ancestors.

## Play around a table

[Two Oar Thief](games/two-oar/) is a rhythm game for four to six. Print the tiles or bring your own.

## Play in your browser

[The Third Oar](learning/third-oar.md) is a short branching story for one reader or two friends. Follow the links to choose your replies. No installation needed. Read [the Lost Ones](culture/lost-ones.md) afterward.

## Proto-Gedisi and world history

[The ferry settlements](history/README.md) opens the historical notebook. Reconstructions are proposals. The field cards remain usable as written.

## Start here

1. Try [the two-person field card](learning/field-card.md) aloud. Swap roles and change the order. Then try [Back at camp](learning/return.md) with a borrowed blanket and [A second pair of hands](learning/second-pair.md) to fold it.
2. Read [the sound and grammar decisions](design.md) and [the choir](culture/choir.md).
3. Run the number converter with Python 3.10+ and no dependencies.

```sh
python gedisi.py 47
python gedisi.py 'mir dor gam'
python gedisi.py 3B --base12
python -m unittest -v
```

All three inputs denote the same quantity. The converter covers whole numbers from zero through 20,735 decimal. The Python phrase builder accepts a small meaning record. It does not translate arbitrary English.

## How we grow

For the March–April 2027 faire, build toward a first outing friends can manage together. Start with greetings, ordering food and correcting a count on the [field card](learning/field-card.md). As the culture grows, turn useful exchanges into short workbook exercises with a role swap and an answer a friend can check. Keep sound auditions separate from the words a beginner needs to memorize.

Start with a scene, write down the meanings that must stay distinct, then try the lines on a friend. Keep a record of mishearings, requests for clarification and newly improvised sentences. Count a successful exchange when the listener picks the right item and quantity without seeing the script.

The [earlier project](https://github.com/resinten/sairlish) supplies candidate vocabulary. The separate atlas prototype uses association 0.60 as a starting weight. A shared metaphor suggests kinship between words. Merging their meanings needs a separate decision. Keep historical reconstructions provisional until the modern words work aloud.
