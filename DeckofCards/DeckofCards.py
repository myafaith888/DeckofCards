# Name: Mya Davis
# Course Number: CIS261
# Professor: Ashley Molina
# Date: November 25, 2025
# Lab Title: Deck of Cards

import random

class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def __str__(self):
        return f"{self.rank} of {self.suit}"

class Deck:
    def __init__(self):
        ranks = ["Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"]
        suits = ["Clubs", "Diamonds", "Hearts", "Spades"]
        self.deck = [Card(rank, suit) for suit in suits for rank in ranks]

    def shuffle(self):
        random.shuffle(self.deck)

    def deal(self, num):
        hand = self.deck[:num]
        self.deck = self.deck[num:]
        return hand

    def cards_left(self):
        return len(self.deck)

def main():
    print("Card Dealer\n")

    deck = Deck()
    deck.shuffle()

    print("I have shuffled a deck of 52 cards.\n")
    while True:
        try:
            num = int(input("How many cards would you like?: "))
            if 1 <= num <= deck.cards_left():
                break
            else:
                print(f"Please enter a number between 1 and {deck.cards_left()}.")
        except ValueError:
            print("Please enter a valid number.")

    print("\nHere are your cards:")
    for card in deck.deal(num):
        print(card)

    print(f"\nThere are {deck.cards_left()} cards left in the deck.\n")
    print("Good luck")
    input("Press Enter to continue . . .")

if __name__ == "__main__":
    main()

