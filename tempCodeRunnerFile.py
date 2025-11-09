# using MINIMAX() Algorithm--- stimulates future moves to decide the best one
import copy
import math
import random
X = "X"
O = "O"
EMPTY = None
def initial_state():   #Initialising the board
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]
def player(board):
    count = O
    for i in board:
        for j in i:
            if j:
                count += 1
    if count % 2!=0:
        return O
    return X
def actions(board):
    res = set()
    board_len = len(board)
    for i in range(board_len):
        for j in range(board_len):
            if board[i][j] == EMPTY:
                res.add((i,j))
    return res
def result(board, action):
    cur_player = player(board)
    result_board = copy.deepcopy(board)
    (i,j) = action
    result_board[i][j] = cur_player
    return result_board
def horizon_winner(board):
    winner_val = None
    board_len = len(board)
    for i in range(board_len):
        winner_val = board[i][0]
        for j in range(board_len):
            if board[i][j] != winner_val:
                winner_val = None
            if winner_val:
                return winner_val
    return winner_val
def vertical_winner(board):
    winner_val = None
    board_len = len(board)
    for i in range(board_len):
        winner_val = board[0][i]
        for j in range(board_len):
            if board[j][i] != winner_val:
                winner_val = None
            if winner_val:
                return winner_val
    return winner_val
def diagonal_winner(board):
    winner_val = None
    board_len = len(board)
    winner_val = board[0][0]
    for i in range(board_len):
        if board[i][i] != winner_val:
            winner_val = None
    if winner_val:
        return winner_val
    winner_val = board[0][board_len-1]
    for i in range(board_len):
        j = board_len-1-i
        if board[i][j] != winner_val:
            winner_val = None
    return winner_val
def winner(board):
    winner_val = horizon_winner(board) or vertical_winner(board) or diagonal_winner(board) or None
    return winner_val

def terminal(board):
    if winner(board) != None:
        return True
    for i in board:
        for j in i:
            if j == EMPTY:
                return False
    return True
def utility(board):
    winner_val = winner(board)
    if winner_val == X:
        return 1
    elif winner_val == O:
        return -1
    return 0
def max_value(board):
    if terminal(board):
        return utility(board), None
    v = float('-inf')
    move = None
    for action in actions(board):
        x, _ = min_value(result(board, action))
        if x > v:
            v = x
            move = action
            if v == 1:
                return v, move
    return v, move
def min_value(board):
    if terminal(board):
        return utility(board), None
    v = float('-inf')
    move = None
    for action in actions(board):
        x, _ = max_value(result(board, action))
        if x > v:
            v = x
            move = action
            if v == -1:
                return v, move
    return v, move
def minimax(board):
    if terminal(board):
        return None
    else:
        if player(board) == X:
            _, move = max_value(board)
            return move
        else:
            _, move = min_value(board)
            return move
def print_board(board):
    print("\n")
    for row in board:
        print(row, )
        
    print("\n")
if __name__ == "__main__":
    user = None
    board = initial_state()
    ai_turn = False
    print("Choose a player")
    user=input()
    while True:
        game_over =terminal(board)
        playr = player(board)
        if game_over:
            winner = winner(board)
            if winner is None:
                print("Game Over: Tie.")
            else:
                print(f"Game Over: {winner} wins.")
            break;
        else:
            if user != playr and not game_over:
                if ai_turn:
                    move = minimax(board)
                    board = result(board, move)
                    ai_turn = False
                    print("AI's Move")
                    print_board(board)
            elif user == playr and not game_over:
                ai_turn = True
                print("Enter the position to move (row,col)")
                i=int(input("Row:"))
                j=int(input("Col:"))
                if board[i][j] == EMPTY:
                    board = result(board, (i, j))
                    print("Your Move")
                    print_board(board)
        






