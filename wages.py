"""Notebook 30. One finished job, one agreed wage, one offer at a time."""
from random import shuffle

from vocabulary import vocabulary


def wage_rounds():
    """Each scene starts fresh. The two people keep the original terms."""
    words = vocabulary()
    one = words["number.one"]
    wage = words["work.wages"].capitalize()
    gift = words["transfer.gift"].capitalize()
    yes, no = words["answer.yes"].capitalize(), words["answer.no"].capitalize()
    thanks = words["courtesy.thanks"].capitalize()
    me, you = words["person.speaker"], words["person.listener"]
    items = {"loaf": words["food.bread"], "coin": words["trade.coin"]}
    for item, noun in items.items():
        amount = f"{one.capitalize()} {noun}"
        yield f"Offer one {item} as pay.", f"{amount}. {wage}."
        yield f"Offer one {item} as a gift.", f"{amount}. {gift}."

        terms = f"Agreed: {amount}. {wage}. — {yes}. Job done."
        yield f"Carrier. {terms} Offered: {amount}. [bell] Check if it's pay.", f"{wage}?"

        other = items["loaf" if item == "coin" else "coin"]
        for role, payer, worker in (("Carrier", you, me), ("Customer", me, you)):
            scene = f"{role}. {terms}"
            owed = f"{words['trade.owe'].capitalize()} {payer} {one} {noun}."
            paid = f"{words['trade.pay'].capitalize()} {payer} {one} {noun}."
            hand = f"{words['transfer.hand'].capitalize()} {payer} {one} {noun}"
            handoff = f"{hand} {words['relation.recipient']} {worker}."

            earlier = f"Before agreeing, handed over: {amount}. {gift}. — {yes}. {thanks}!"
            yield f"{role}. {earlier} {terms} Account?", owed
            yield f"{scene} {amount}. {wage}. — {yes}. Customer still holds it. Account?", owed
            yield f"{scene} {one.capitalize()} {other}. {wage}. — {no}. Returned. Account?", owed
            for label in (wage, gift):
                exchange = f"{scene} Handed over: {amount}. {label}. — {yes}. {thanks}!"
                yield f"{exchange} Handoff?", handoff
                yield f"{exchange} Account?", paid if label == wage else owed


def spoken(line):
    return line.casefold().translate(str.maketrans(".?!", "   ")).split()


if __name__ == "__main__":
    print("Translate offers with the amount first. Use Pos? if the bell covers the label.")
    print("Your role comes first. The customer hires the carrier. Reset after each turn.")
    print("Handoff? Use Pas with both people. Account? Use Koyis or Lanem with the amount.")
    turns = list(wage_rounds())
    shuffle(turns)
    score = 0
    for prompt, answer in turns:
        if spoken(input(prompt + "  ")) == spoken(answer):
            score += 1
            print("Right!")
        else:
            print(answer)
    print(f"{score} of {len(turns)} correct.")
