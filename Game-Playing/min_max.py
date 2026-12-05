
# Minimax Algorithm

def minimax(depth, node, maximizing_player, values):

    # Base case: leaf node
    if depth == 3:
        return values[node]

    if maximizing_player:
        best = float('-inf')

        # Check both child nodes
        for i in range(2):
            value = minimax(
                depth + 1,
                node * 2 + i,
                False,
                values
            )
            best = max(best, value)

        return best

    else:
        best = float('inf')

        # Check both child nodes
        for i in range(2):
            value = minimax(
                depth + 1,
                node * 2 + i,
                True,
                values
            )
            best = min(best, value)

        return best


# Main program
values = [3, 5, 6, 9, 1, 2, 0, -1]

result = minimax(
    depth=0,
    node=0,
    maximizing_player=True,
    values=values
)

print("Optimal value:", result)
