import pandas as pd

df = pd.read_csv("results/dust_settling_analysis.csv")

print("\nDUST SETTLING SUMMARY")
print("=" * 60)

for alpha in sorted(df["Alpha"].unique()):

    print(f"\nTurbulence parameter alpha = {alpha}")

    subset_alpha = df[df["Alpha"] == alpha]

    for grain_size in sorted(df["Grain_Size_m"].unique()):

        subset = subset_alpha[
            subset_alpha["Grain_Size_m"] == grain_size
        ]

        ratio_min = subset["Dust_Gas_Height_Ratio"].min()
        ratio_max = subset["Dust_Gas_Height_Ratio"].max()

        stokes_min = subset["Stokes_Number"].min()
        stokes_max = subset["Stokes_Number"].max()

        print(f"\nGrain size: {grain_size} m")
        print(f"Height ratio range: {ratio_min:.6e} to {ratio_max:.6e}")
        print(f"Stokes number range: {stokes_min:.6e} to {stokes_max:.6e}")

print("\nSummary complete.")