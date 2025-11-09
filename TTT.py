# # using MINIMAX() Algorithm--- stimulates future moves to decide the best one
# import copy
# import math
# import random
# X = "X"
# O = "O"
# EMPTY = None
# def initial_state():   #Initialising the board
#     return [[EMPTY, EMPTY, EMPTY],
#             [EMPTY, EMPTY, EMPTY],
#             [EMPTY, EMPTY, EMPTY]]
# def player(board):
#     count = 0
#     for i in board:
#         for j in i:
#             if j:
#                 count += 1
#     if count % 2!=0:
#         return O
#     return X
# def actions(board):
#     res = set()
#     board_len = len(board)
#     for i in range(board_len):
#         for j in range(board_len):
#             if board[i][j] == EMPTY:
#                 res.add((i,j))
#     return res
# def result(board, action):
#     cur_player = player(board)
#     result_board = copy.deepcopy(board)
#     (i,j) = action
#     result_board[i][j] = cur_player
#     return result_board
# def horizon_winner(board):
#     winner_val = None
#     board_len = len(board)
#     for i in range(board_len):
#         winner_val = board[i][0]
#         for j in range(board_len):
#             if board[i][j] != winner_val:
#                 winner_val = None
#             if winner_val:
#                 return winner_val
#     return winner_val
# def vertical_winner(board):
#     winner_val = None
#     board_len = len(board)
#     for i in range(board_len):
#         winner_val = board[0][i]
#         for j in range(board_len):
#             if board[j][i] != winner_val:
#                 winner_val = None
#             if winner_val:
#                 return winner_val
#     return winner_val
# def diagonal_winner(board):
#     winner_val = None
#     board_len = len(board)
#     winner_val = board[0][0]
#     for i in range(board_len):
#         if board[i][i] != winner_val:
#             winner_val = None
#     if winner_val:
#         return winner_val
#     winner_val = board[0][board_len-1]
#     for i in range(board_len):
#         j = board_len-1-i
#         if board[i][j] != winner_val:
#             winner_val = None
#     return winner_val
# def winner(board):
#     winner_val = horizon_winner(board) or vertical_winner(board) or diagonal_winner(board) or None
#     return winner_val

# def terminal(board):
#     if winner(board) != None:
#         return True
#     for i in board:
#         for j in i:
#             if j == EMPTY:
#                 return False
#     return True
# def utility(board):
#     winner_val = winner(board)
#     if winner_val == X:
#         return 1
#     elif winner_val == O:
#         return -1
#     return 0
# def max_value(board):
#     if terminal(board):
#         return utility(board), None
#     v = float('-inf')
#     move = None
#     for action in actions(board):
#         x, _ = min_value(result(board, action))
#         if x > v:
#             v = x
#             move = action
#             if v == 1:
#                 return v, move
#     return v, move
# def min_value(board):
#     if terminal(board):
#         return utility(board), None
#     v = float('-inf')
#     move = None
#     for action in actions(board):
#         x, _ = max_value(result(board, action))
#         if x > v:
#             v = x
#             move = action
#             if v == -1:
#                 return v, move
#     return v, move
# def minimax(board):
#     if terminal(board):
#         return None
#     else:
#         if player(board) == X:
#             _, move = max_value(board)
#             return move
#         else:
#             _, move = min_value(board)
#             return move
# def print_board(board):
#     print("\n")
#     for row in board:
#         print(row, )
        
#     print("\n")
# if __name__ == "__main__":
#     user = None
#     board = initial_state()
#     ai_turn = False
#     print("Choose a player")
#     user=input()
#     while True:
#         game_over =terminal(board)
#         playr = player(board)
#         if game_over:
#             winner = winner(board)
#             if winner is None:
#                 print("Game Over: Tie.")
#             else:
#                 print(f"Game Over: {winner} wins.")
#             break;
#         else:
#             if user != playr and not game_over:
#                 if ai_turn:
#                     move = minimax(board)
#                     board = result(board, move)
#                     ai_turn = False
#                     print("AI's Move")
#                     print_board(board)
#             elif user == playr and not game_over:
#                 ai_turn = True
#                 print("Enter the position to move (row,col)")
#                 i=int(input("Row:"))
#                 j=int(input("Col:"))
#                 if board[i][j] == EMPTY:
#                     board = result(board, (i, j))
#                     print("Your Move")
#                     print_board(board)
        

# ttt_minimax.py -- corrected Tic-Tac-Toe with Minimax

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
                count += 1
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
        raise Exception("Invalid action: cell is not empty")
    new_board = copy.deepcopy(board)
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
    return None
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
            if v == 1:  # best possible for max
                return v, best_move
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
                return v, best_move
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
    print("\nBoard:")
    for row in board:
        printable = [cell if cell is not None else '.' for cell in row]
        print(' '.join(printable))
    print()

if __name__ == "__main__":
    board = initial_state()
    human = None
    while human not in ("X", "O"):
        human_in = input("Choose a player (X or O): ").strip().upper()
        if human_in in ("X", "O"):
            human = human_in
        else:
            print("Please enter X or O.")
    print_board(board)
    while True:
        if terminal(board):
            w = winner(board)
            if w is None:
                print("Game Over: Tie.")
            else:
                print(f"Game Over: {w} wins.")
            break

        curr = player(board)
        if curr == human:
            valid = False
            while not valid:
                try:
                    print("Your turn. Enter row and column (0, 1, or 2).")
                    i = int(input("Row: ").strip())
                    j = int(input("Col: ").strip())
                    if (i, j) not in actions(board):
                        print("Invalid move: cell occupied or out of range. Try again.")
                        continue
                    board = result(board, (i, j))
                    valid = True
                    print("Your Move:")
                    print_board(board)
                except ValueError:
                    print("Please enter integer 0, 1, or 2.")
                except Exception as e:
                    print(e)
        else:
            move = minimax(board)
            board = result(board, move)
            print("AI's Move:")
            print_board(board)





