# using MINIMAX() Algorithm
# stimulates future moves to decide the best one

import copy
X = "X"
O = "O"
EMPTY = None
def initial_state():
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]
def player(board):
    count = 0
    for row in board:
        for cell in row:
            if cell is not None:
                count+=1
    return X if count % 2 == 0 else O
def actions(board):
    res = set()
    n = len(board)
    for i in range(n):
        for j in range(n):
            if board[i][j] == EMPTY:
                res.add((i, j))
    return res
def result(board, action):
    i, j = action
    if board[i][j] is not None:
        raise ValueError("Invalid move: cell is not empty")
    new_board = copy. deepcopy(board)
    new_board[i][j] = player(board)
    return new_board
def horizon_winner(board):
    for row in board:
        if row[0] is not None and row.count(row[0]) == len(row):
            return row[0]
    return None
def vertical_winner(board):
    n = len(board)
    for col in range(n):
        column = [board[r][col] for r in range(n)]
        if column[0] is not None and column.count(column[0]) == n:
            return column[0]
    return None
def diagonal_winner(board):
    n = len(board)
    if board[0][0] is not None and all(board[i][i] == board[0][0] for i in range(n)):
        return board[0][0]
    if board[0][n-1] is not None and all(board[i][n-1-i] == board[0][n-1] for i in range(n)):
        return board[0][n-1]
def winner(board):
    return horizon_winner(board) or vertical_winner(board) or diagonal_winner(board)
def terminal(board):
    if winner(board) is not None:
        return True
    for row in board:
        for cell in row:
            if cell == EMPTY:
                return False
    return True
def utility(board):
    w = winner(board)
    if w == X:
        return 1
    if w == O:
        return -1
    return 0
def max_value(board):
    if terminal(board):
        return utility(board), None
    v = float('-inf')
    best_move = None
    for action in actions(board):
        val, _ = min_value(result(board, action))
        if val > v:
            v = val
            best_move = action
            if v == 1:
                break
    return v, best_move
def min_value(board):
    if terminal(board):
        return utility(board), None
    v = float('inf')
    best_move = None
    for action in actions(board):
        val, _ = max_value(result(board, action))
        if val < v:
            v = val
            best_move = action
            if v == -1:
                break
    return v, best_move
def minimax(board):
    if terminal(board):
        return None
    curr = player(board)
    if curr == X:
        _, move = max_value(board)
    else:
        _, move = min_value(board)
    return move
def print_board(board):
    print("\n Board: ")
    for row in board:
        display_row = [cell if cell is not None else '.' for cell in row]
        print('.'.join(display_row))
    print()
if __name__== "__main__":
    board = initial_state()
    human = None
    while human not in ("X", "O"):
        human_in = input("X or O :").strip().upper()
        if human_in in ("X", "O"):
            human = human_in
        else:
            print("Enter X or O: ")
    print_board(board)
    while True:
        if terminal(board):
            w = winner(board)
            if w is None:
                print("GAME OVER: TIE.")
            else:
                print(f"GAME OVER: {w} wins.")
            break
        curr = player(board)
        if curr == human:
            valid = False
            while not valid:
                try:
                    print("Your TURN. Enter ROW and COL (0,1 or 2). ")
                    i = int(input("ROW: ").strip())
                    j = int(input("COL: ").strip())
                    if (i, j) not in actions(board):
                        print("INVALID MOVE. CELL OCCUPIED or OUT OF RANGE.")
                        continue
                    board = result(board, (i,j))
                    valid = True
                    print("YOUR MOVE: ")
                    print_board(board)
                except ValueError:
                    print("Please enter integer like 0, 1 or 2. ")
                except Exception as e:
                    print(e)
        else:
            move = minimax(board)
            board = result(board, move)
            print("AI's move: ")
            print_board(board)