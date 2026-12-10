https://ieeexplore.ieee.org/document/845968


import random
from concurrent.futures import ThreadPoolExecutor

random.seed(42)

NUM_CELLS = 20
ITERATIONS = 100
NEIGHBOR_RADIUS = 1

def fitness(x):
    return x * x

def update_cell(args):
    i, cells, random_factor, noise = args

    # Find neighbouring cells (circular arrangement)
    neighbors = [
        (i + offset) % NUM_CELLS
        for offset in range(-NEIGHBOR_RADIUS, NEIGHBOR_RADIUS + 1)
    ]

    # Find the best neighbour
    best_neighbor = min(
        neighbors,
        key=lambda j: fitness(cells[j])
    )

    # Update current cell using neighbourhood information
    current = cells[i]
    neighbor_value = cells[best_neighbor]

    new_value = (
        current
        + random_factor * (neighbor_value - current)
        + noise
    )

    return max(-10, min(10, new_value))

# Initialize cells with random candidate solutions
cells = [
    random.uniform(-10, 10)
    for _ in range(NUM_CELLS)
]

with ThreadPoolExecutor() as executor:

    for iteration in range(ITERATIONS):

        # Reduce random exploration over time
        noise_scale = 0.2 * (1 - iteration / ITERATIONS)

        tasks = []

        for i in range(NUM_CELLS):
            random_factor = random.random()
            noise = random.uniform(-noise_scale, noise_scale)

            tasks.append(
                (i, cells[:], random_factor, noise)
            )

        # Update cells using parallel execution
        cells = list(executor.map(update_cell, tasks))

best_solution = min(cells, key=fitness)

print("Parallel Cellular Algorithm")
print("Best solution:", best_solution)
print("Minimum fitness:", fitness(best_solution))
