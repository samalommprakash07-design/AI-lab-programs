
# Tic-Tac-Toe using Minimax Algorithm

board = [" "] * 9

# Display the board
def print_board():
    print()
    for i in range(0, 9, 3):
        print("|".join(board[i:i+3]))
        if i < 6:
            print("-----")
    print()

# Check the winner
def check_winner():
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] != " ":
            return board[a]

    return None

# Minimax algorithm
def minimax(is_maximizing):
    winner = check_winner()

    if winner == "O":
        return 1
    if winner == "X":
        return -1
    if " " not in board:
        return 0

    if is_maximizing:
        best_score = float("-inf")

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(False)
                board[i] = " "
                best_score = max(best_score, score)

        return best_score

    else:
        best_score = float("inf")

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(True)
                board[i] = " "
                best_score = min(best_score, score)

        return best_score

# Find the AI's best move
def ai_move():
    best_score = float("-inf")
    move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    if move != -1:
        board[move] = "O"

# Main game
print("Tic-Tac-Toe")
print("You are X, AI is O")
print("Positions are numbered 1 to 9:")

print("1|2|3")
print("-----")
print("4|5|6")
print("-----")
print("7|8|9")

while True:
    # Human player's turn
    try:
        position = int(input("Enter position (1-9): ")) - 1
    except ValueError:
        print("Enter a valid number.")
        continue

    if position < 0 or position > 8 or board[position] != " ":
        print("Invalid position! Try again.")
        continue

    board[position] = "X"
    print_board()

    if check_winner() == "X":
        print("You win!")
        break

    if " " not in board:
        print("It's a draw!")
        break

    # AI player's turn
    ai_move()
    print("AI's move:")
    print_board()

    if check_winner() == "O":
        print("AI wins!")
        break

    if " " not in board:
        print("It's a draw!")
        break
