import numpy as np


class GameOfLife:
    """
    Conway's Game of Life simulation.

    Cells:
    1 = alive
    0 = dead

    Standard rule:
    Birth => 3 neighbours / Survival => 2or3 neighbours
    - Dead cell becomes alive with exactly 3 neighbours.
    - Alive cell survives with 2 or 3 neighbours.
    """

    def __init__(self, size=50, density=0.3, birth_rules=(3,), survival_rules=(2, 3), seed=None):
        self.size = size
        self.density = density
        self.birth_rules = birth_rules
        self.survival_rules = survival_rules

        if seed is not None:
            np.random.seed(seed)

        self.grid = np.random.choice(
            [0, 1],
            size=(size, size),
            p=[1 - density, density]
        )

    def count_neighbors(self, x, y):
        total = 0

        for i in range(x - 1, x + 2):
            for j in range(y - 1, y + 2):
                if i == x and j == y:
                    continue

                # Toroidal boundary: edges wrap around
                total += self.grid[i % self.size, j % self.size]

        return total

    def step(self):
        new_grid = self.grid.copy()

        for x in range(self.size):
            for y in range(self.size):
                neighbours = self.count_neighbors(x, y)

                if self.grid[x, y] == 1:
                    if neighbours in self.survival_rules:
                        new_grid[x, y] = 1
                    else:
                        new_grid[x, y] = 0
                else:
                    if neighbours in self.birth_rules:
                        new_grid[x, y] = 1
                    else:
                        new_grid[x, y] = 0

        self.grid = new_grid

    def alive_count(self):
        return np.sum(self.grid)

    def run(self, generations=100):
        alive_counts = []

        for _ in range(generations):
            alive_counts.append(self.alive_count())
            self.step()

        return alive_counts