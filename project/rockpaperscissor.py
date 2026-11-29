
import random

def play():
    user = input("Choose rock, paper, or scissors: ").lower()
    choiceslist = ["rock", "paper", "scissors"]
    while user not in choiceslist:
        user = input("Invalid choice. Try again: ").lower()
    computer = random.choice(choiceslist)

    print("Computer chose:", computer)
    print("You chose:", user)

    if user == computer:
        return "It's a tie"

    if is_win(user, computer):
        return "You won"

    return "You lost"


def is_win(user, computer):
    if (user == "rock" and computer == "scissors") or \
       (user == "paper" and computer == "rock") or \
       (user == "scissors" and computer == "paper"):
        return True

    return False


print(play())
