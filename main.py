from experiments import run_density_experiment, run_rule_experiment
from plots import plot_density_results, plot_rule_results


def main():
    print("Running density experiment...")
    density_results = run_density_experiment()
    density_results.to_csv("results/density_experiment.csv", index=False)
    plot_density_results(density_results, "results/density_experiment.png")

    print("Running rule variation experiment...")
    rule_results = run_rule_experiment()
    rule_results.to_csv("results/rule_experiment.csv", index=False)
    plot_rule_results(rule_results, "results/rule_experiment.png")

    print("Experiments complete. Results saved in the results folder.")


if __name__ == "__main__":
    main()