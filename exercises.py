

class Game:
    def __init__(self):
        self.turn = "X"
        self.tie = False
        self.winner = None
        self.board = {'a1': None, 'b1': None, 'c1': None,'a2': None, 'b2': None, 'c2': None,'a3': None, 'b3': None, 'c3': None,}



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
    ## If there is a tie: print("Tie game!")
        if self.tie:
            print("Tie Game!")
        ## If there is a winner: print(f"{self.winner} wins the game!")
        elif self.winner:
            print(f"{self.winner} wins the game!")
        ## Otherwise: print(f"It's player {self.turn}'s turn!")
        else:
            print(f"It's player {self.turn}'s turn!")

    def render(self):
        self.print_board()
    # Call upon print_board
        self.print_message()
    ## Call upon print_message


    def play_game(self):
        while not self.winner and not self.tie:
            self.render()             # Show current board and messages
            self.place_peice()        # Get player input
            self.check_winner()       # Check for a winner
            self.check_for_tie()      # Check for a tie
            if not self.winner and not self.tie:
                self.switch_turn()    # Switch turns only if game continues

        # Render final state
        self.render()


    def place_peice(self):
        valid_moves = {"a1", "b1", "c1",
               "a2", "b2", "c2",
               "a3", "b3", "c3"}
        while True:
            move = input(f"Enter a valid move (example: A1): ").lower()
            if move in valid_moves and self.board[move] is None:
                self.board[move] = self.turn
                break 
            else:
               print("INVALID MOVE, please try again")


    def check_winner(self):
        winning_moves = {
            # rows
            self.board['a1'] and (self.board['a1'] == self.board['b1'] == self.board['c1']),
            self.board['a2'] and (self.board['a2'] == self.board['b2'] == self.board['c2']),
            self.board['a3'] and (self.board['a3'] == self.board['b3'] == self.board['c3']),


            # columns
             self.board['a1'] and (self.board['a1'] == self.board['a2'] == self.board['a3']),
             self.board['b1'] and (self.board['b1'] == self.board['b2'] == self.board['b3']),
             self.board['c1'] and (self.board['c1'] == self.board['c2'] == self.board['c3']),

            # diagonals
           self.board['a1'] and (self.board['a1'] == self.board['b2'] == self.board['c3']),
           self.board['c1'] and (self.board['c1'] == self.board['b2'] == self.board['a3']),
        }
        if True in winning_moves:
            self.winner = self.turn
            return True

    def check_for_tie(self):
        winning_moves = {
            # rows
            self.board['a1'] and (self.board['a1'] == self.board['b1'] == self.board['c1']),
            self.board['a2'] and (self.board['a2'] == self.board['b2'] == self.board['c2']),
            self.board['a3'] and (self.board['a3'] == self.board['b3'] == self.board['c3']),

            # columns
            self.board['a1'] and (self.board['a1'] == self.board['a2'] == self.board['a3']),
            self.board['b1'] and (self.board['b1'] == self.board['b2'] == self.board['b3']),
            self.board['c1'] and (self.board['c1'] == self.board['c2'] == self.board['c3']),

            # diagonals
            self.board['a1'] and (self.board['a1'] == self.board['b2'] == self.board['c3']),
            self.board['c1'] and (self.board['c1'] == self.board['b2'] == self.board['a3']),
        }

        board_full = all(value is not None for value in self.board.values())

        if board_full and True not in winning_moves:
            self.tie = True
       

    
    def switch_turn(self):
        self.turn = 'O' if self.turn == 'X' else 'X'






game_instance = Game()
game_instance.play_game()

