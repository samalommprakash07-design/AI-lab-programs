
from itertools import permutations

# Distance between cities
graph = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

def travelling_salesman(graph):
    n = len(graph)
    cities = list(range(1, n))
    
    min_cost = float("inf")
    best_path = []

    # Try every possible city order
    for path in permutations(cities):
        route = [0] + list(path) + [0]
        cost = 0

        # Calculate total route cost
        for i in range(len(route) - 1):
            cost += graph[route[i]][route[i + 1]]

        # Store the minimum-cost route
        if cost < min_cost:
            min_cost = cost
            best_path = route

    return best_path, min_cost


# Main program
path, cost = travelling_salesman(graph)

print("Best route:")
print(" -> ".join(chr(city + 65) for city in path))
print("Minimum cost:", cost)
