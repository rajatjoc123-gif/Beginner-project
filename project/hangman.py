
import random
from words import words_list, hangman


def play():
    chosen_words = random.choice(words_list)  # Stores randomly selected word
    guess_letters = []  # Stores letters the player has guessed
    attempts = 6  # Incorrect attempts remaining

    print("Welcome to Hangman! Starting with 6 attempts to save your life.")

    while attempts > 0:

        guess = input(f"\nEnter a letter. You have {attempts} attempts left: ").lower()

        # Input validation
        if len(guess) != 1:
            print("Please enter only 1 letter.")
            continue #skip the remaining code in the current iteration and immediately move to the next iteration.

        elif not guess.isalpha():
            print("Please enter alphabets. Numbers and symbols aren't allowed.")
            continue

        # Check for repeated guesses
        if guess in guess_letters:
            print("You have already guessed that letter.")

        else:
            guess_letters += guess

            if guess in chosen_words:
                print("Correct guess!")
            else:
                print("Incorrect guess.")
                attempts -= 1

        # Display the word
        display = ""

        for letter in chosen_words:

            if letter in guess_letters:
                display += letter + " "
            else:
                display += "_ "

        print(f"\nWord: {display}")
        print(f"Attempts left: {attempts}")
        print(hangman[6 - attempts])

        # Check whether the player won
        if "_" not in display:
            print("Congrats. You lived... for now.")
            break

    if attempts == 0:
        print("You died lol.")
        print("The word was:", chosen_words)


play()
