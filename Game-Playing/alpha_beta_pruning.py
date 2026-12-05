
# Alpha-Beta Pruning Algorithm

def alpha_beta(depth, node, maximizing_player,
               values, alpha, beta):

    # Base case: leaf node
    if depth == 3:
        return values[node]

    if maximizing_player:
        best = float('-inf')

        # Visit left and right children
        for i in range(2):
            value = alpha_beta(
                depth + 1,
                node * 2 + i,
                False,
                values,
                alpha,
                beta
            )

            best = max(best, value)
            alpha = max(alpha, best)

            # Prune unnecessary branches
            if beta <= alpha:
                break

        return best

    else:
        best = float('inf')

        # Visit left and right children
        for i in range(2):
            value = alpha_beta(
                depth + 1,
                node * 2 + i,
                True,
                values,
                alpha,
                beta
            )

            best = min(best, value)
            beta = min(beta, best)

            # Prune unnecessary branches
            if beta <= alpha:
                break

        return best


# Main program
# Eight leaf-node values
values = [3, 5, 6, 9, 1, 2, 0, -1]

result = alpha_beta(
    depth=0,
    node=0,
    maximizing_player=True,
    values=values,
    alpha=float('-inf'),
    beta=float('inf')
)

print("Optimal value:", result)
