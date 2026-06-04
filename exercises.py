'''
AAU, after entering a move, I should once again be presented with the updated game board, notified of the current turn, and asked to enter a move for the other player. This process should continue until there is a winner or a tie
AAU, I should see a message at the end of the game indicating the winner or stating that the game ended in a tie.
'''

def welcome_message():
    print("Welcome to Terminal Tic Tac Toe!")
class Game():
    def __init__(self, turn="X", tie=False, winner=None):
        self.board = {
            'a1': None, 'b1': None, 'c1': None,
            'a2': None, 'b2': None, 'c2': None,
            'a3': None, 'b3': None, 'c3': None
        }
        self.current_player = turn
        self.game_over = False
        self.tie = tie
        self.winner = winner

    def play_game(self):
        while not self.game_over:
            self.render()
            move = input(f"Enter a valid move (example: A1): ").lower()
            self.get_move(move)
            self.check_for_winner()
            self.check_for_tie()
            self.switch_turn()

    def print_board(self):
        b = self.board
        print(f"""
                A   B   C
            1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
                ----------
            2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
                ----------
            3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
        """)

    def print_message(self):
        if self.tie:
            print("Tie game!")
        elif self.winner:
            print(f"{self.winner} wins the game!")
        else:
            print(f"It's player {self.current_player}'s turn!")

    def render(self):
        self.print_board()
        self.print_message()

    def get_move(self, move):
        if move not in self.board:
            print("Invalid move. Try again.")
            return
        if self.board[move] is not None:
            print("That spot is already taken. Try again.")
            return
        self.board[move] = self.current_player

    def check_for_winner(self):
        board = self.board
        lines = [
            ('a1','b1','c1'),('a2','b2','c2'),('a3','b3','c3'),
            ('a1','a2','a3'),('b1','b2','b3'),('c1','c2','c3'),
            ('a1','b2','c3'),('a3','b2','c1')
        ]
        for a,b,c in lines:
            if board[a] and board[a] == board[b] == board[c]:
                self.winner = board[a]
                self.game_over = True
                return

    def check_for_tie(self):
        if not any(v is None for v in self.board.values()) and not self.winner:
            self.tie = True
            self.game_over = True

    def switch_turn(self):
        if not self.game_over:
            self.current_player = 'O' if self.current_player == 'X' else 'X'

if __name__ == "__main__":
    welcome_message()
    game = Game()
    game.play_game()