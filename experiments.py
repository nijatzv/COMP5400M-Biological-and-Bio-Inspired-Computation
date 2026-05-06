import pandas as pd
from game_of_life import GameOfLife


def run_density_experiment(
    densities=(0.1, 0.3, 0.5),
    size=50,
    generations=100,
    repeats=5
):
    results = []

    for density in densities:
        for repeat in range(repeats):
            simulation = GameOfLife(
                size=size,
                density=density,
                birth_rules=(3,),
                survival_rules=(2, 3),
                seed=repeat
            )

            alive_counts = simulation.run(generations)

            for generation, alive in enumerate(alive_counts):
                results.append({
                    "experiment": "density",
                    "density": density,
                    "rule": "B3/S23",
                    "repeat": repeat,
                    "generation": generation,
                    "alive_cells": alive
                })

    return pd.DataFrame(results)


def run_rule_experiment(
    density=0.3,
    size=50,
    generations=100,
    repeats=5
):
    rules = {
        "B3/S23_standard": ((3,), (2, 3)),
        "B3/S234_modified": ((3,), (2, 3, 4))
    }

    results = []

    for rule_name, (birth, survival) in rules.items():
        for repeat in range(repeats):
            simulation = GameOfLife(
                size=size,
                density=density,
                birth_rules=birth,
                survival_rules=survival,
                seed=repeat
            )

            alive_counts = simulation.run(generations)

            for generation, alive in enumerate(alive_counts):
                results.append({
                    "experiment": "rule_variation",
                    "density": density,
                    "rule": rule_name,
                    "repeat": repeat,
                    "generation": generation,
                    "alive_cells": alive
                })

    return pd.DataFrame(results)