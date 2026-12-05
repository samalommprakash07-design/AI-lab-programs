
# 8 Queens Problem using Backtracking

N = 8

# Check whether a queen can be placed safely
def is_safe(board, row, col):

    # Check the same column in previous rows
    for i in range(row):
        if board[i] == col:
            return False

    # Check the upper-left diagonal
    for i, j in zip(range(row - 1, -1, -1),
                    range(col - 1, -1, -1)):
        if board[i] == j:
            return False

    # Check the upper-right diagonal
    for i, j in zip(range(row - 1, -1, -1),
                    range(col + 1, N)):
        if board[i] == j:
            return False

    return True


# Solve the problem using backtracking
def solve(board, row):

    # If all 8 queens are placed
    if row == N:
        return True

    # Try each column in the current row
    for col in range(N):
        if is_safe(board, row, col):

            board[row] = col

            # Place queens in the next row
            if solve(board, row + 1):
                return True

            # Backtrack
            board[row] = -1

    return False


# Print the chessboard
def print_board(board):
    for row in range(N):
        for col in range(N):
            if board[row] == col:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


# Main program
board = [-1] * N

if solve(board, 0):
    print("Solution of 8 Queens Problem:")
    print_board(board)
else:
    print("No solution exists")
