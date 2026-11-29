import random

class Player:
    def __init__(self, letter):
        self.letter = letter

    def get_move(self, game):
        pass

class RandomComputerPlayer:
    def __init__(self, letter):
        super().__init__(letter)

    def get_move(self, game):
        random.choice(game.available_moves)

class HumanPlayer:
    def __init__(self, letter):
        super().__init__(letter)

    def get_move(self, game):
        valid_move = False

        while not valid_move:
            move = int(input("Enter a number(0-8): "))

            if move in game.available_moves:
                valid_move = True
                return move
            else:
                print("Invalid. Try again.")