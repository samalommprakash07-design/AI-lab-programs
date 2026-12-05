
# Hill Climbing Algorithm

def objective(x):
    return -(x - 3) ** 2 + 9

def hill_climbing(start):
    current = start
    step_size = 1

    while True:
        current_value = objective(current)

        # Generate neighboring states
        left = current - step_size
        right = current + step_size

        left_value = objective(left)
        right_value = objective(right)

        # Move to a better neighbor
        if left_value > current_value:
            current = left
        elif right_value > current_value:
            current = right
        else:
            break

    return current, objective(current)


# Main program
start = 0

best_x, best_value = hill_climbing(start)

print("Best state:", best_x)
print("Maximum value:", best_value)
