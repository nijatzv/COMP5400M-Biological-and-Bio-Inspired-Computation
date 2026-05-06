import matplotlib.pyplot as plt


def plot_density_results(df, output_path):
    summary = df.groupby(["density", "generation"])["alive_cells"].mean().reset_index()

    plt.figure(figsize=(8, 5))

    for density in summary["density"].unique():
        subset = summary[summary["density"] == density]
        plt.plot(subset["generation"], subset["alive_cells"], label=f"Density {density}")

    plt.xlabel("Generation")
    plt.ylabel("Average alive cells")
    plt.title("Effect of Initial Density on Alive Cell Count")
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()


def plot_rule_results(df, output_path):
    summary = df.groupby(["rule", "generation"])["alive_cells"].mean().reset_index()

    plt.figure(figsize=(8, 5))

    for rule in summary["rule"].unique():
        subset = summary[summary["rule"] == rule]
        plt.plot(subset["generation"], subset["alive_cells"], label=rule)

    plt.xlabel("Generation")
    plt.ylabel("Average alive cells")
    plt.title("Standard vs Modified Game of Life Rules")
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()