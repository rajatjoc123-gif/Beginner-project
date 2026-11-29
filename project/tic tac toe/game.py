
from player import HumanPlayer, RandomComputerPlayer


class TicTacToe:
    def __init__(self):
        self.board = [" " for _ in range(9)]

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
    def available_moves(self):
        moves = []

        for i in range(9):
            if self.board[i] == " ":
                moves.append(i)

        return moves

    def make_move(self, square, letter):
        self.board[square] = letter

    def winner(self, letter):
        win_positions = [
            [0, 1, 2],
            [3, 4, 5],
            [6, 7, 8],
            [0, 3, 6],
            [1, 4, 7],
            [2, 5, 8],
            [0, 4, 8],
            [2, 4, 6]
        ]

        for position in win_positions:
            if all(self.board[i] == letter for i in position):
                return True

        return False


def play(game, x_player, o_player):
    letter = "X"

    while game.available_moves:
        if letter == "X":
            square = x_player.get_move(game)
        else:
            square = o_player.get_move(game)

        game.make_move(square, letter)
        game.print_board()

        if game.winner(letter):
            print(letter, "wins!")
            return

        if letter == "X":
            letter = "O"
        else:
            letter = "X"

    print("It's a tie!")


if __name__ == "__main__":
    game = TicTacToe()

    x_player = HumanPlayer("X")
    o_player = RandomComputerPlayer("O")

    play(game, x_player, o_player)
