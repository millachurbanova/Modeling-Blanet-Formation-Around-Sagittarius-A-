import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("results/settling_model_comparison.csv")

grain_sizes = sorted(data["Grain_Size_m"].unique())
alpha_values = sorted(data["Alpha"].unique())

fig, axes = plt.subplots(
    len(alpha_values), 1,
    figsize=(10, 12),
    sharex=True
)

for ax, alpha in zip(axes, alpha_values):

    subset_alpha = data[data["Alpha"] == alpha]

    for grain_size in grain_sizes:

        subset = subset_alpha[
            subset_alpha["Grain_Size_m"] == grain_size
        ]

        percent_difference = (
            abs(subset["Height_Ratio_Alternative"]
                - subset["Height_Ratio_Old"])
            / subset["Height_Ratio_Old"]
        ) * 100

        ax.plot(
            subset["Radius_pc"],
            percent_difference,
            label=f"{grain_size:g} m"
        )

    ax.set_ylabel("Difference (%)")
    ax.set_title(f"Alpha = {alpha:g}")
    ax.grid(True)
    ax.legend()

axes[-1].set_xlabel("Radius (pc)")

plt.tight_layout()

plt.savefig(
    "results/settling_model_disagreement.png",
    dpi=300
)

plt.show()

print("Plot saved to results/settling_model_disagreement.png")
