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

class GeniusComputerPlayer(Player):
    def __init__(self, letter):
        super().__init__(letter)

    def get_move(self, game):
        best_score = -float("inf")
        # Starts with negative infinity, the lowest possible value.
        # Any actual score (-1, 0, or 1) will be higher and replace it.

        best_move = None
        # No best move has been selected yet.

        for move in game.available_moves:
            game.board[move] = self.letter
            # Temporarily places the computer's letter in that position.

            score = self.minimax(game, False)
            # Calls Minimax to examine all possible future moves,
            # assuming X plays next, and stores the resulting score.
            """self.minimax(game, ...) calls the minimax() function again. This is recursion.
            game passes the current board to that function.
            False means the next turn is MIN's turn (the human playing X).
            
            We use `False` because the AI (O) has already made its move just before calling `minimax()`. 
            Now it's the human's (X) turn to play. The `False` tells the Minimax function that the next player is MIN 
            (the human), who tries to get the lowest possible score. If we passed `True` instead, 
            Minimax would incorrectly assume that the AI gets to play again immediately, without giving the human a turn."""

            game.board[move] = " "
            # Undoes the temporary move so each possibility is
            # evaluated independently on the original board.

            if score > best_score:
                best_score = score
                best_move = move
                # Updates the best score and remembers the position
                # whenever a better result is found.

        return best_move
        # Returns the position with the highest score after
        # evaluating every available move.

    def minimax(self, game, is_maximizing):

        if game.winner("O"):
            return 1

        if game.winner("X"):
            return -1

        # These are base cases.
        # They check whether the game has ended.
        # O wins = 1, X wins = -1.

        if not game.available_moves:
            return 0
        # If nobody has won and no empty squares remain,
        # the game is a draw, so return 0.

        if is_maximizing:
            # Checks whether it's the computer's (O's) turn.
            # O wants to maximize its score.

            best_score = -float("inf")
            # Starts with the lowest possible value so that
            # any actual score can replace it.

            for move in game.available_moves:
                # Explores every available square.

                game.board[move] = "O"
                # Temporarily places O in the current square.

                score = self.minimax(game, False)
                # Recursively evaluates the resulting board.
                # False means X's (MIN's) turn comes next.

                game.board[move] = " "
                # Undoes the temporary move.

                best_score = max(score, best_score)
                # Keeps the higher score because O wants
                # the best possible outcome.

            return best_score
            # Returns the highest score found.

        else:
            # It's X's (human's) turn.
            # X wants to minimize O's score.

            best_score = float("inf")
            # Starts with the highest possible value so that
            # any actual score can replace it with a lower value.

            for move in game.available_moves:
                # Explores every available square.

                game.board[move] = "X"
                # Temporarily places X in the current square.

                score = self.minimax(game, True)
                # Recursively evaluates the resulting board.
                # True means O's (MAX's) turn comes next.

                game.board[move] = " "
                # Undoes the temporary move.

                best_score = min(score, best_score)
                # Keeps the lower score because X wants
                # the worst possible outcome for O.

            return best_score
            # Returns the lowest score found.
