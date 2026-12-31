# The four coins

*Historical notebook 12 · proposed ferry custom and reconstruction*

On [the first trip](one-pile.md) the boy had kept four of the skipper’s six coins in his pocket. The next time she sent him for yesterday’s bread, she went along.

The tide had turned early. He was halfway through untying the purse with his teeth when the baker held out a floury hand. The boy tipped all six into it. The baker swept two into the till and counted four back into the boy’s palm.

At the boat the boy emptied his pocket into the skipper’s hand. Four coins, just as before.

“How much did you give him?”

“Six.”

“How much did you pay him?”

“Two.”

She rubbed a white thumbprint off one of the coins. “Well, I can see these four have been to the baker. How will I tell when I send you to the fishwife?”

“Smell them.”

## The second hand

Imagine a crew that takes turns going ashore for provisions. The first question the skipper asks a runner is how much went out. If the answer sounds high, she holds out her other hand. The runner names what came back across the board. Anything that stayed in a pocket is left out of both counts.

Try a small change in the way children learn *lanem*. At first they hear it as the coins go down, just where they might hear *pas* (“hand over”). Runners who have to account for both hands learn to save *lanem* for the amount that settled the bargain. Someone can truthfully say **Lanem mi kir kavas.** (“I paid two coins.”) after either trip. The custom gives the skipper a reason to ask for the longer account.

[Try the two trips at a faire.](../learning/bread-price.md#the-second-hand)

## Whose debt?

The [Take 2 lexicon](https://github.com/resinten/sairlish/blob/main/spec/take2/lexicon.json) gives *koyis* a broad range including debt and guilt. Try a plain count after the debtor. **Koyis mi kir kavas.** I owe two coins. Once the baker takes six, **Koyis ti mila kavas.** You owe four coins. Neither person has done anything wrong.

Take 2 derives “change” from BECOME. For the coins, follow the people. Take 2 offers *kuran* for accepting or receiving and also lists “receive” under GIVE (*pas*). Keep the giver first as in [the blanket handoff](../learning/return.md). The buyer can say **Pas ti mila kavas do mi.** “You handed four coins to me.” The earlier six make those four change. We can swap in four coins from the till and the account still works. A [borrowed blanket](second-blanket.md) has to be the very same blanket.

## Did *lanem* lose a consonant?

Take 2 records older project stems alongside redesigned ones. Borrow four as hypothetical Proto-Gedisi inputs marked with an asterisk. Try simplifying initial *kl* by dropping *k* or by inserting a copy of the following vowel between the two consonants.

| Trial input | Drop k | Copy vowel | Take 2 target |
|---|---|---|---|
| \*klanem | lanem | kalanem | lanem · pay |
| \*klevas | levas | kelevas | levas · bell |
| \*klasin | lasin | kalasin | kalasin · evening |
| \*klis | lis | kilis | kilis · love |

Even *klanem* and *klasin* split despite starting with the same syllable. Neither repair works across the set. Keep inherited \*lanem open alongside \*klanem. The ferry story, earlier designs and generated outputs give us no independent evidence to choose between them.

Run `python ferry_trial.py` to compare the predictions and `python -m unittest test_ferry_trial test_gedisi.BreadPaymentTest` to check both trials. The [payment model](../gedisi.py) starts when a buyer accepts a price. This round uses equal-value coins in one purchase, with no tips or prior debts. [The warm brick](last-coin.md) adds an optional gift.
