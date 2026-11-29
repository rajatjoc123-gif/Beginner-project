#For test and explaination

from player1 import HumanPlayer, RandomComputerPlayer

class TicTacToe:
    def __init__(self): #Not writing board with it since we have to write in object mandatorily but we don't want it here
        #Using self.board since self.board stores the board as an attribute of the game object
        self.board = [" " for _ in range(9)] 
        #Tic-Tac-Toe has 9 parts
        #We have write by "board = [" ", " ", " ", " ", " ", " ", " ", " ", " "]"
        #BUt here we use list comprehension
        #So, above means "For every item in range(9), put an empty space into the list."

    def print_board(self):
            print(f" {self.board[0]} | {self.board[1]} | {self.board[2]} ")
            print("---+---+---")
            print(f" {self.board[3]} | {self.board[4]} | {self.board[5]} ")
            print("---+---+---")
            print(f" {self.board[6]} | {self.board[7]} | {self.board[8]} ")
            print(" ")
            print("--------------------------------")
            print(" ")

    @property
    #We don't have to use parentheses on things like "game.available_moves". Usually it is "game.available_moves()"
    #But with @property. We can write "game.available_moves"
    #It makes a method behave like an attribute when accessed.

    def available_moves(self):
        moves = [] #To collect positions of all empty squares.

        for i in range(9):
            if self.board[i] == " ":
                moves.append(i) #.append() adds an element to the end of a list.
                #Here, "If this position is empty, add its index to the moves list."

        return moves

    """
    If
    board = [" ", "X", " ", "O", " ", "X", " ", "O", " "]
    available_moves will return [0, 2, 4, 6, 8]
    """

    #Above how to create the board, display it, and find empty squares.
    #Now, it is about how to place an X or O on the board, or how to determine whether someone has won.

    
    def make_move(self, square, letter):
        # square is the index (position) where the player wants to place their mark.
        # The number for square comes from get_move() in the play() function.
        # For example, if the player chooses position 4, square receives the number 4.
        # letter is the mark ("X" or "O") that the player wants to place.

        """
        later on
        square = x_player.get_move(game)

        square = x_player.get_move(game) returns a number, for example 4.
        That number is stored in the variable 'square'.
        game.make_move(square, letter) passes that number into make_move().
        Inside make_move(), the parameter square receives 4.
        """

        self.board[square] = letter
        # Uses square as the index to access the correct position in the board.
        # For example, if square = 4, this becomes self.board[4] = letter.
        # This replaces the empty space at index 4 with the player's letter.


    def winner(self, letter):
        # Stores all 8 possible winning combinations using board indices
        win_positions = [
            [0, 1, 2],  # First row
            [3, 4, 5],  # Second row
            [6, 7, 8],  # Third row
            [0, 3, 6],  # First column
            [1, 4, 7],  # Second column
            [2, 5, 8],  # Third column
            [0, 4, 8],  # Diagonal (top-left to bottom-right)
            [2, 4, 6]   # Diagonal (top-right to bottom-left)
        ]

        # Goes through each winning combination one at a time
        for position in win_positions:

            # Checks whether EVERY index in the current combination
            # contains the same letter (X or O)
            if all(self.board[i] == letter for i in position):
                return True  # A winning combination was found

        # If none of the 8 combinations matched, there is no winner
        return False

    #X is human, O is computer

def play(game, x_player, o_player):
        # Receives the game and the two player objects (X and O)

        letter = "X"
        # X always gets the first turn. X is the human

        while game.available_moves:
            # Keeps the game running as long as there are empty spaces on the board

            if letter == "X":
                # If it is X's turn, ask the X player to choose a move
                square = x_player.get_move(game)
            else:
                # Otherwise, it is O's turn, so ask the O player to choose a move
                square = o_player.get_move(game)

            # Places the current player's letter at the chosen board position
            game.make_move(square, letter)

            # Displays the updated board after the move
            

            # Checks whether the current player has won
            if game.winner(letter):
                print(letter, "wins!")
                return  # Ends the play() function immediately because someone won

            # Switches turns: if X just played, O plays next; otherwise, X plays next
            if letter == "X":
                letter = "O"
            else:
                letter = "X"

        # This line runs only when the board is full and nobody has won
        print("It's a tie!")

if __name__ == "__main__":
    """
    Checks whether this Python file is being run directly or imported
    by another Python file.

    Python automatically creates a special variable called __name__
    for every Python file.

    If this file is run directly, Python sets __name__ to "__main__".
    If this file is imported by another file, __name__ is set to the
    name of the file instead (for example, "game").

    Therefore, this condition is True only when this file is run
    directly. The indented code will then execute.

    This prevents the game from starting automatically when another
    Python file imports game.py.
    """

    #So, In Python, if __name__ == "__main__": ensures a block of code only runs when the file is executed directly, 
    # rather than when it is imported as a module into another script.
    
    #It ensures the game starts when we run game.py, but doesn't start automatically if another file imports it.

    # Creates an object TicTacToe game (with an empty board).
    game = TicTacToe()

    # Creates a human player who plays as X.
    x_player = HumanPlayer("X")

    # Creates a computer player who plays as O and chooses random moves.
    o_player = RandomComputerPlayer("O")

    # Starts the game by passing the game and both players to the play function.
    play(game, x_player, o_player)