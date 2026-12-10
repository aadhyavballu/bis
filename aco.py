https://ieeexplore.ieee.org/document/585892?utm_source=chatgpt.com

import random

random.seed(42)

# Distance matrix between 5 cities
distance = [
    [0, 10, 20, 25, 15],
    [10, 0, 35, 30, 20],
    [20, 35, 0, 15, 30],
    [25, 30, 15, 0, 10],
    [15, 20, 30, 10, 0]
]

NUM_CITIES = len(distance)
NUM_ANTS = 10
ITERATIONS = 100

ALPHA = 1
BETA = 2
EVAPORATION = 0.5
Q = 100

# Initialize pheromone levels
pheromone = [
    [1.0 for _ in range(NUM_CITIES)]
    for _ in range(NUM_CITIES)
]

def route_distance(route):
    total = 0

    for i in range(len(route) - 1):
        total += distance[route[i]][route[i + 1]]

    total += distance[route[-1]][route[0]]

    return total

def select_next_city(current, unvisited):
    probabilities = []

    for city in unvisited:
        tau = pheromone[current][city] ** ALPHA
        eta = (1 / distance[current][city]) ** BETA
        probabilities.append(tau * eta)

    total = sum(probabilities)
    probabilities = [p / total for p in probabilities]

    return random.choices(
        list(unvisited),
        weights=probabilities,
        k=1
    )[0]

best_route = None
best_distance = float("inf")

for iteration in range(ITERATIONS):

    all_routes = []

    for ant in range(NUM_ANTS):
        start = random.randint(0, NUM_CITIES - 1)

        route = [start]
        unvisited = set(range(NUM_CITIES))
        unvisited.remove(start)

        while unvisited:
            current = route[-1]
            next_city = select_next_city(current, unvisited)

            route.append(next_city)
            unvisited.remove(next_city)

        cost = route_distance(route)
        all_routes.append((route, cost))

        if cost < best_distance:
            best_distance = cost
            best_route = route[:]

    # Pheromone evaporation
    for i in range(NUM_CITIES):
        for j in range(NUM_CITIES):
            pheromone[i][j] *= (1 - EVAPORATION)

    # Pheromone deposit
    for route, cost in all_routes:
        deposit = Q / cost

        for i in range(len(route) - 1):
            a = route[i]
            b = route[i + 1]

            pheromone[a][b] += deposit
            pheromone[b][a] += deposit

        # Return to starting city
        a = route[-1]
        b = route[0]

        pheromone[a][b] += deposit
        pheromone[b][a] += deposit

print("Ant Colony Optimization")

print("Best route:")
print(" -> ".join(chr(65 + city) for city in best_route)
      + " -> " + chr(65 + best_route[0]))

print("Minimum distance:", best_distance)
