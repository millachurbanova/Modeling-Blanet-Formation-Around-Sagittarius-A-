import csv
import matplotlib.pyplot as plt
import os
import pandas as pd

def plot_toomre_q():

    radii = []
    q_values = []

    with open("results/parameter_results.csv", "r") as file:

        reader = csv.DictReader(file)

        for row in reader:
            radii.append(float(row["radius_pc"]))
            q_values.append(float(row["toomre_q"]))

    plt.figure(figsize=(8, 5))

    plt.plot(radii, q_values, label="Toomre Q")

    plt.axhline(
        y=1,
        linestyle="--",
        label="Q = 1 threshold"
    )

    plt.xlabel("Radius (pc)")
    plt.ylabel("Toomre Q")
    plt.title("Toomre Q Across the Circumnuclear Disk")

    plt.legend()
    plt.grid(True)

    plt.tight_layout()

    plt.savefig("results/toomre_q_vs_radius.png", dpi=300)

    plt.show()

def load_radial_fragmentation_results():

    data=[]

    with open("results/radial_fragmentation_analysis.csv", "r") as file:

        reader = csv.DictReader(file)

        for row in reader:
            data.append(row)

    return data

def plot_radial_results():

    data = load_radial_fragmentation_results()

    os.makedirs("results", exist_ok=True)

    radii = sorted(set(float(row["radius_pc"]) for row in data))
    beta_values = sorted(set(float(row["beta"]) for row in data))

    q_values = []

    for radius in radii:

         matching_row = next(
            row for row in data
            if float(row["radius_pc"]) == radius
        )

         q_values.append(float(matching_row["toomre_q"]))

    
    # Plot Q
    plt.figure(figsize=(9, 6))

    plt.plot(radii, q_values, label="Toomre Q")

    plt.axhline(
        y=1,
        linestyle="--",
        label="Q = 1"
    )

    plt.xlabel("Radius (pc)")
    plt.ylabel("Toomre Q")
    plt.title("Toomre Q Across the Sgr A* CND")

    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig("results/radial_q_profile.png", dpi=300)

    plt.show()

    # Plot cooling time for each beta
    plt.figure(figsize=(9, 6))

    for beta in beta_values:

        beta_rows = [
            row for row in data
            if float(row["beta"]) == beta
        ]

        beta_rows.sort(key=lambda row: float(row["radius_pc"]))

        beta_radii = [
            float(row["radius_pc"])
            for row in beta_rows
        ]

        cooling_times_years = [
            float(row["cooling_time_seconds"]) / (365.25 * 24 * 3600)
            for row in beta_rows
        ]

        plt.plot(
            beta_radii,
            cooling_times_years,
            label=f"Beta = {beta:g}"
        )

    plt.xlabel("Radius (pc)")
    plt.ylabel("Cooling Time (years)")
    plt.title("Parameterized Cooling Time Across the Sgr A* CND")

    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig("results/radial_cooling_time.png", dpi=300)

    plt.show()

def plot_stokes_radial_profile():

    df = pd.read_csv("results/stokes_radial_analysis.csv")

    plt.figure(figsize=(10, 6))

    for grain_size in sorted(df["Grain_Size_m"].unique()):

        subset = df[df["Grain_Size_m"] == grain_size]

        plt.plot(
            subset["Radius_pc"],
            subset["Stokes_Number"],
            label=f"{grain_size} m"
        )

    plt.yscale("log")

    plt.xlabel("Radius (pc)")
    plt.ylabel("Stokes Number")
    plt.title("Stokes Number Across the CND")
    plt.legend(title="Grain Size")
    plt.grid(True)

    plt.tight_layout()

    plt.savefig("results/stokes_radial_profile.png", dpi=300)

    plt.show()

def plot_dust_settling_analysis():

    import pandas as pd
    import matplotlib.pyplot as plt

    df = pd.read_csv("results/dust_settling_analysis.csv")

    grain_sizes = sorted(df["Grain_Size_m"].unique())
    alpha_values = sorted(df["Alpha"].unique())

    fig, axes = plt.subplots(
        len(alpha_values), 1, figsize=(10, 12)
    )

    for i, alpha in enumerate(alpha_values):

        for grain_size in grain_sizes:

            subset = df[
                (df["Alpha"] == alpha)
                & (df["Grain_Size_m"] == grain_size)
            ]

            axes[i].plot(
                subset["Radius_pc"],
                subset["Dust_Gas_Height_Ratio"],
                label=f"{grain_size} m"
            )

        axes[i].set_title(f"Turbulence Parameter α = {alpha}")
        axes[i].set_xlabel("Radius (pc)")
        axes[i].set_ylabel("Dust/Gas Height Ratio")
        axes[i].set_yscale("log")
        axes[i].legend(title="Grain Size")
        axes[i].grid(True)

    plt.tight_layout()

    plt.savefig("results/dust_settling_profiles.png", dpi=300)

    plt.show()


if __name__ == "__main__":
    plot_toomre_q()
    plot_radial_results()
    plot_stokes_radial_profile()
    plot_dust_settling_analysis()


