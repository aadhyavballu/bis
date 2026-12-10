https://ieeexplore.ieee.org/document/8285696?utm_source=chatgpt.com


import random

random.seed(42)

POPULATION_SIZE = 30
GENERATIONS = 100

HEAD_LENGTH = 5
TAIL_LENGTH = HEAD_LENGTH + 1
GENE_LENGTH = HEAD_LENGTH + TAIL_LENGTH

MUTATION_RATE = 0.05

FUNCTIONS = ["+", "-", "*", "/"]
TERMINALS = ["x", "1", "2"]

X_VALUES = [-2, -1, 0, 1, 2]

def random_gene():
    gene = []

    # Head can contain functions or terminals
    for _ in range(HEAD_LENGTH):
        gene.append(random.choice(FUNCTIONS + TERMINALS))

    # Tail contains only terminals
    for _ in range(TAIL_LENGTH):
        gene.append(random.choice(TERMINALS))

    return gene

def decode_gene(gene):
    index = [0]

    def build_tree():
        symbol = gene[index[0]]
        index[0] += 1

        if symbol in TERMINALS:
            return symbol

        left = build_tree()
        right = build_tree()

        return (symbol, left, right)

    return build_tree()

def evaluate_tree(tree, x):
    if isinstance(tree, str):
        if tree == "x":
            return x
        return float(tree)

    operator, left, right = tree

    a = evaluate_tree(left, x)
    b = evaluate_tree(right, x)

    if operator == "+":
        return a + b

    if operator == "-":
        return a - b

    if operator == "*":
        return a * b

    if operator == "/":
        if abs(b) < 1e-8:
            return 1.0
        return a / b

def expression_string(tree):
    if isinstance(tree, str):
        return tree

    operator, left, right = tree

    return (
        "(" + expression_string(left)
        + " " + operator + " "
        + expression_string(right) + ")"
    )

def fitness(gene):
    try:
        tree = decode_gene(gene)
        error = 0

        for x in X_VALUES:
            predicted = evaluate_tree(tree, x)
            actual = x * x

            # Penalize excessively large values
            if abs(predicted) > 1e6:
                return float("inf")

            error += (predicted - actual) ** 2

        return error / len(X_VALUES)

    except (IndexError, OverflowError, ZeroDivisionError):
        return float("inf")

def selection(population):
    contestants = random.sample(population, 3)
    return min(contestants, key=fitness)[:]

def crossover(parent1, parent2):
    point = random.randint(1, GENE_LENGTH - 1)

    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]

    return child1, child2

def mutation(gene):
    for i in range(GENE_LENGTH):

        if random.random() < MUTATION_RATE:

            if i < HEAD_LENGTH:
                gene[i] = random.choice(FUNCTIONS + TERMINALS)
            else:
                gene[i] = random.choice(TERMINALS)

    return gene

# Initialize population
population = [
    random_gene()
    for _ in range(POPULATION_SIZE)
]

for generation in range(GENERATIONS):

    population.sort(key=fitness)

    # Preserve the best chromosome
    new_population = [population[0][:]]

    while len(new_population) < POPULATION_SIZE:

        parent1 = selection(population)
        parent2 = selection(population)

        child1, child2 = crossover(parent1, parent2)

        child1 = mutation(child1)
        child2 = mutation(child2)

        new_population.append(child1)

        if len(new_population) < POPULATION_SIZE:
            new_population.append(child2)

    population = new_population

best_gene = min(population, key=fitness)
best_tree = decode_gene(best_gene)

print("Gene Expression Programming")
print("Best chromosome:", best_gene)
print("Best expression:", expression_string(best_tree))
print("Minimum mean squared error:", fitness(best_gene))
