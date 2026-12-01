
import random


class Player:
    def __init__(self, letter):
        self.letter = letter

    def get_move(self, game):
        pass


class RandomComputerPlayer(Player):
    def __init__(self, letter):
        super().__init__(letter)

    def get_move(self, game):
        return random.choice(game.available_moves)


class HumanPlayer(Player):
    def __init__(self, letter):
        super().__init__(letter)

    def get_move(self, game):
        valid_move = False

        while not valid_move:
            move = int(input("Enter your move (0-8): "))

            if move in game.available_moves:
                valid_move = True
                return move

            print("Invalid move. Try again.")


class GeniusComputerPlayer(Player):
    def __init__(self, letter):
        super().__init__(letter)

    def get_move(self, game):
        best_score = -float("inf")
        best_move = None

        for move in game.available_moves:
            game.board[move] = self.letter

            score = self.minimax(game, False)

            game.board[move] = " "

            if score > best_score:
                best_score = score
                best_move = move

        return best_move

    def minimax(self, game, is_maximizing):

        if game.winner("O"):
            return 1

        if game.winner("X"):
            return -1

        if not game.available_moves:
            return 0

        if is_maximizing:

            best_score = -float("inf")

            for move in game.available_moves:

                game.board[move] = "O"

                score = self.minimax(game, False)

                game.board[move] = " "

                best_score = max(score, best_score)

            return best_score

        else:
            best_score = float("inf")
            for move in game.available_moves:

                game.board[move] = "X"

                score = self.minimax(game, True)


                game.board[move] = " "

                best_score = min(score, best_score)
            return best_score
