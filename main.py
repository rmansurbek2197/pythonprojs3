class TicTacToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)]

    def print_board(self):
        row1 = '| {} | {} | {} |'.format(self.board[0], self.board[1], self.board[2])
        row2 = '| {} | {} | {} |'.format(self.board[3], self.board[4], self.board[5])
        row3 = '| {} | {} | {} |'.format(self.board[6], self.board[7], self.board[8])

        print()
        print(row1)
        print(row2)
        print(row3)
        print()

    def available_moves(self):
        return [i for i, spot in enumerate(self.board) if spot == ' ']

    def empty_cells(self):
        return ' ' in self.board

    def num_empty_cells(self):
        return self.board.count(' ')

    def make_move(self, letter, move):
        if self.board[move] == ' ':
            self.board[move] = letter
            return True
        return False

    def winner(self):
        winning_combos = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
        for combo in winning_combos:
            if self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]] != ' ':
                return self.board[combo[0]]
        if ' ' not in self.board:
            return 'Tie'
        return False

def minimax(board, depth, is_maximizing):
    if board.winner() != False:
        if board.winner() == 'X':
            return -10
        elif board.winner() == 'O':
            return 10
        elif board.winner() == 'Tie':
            return 0

    if is_maximizing:
        best_score = -1000
        for move in board.available_moves():
            board.make_move('O', move)
            score = minimax(board, depth + 1, False)
            board.board[move] = ' '
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = 1000
        for move in board.available_moves():
            board.make_move('X', move)
            score = minimax(board, depth + 1, True)
            board.board[move] = ' '
            best_score = min(score, best_score)
        return best_score

def ai_move(board):
    best_score = -1000
    best_move = 0
    for move in board.available_moves():
        board.make_move('O', move)
        score = minimax(board, 0, False)
        board.board[move] = ' '
        if score > best_score:
            best_score = score
            best_move = move
    return best_move

def main():
    board = TicTacToe()
    while True:
        board.print_board()
        move = input("Enter your move (1-9): ")
        if board.make_move('X', int(move) - 1):
            result = board.winner()
            if result:
                board.print_board()
                if result == 'X':
                    print("You win!")
                elif result == 'O':
                    print("AI wins!")
                else:
                    print("It's a tie!")
                break
            move = ai_move(board)
            board.make_move('O', move)
            result = board.winner()
            if result:
                board.print_board()
                if result == 'X':
                    print("You win!")
                elif result == 'O':
                    print("AI wins!")
                else:
                    print("It's a tie!")
                break
        else:
            print("Invalid move, try again.")

main()