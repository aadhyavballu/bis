//https://ieeexplore.ieee.org/document/543973?utm_source=chatgpt.com//

import random

random.seed(42)

POPULATION_SIZE = 10
GENERATIONS = 50
CHROMOSOME_LENGTH = 5
MUTATION_RATE = 0.01

def decode(chromosome):
    return int("".join(map(str, chromosome)), 2)

def fitness(chromosome):
    x = decode(chromosome)
    return x * x

def selection(population):
    total = sum(fitness(c) for c in population)

    if total == 0:
        return random.choice(population)

    pick = random.uniform(0, total)
    current = 0

    for chromosome in population:
        current += fitness(chromosome)
        if current >= pick:
            return chromosome[:]

    return population[-1][:]

def crossover(parent1, parent2):
    point = random.randint(1, CHROMOSOME_LENGTH - 1)

    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]

    return child1, child2

def mutation(chromosome):
    for i in range(CHROMOSOME_LENGTH):
        if random.random() < MUTATION_RATE:
            chromosome[i] = 1 - chromosome[i]

    return chromosome

# Initialize population
population = [
    [random.randint(0, 1) for _ in range(CHROMOSOME_LENGTH)]
    for _ in range(POPULATION_SIZE)
]

for generation in range(GENERATIONS):
    new_population = []

    # Preserve the best chromosome (elitism)
    best = max(population, key=fitness)
    new_population.append(best[:])

    while len(new_population) < POPULATION_SIZE:
        parent1 = selection(population)
        parent2 = selection(population)

        child1, child2 = crossover(parent1, parent2)

        new_population.append(mutation(child1))

        if len(new_population) < POPULATION_SIZE:
            new_population.append(mutation(child2))

    population = new_population

best = max(population, key=fitness)

print("Genetic Algorithm")
print("Best chromosome:", best)
print("Best value of x:", decode(best))
print("Maximum fitness:", fitness(best))
