
# To make rock paper scissors game.

import random

computer_guess = random.randint(1, 3)

if computer_guess == 1:
    computer_guess = "rock"
elif computer_guess == 2:
    computer_guess = "paper"
elif computer_guess == 3:
    computer_guess = "scissors"

guess = input("Choose rock, paper, or scissors: ").lower()

while guess not in ["rock", "paper", "scissors"]:
    print("Invalid input! Try again.")
    guess = input("Choose rock, paper, or scissors: ").lower()

print("Computer chose:", computer_guess)
print("You chose:", guess)

if computer_guess == guess:
    print("It's a draw!")

elif (guess == "rock" and computer_guess == "scissors") or \
     (guess == "paper" and computer_guess == "rock") or \
     (guess == "scissors" and computer_guess == "paper"):
    print("You win!")

else:
    print("Computer wins!")
