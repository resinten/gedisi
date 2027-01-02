"""Proposed counting lesson. Each question stands on its own."""
from random import shuffle

from gedisi import BreadStall, full_question, spell
from vocabulary import vocabulary


def count_rounds():
    w = vocabulary()
    kos = w["question.count"]
    want, stay = w["desire.want"], w["stock.remain"]
    me, you = w["person.speaker"], w["person.listener"]

    def order(noun, number):
        return (full_question(w, want, you, kos, noun),
                f"{want.capitalize()} {me} {spell(number)} {noun}.")

    def left(noun, number):
        answer = (f"{stay.capitalize()} {spell(number)} {noun}." if number
                  else f"{w['clause.negate'].capitalize()} {stay} {noun}.")
        return full_question(w, stay, kos, noun), answer

    seed = w["plant.seed"]
    for sent in (0, 1, 3):
        scene = f"Packet of 3 seeds. You want 2. Carrier gave away {sent}."
        yield scene, *order(seed, 2)
        yield scene, *left(seed, 3 - sent)

    bread = w["food.bread"]
    # A fresh batch can change the total on the board without changing
    # the number left from the first batch. Held loaves belong to the crew.
    for offered, held, wanted, sold, fresh in (
        (2, 2, 2, 2, 0),
        (2, 2, 2, 2, 1),
        (2, 0, 3, 2, 2),
        (13, 0, 1, 1, 0),
    ):
        start = BreadStall(offered, held)
        old = start.sell(sold)
        now = BreadStall(old.offered + fresh, old.held)
        scene = (f"First batch of {offered + held} loaves ({held} held). "
                 f"You want {wanted}. Sold {sold}. Added {fresh} fresh for sale.")
        yield scene, *order(bread, wanted)
        yield scene, *left(bread, old.offered + old.held)
        for for_sale in (False, True):
            yield scene, *now.exchange(for_sale=for_sale)


if __name__ == "__main__":
    print("Each turn starts fresh. Give a full line as buyer for Ha var, seller otherwise.")
    print("Xin counts the original batch. Bi counts the board now. Include do xemare if asked.")
    print("For an empty count, use Ke and leave out the number.")
    turns = list(count_rounds())
    shuffle(turns)
    score = 0
    for scene, question, answer in turns:
        guess = input(f"{scene} {question}  ")
        if guess.strip().rstrip(".").casefold().split() == answer.rstrip(".").casefold().split():
            print("Right!")
            score += 1
        else:
            print(answer)
    print(f"{score} of {len(turns)} correct.")
