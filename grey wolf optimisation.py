https://ieeexplore.ieee.org/document/9525414?utm_source=chatgpt.com


import random

random.seed(42)

NUM_WOLVES = 20
ITERATIONS = 100

def fitness(position):
    return position[0]**2 + position[1]**2

# Initialize wolves
wolves = [
    [random.uniform(-10, 10), random.uniform(-10, 10)]
    for _ in range(NUM_WOLVES)
]

for iteration in range(ITERATIONS):

    wolves.sort(key=fitness)

    alpha = wolves[0][:]
    beta = wolves[1][:]
    delta = wolves[2][:]

    a = 2 - 2 * iteration / ITERATIONS

    new_wolves = []

    for wolf in wolves:

        new_position = []

        for d in range(2):

            r1 = random.random()
            r2 = random.random()

            A1 = 2 * a * r1 - a
            C1 = 2 * r2
            D_alpha = abs(C1 * alpha[d] - wolf[d])
            X1 = alpha[d] - A1 * D_alpha

            r1 = random.random()
            r2 = random.random()

            A2 = 2 * a * r1 - a
            C2 = 2 * r2
            D_beta = abs(C2 * beta[d] - wolf[d])
            X2 = beta[d] - A2 * D_beta

            r1 = random.random()
            r2 = random.random()

            A3 = 2 * a * r1 - a
            C3 = 2 * r2
            D_delta = abs(C3 * delta[d] - wolf[d])
            X3 = delta[d] - A3 * D_delta

            new_value = (X1 + X2 + X3) / 3
            new_value = max(-10, min(10, new_value))

            new_position.append(new_value)

        new_wolves.append(new_position)

    wolves = new_wolves

best_wolf = min(wolves, key=fitness)

print("Grey Wolf Optimization")
print("Best position:", best_wolf)
print("Minimum fitness:", fitness(best_wolf))
