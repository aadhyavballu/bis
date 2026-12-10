https://ieeexplore.ieee.org/document/5393690?utm_source=chatgpt.com


import random
import math

random.seed(42)

NUM_NESTS = 20
ITERATIONS = 100
PA = 0.25
ALPHA = 0.1
BETA = 1.5

def fitness(position):
    return position[0]**2 + position[1]**2

def levy_flight():
    sigma = (
        math.gamma(1 + BETA) * math.sin(math.pi * BETA / 2)
        / (
            math.gamma((1 + BETA) / 2)
            * BETA
            * 2 ** ((BETA - 1) / 2)
        )
    ) ** (1 / BETA)

    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)

    return u / (abs(v) ** (1 / BETA) + 1e-10)

# Initialize nests
nests = [
    [random.uniform(-10, 10), random.uniform(-10, 10)]
    for _ in range(NUM_NESTS)
]

for iteration in range(ITERATIONS):

    for i in range(NUM_NESTS):

        # Generate a new solution using Levy flight
        new_nest = [
            nests[i][d] + ALPHA * levy_flight()
            for d in range(2)
        ]

        new_nest = [
            max(-10, min(10, value))
            for value in new_nest
        ]

        # Compare with a randomly selected nest
        j = random.randint(0, NUM_NESTS - 1)

        if fitness(new_nest) < fitness(nests[j]):
            nests[j] = new_nest

    # Abandon some poor nests
    nests.sort(key=fitness)

    num_abandoned = int(PA * NUM_NESTS)

    for i in range(NUM_NESTS - num_abandoned, NUM_NESTS):
        nests[i] = [
            random.uniform(-10, 10),
            random.uniform(-10, 10)
        ]

best_nest = min(nests, key=fitness)

print("Cuckoo Search Optimization")
print("Best nest:", best_nest)
print("Minimum fitness:", fitness(best_nest))
