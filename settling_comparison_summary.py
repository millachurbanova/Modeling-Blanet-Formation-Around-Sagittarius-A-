import pandas as pd

data = pd.read_csv("results/settling_model_comparison.csv")

# Calculate percent difference between the two models
data["Percent_Difference"] = (
    abs(data["Height_Ratio_Alternative"]
        - data["Height_Ratio_Old"])
    / data["Height_Ratio_Old"]
) * 100

print("SETTLING MODEL COMPARISON")
print("========================")

print("\nOverall difference:")
print("Mean (%):", data["Percent_Difference"].mean())
print("Median (%):", data["Percent_Difference"].median())
print("Maximum (%):", data["Percent_Difference"].max())

print("\nDifference by grain size:")

summary = data.groupby("Grain_Size_m")["Percent_Difference"].agg(
    ["mean", "median", "max"]
)

print(summary)

print("\nDifference by turbulence parameter:")

alpha_summary = data.groupby("Alpha")["Percent_Difference"].agg(
    ["mean", "median", "max"]
)

print(alpha_summary)

print("\nDifference by Stokes number regime:")

data["Stokes_Regime"] = pd.cut(
    data["Stokes_Number"],
    bins=[0, 0.1, 1, 10, float("inf")],
    labels=["St < 0.1", "0.1-1", "1-10", "St > 10"]
)

regime_summary = data.groupby(
    "Stokes_Regime", observed=True
)["Percent_Difference"].agg(
    ["mean", "median", "max", "count"]
)

print(regime_summary)

data.to_csv("results/settling_comparison_with_differences.csv",
             index=False)

print("\nComparison summary complete.")