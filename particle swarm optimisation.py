https://ieeexplore.ieee.org/document/488968/citations#citations
import random

random.seed(42)

NUM_PARTICLES = 20
ITERATIONS = 100

W = 0.7       # Inertia weight
C1 = 1.5      # Cognitive coefficient
C2 = 1.5      # Social coefficient

def fitness(position):
    x, y = position
    return x*x + y*y

# Initialize particles
particles = []

for _ in range(NUM_PARTICLES):
    position = [
        random.uniform(-10, 10),
        random.uniform(-10, 10)
    ]

    velocity = [
        random.uniform(-1, 1),
        random.uniform(-1, 1)
    ]

    particles.append({
        "position": position,
        "velocity": velocity,
        "pbest": position[:],
        "pbest_fitness": fitness(position)
    })

# Initialize global best
gbest = min(
    particles,
    key=lambda p: p["pbest_fitness"]
)["pbest"][:]

for iteration in range(ITERATIONS):

    for particle in particles:
        position = particle["position"]
        velocity = particle["velocity"]
        pbest = particle["pbest"]

        for d in range(2):
            r1 = random.random()
            r2 = random.random()

            velocity[d] = (
                W * velocity[d]
                + C1 * r1 * (pbest[d] - position[d])
                + C2 * r2 * (gbest[d] - position[d])
            )

            position[d] += velocity[d]

        current_fitness = fitness(position)

        if current_fitness < particle["pbest_fitness"]:
            particle["pbest"] = position[:]
            particle["pbest_fitness"] = current_fitness

    best_particle = min(
        particles,
        key=lambda p: p["pbest_fitness"]
    )

    if best_particle["pbest_fitness"] < fitness(gbest):
        gbest = best_particle["pbest"][:]

print("Particle Swarm Optimization")
print("Best position:", gbest)
print("Minimum fitness:", fitness(gbest))
