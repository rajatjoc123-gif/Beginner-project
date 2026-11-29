#Computer has a secret number and we have to guess it.


import random

def guess(x):
    guess = 0
    random_number = random.randint(1, x)
    chance = 0
    chances = 3

    print(f"Welcome to guessing game of numbers. You have {chances} chances.")

    while guess != random_number and chance < chances:
        guess = int(input(f"Enter a number which lies from 1 to {x}: "))
        chance += 1

        if guess < random_number and chance < chances:
            print(f"The number is more than {guess}. Try again. Chances so far: {chance}.")

        elif guess > random_number and chance < chances:
            print(f"The number is less than {guess}. Try again. Chances so far: {chance}.")

        elif (guess > random_number or guess < random_number) and chance == chances: # () used since if I use 'or' openly, python will treat 'and' first. Making logical error.
            print("You lost. You used all your chances.")

        else:
            print(f"You guessed the correct number. It was {guess}")

guess(10)
