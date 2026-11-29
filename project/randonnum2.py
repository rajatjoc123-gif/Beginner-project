#Random number but with comptuer guessing it instead

import random

def computer_guess(x):
    low = 0
    high = x
    feedback = ''
    chances = 0

    while feedback != 'correct' and chances != 3:
        number = random.randint(low, high)

        feedback = input(f"Is the number {number}?\n"
                         "Write 'h' if it is high, "
                         "'l' if it is low and "
                         "'correct' if it is correct. ")

        if feedback == 'h':
            high = number - 1
            chances += 1

        elif feedback == 'l':
            low = number + 1
            chances += 1

        elif feedback == 'correct':
            print(f"Yes I guessed it right!! The number is {number}")

    if chances == 3 and feedback != 'correct':
        print("Ahh man. I couldn't guess it right.")


computer_guess(100)