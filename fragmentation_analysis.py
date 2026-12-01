import numpy as np
import matplotlib.pyplot as plt
import csv
import os

import parameters
import physics


def run_fragmentation_analysis():

    radii = np.linspace(
        parameters.CND_INNER_RADIUS,
        parameters.CND_OUTER_RADIUS,
        500
    )

    beta_values = [1, 3, 10]

    results = []

    for radius in radii:

        q = physics.calculate_toomre_q(radius)
        omega = physics.calculate_orbital_frequency(radius)

        for beta in beta_values:

            cooling_time = physics.calculate_cooling_time(
                radius, beta
            )

            gravitationally_unstable = q <= 1
            rapid_cooling = beta <= 3

            conditions_met = (
                gravitationally_unstable and rapid_cooling
            )

            row = {
                "radius_pc": radius,
                "toomre_q": q,
                "beta": beta,
                "orbital_frequency": omega,
                "cooling_time_seconds": cooling_time,
                "gravitationally_unstable": gravitationally_unstable,
                "rapid_cooling": rapid_cooling,
                "conditions_met": conditions_met
            }

            results.append(row)

    return results


def save_results(results):

    os.makedirs("results", exist_ok=True)

    filename = "results/fragmentation_analysis.csv"

    with open(filename, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )

        writer.writeheader()
        writer.writerows(results)

    print("Results saved to", filename)


def plot_q_profile():

    radii = np.linspace(
        parameters.CND_INNER_RADIUS,
        parameters.CND_OUTER_RADIUS,
        500
    )

    q_values = [
        physics.calculate_toomre_q(radius)
        for radius in radii
    ]

    os.makedirs("results", exist_ok=True)

    plt.figure(figsize=(9, 6))

    plt.plot(radii, q_values, label="Toomre Q")

    plt.axhline(
        1,
        linestyle="--",
        label="Q = 1 threshold"
    )

    plt.xlabel("Radius (pc)")
    plt.ylabel("Toomre Q")

    plt.title("Toomre Q Across the CND")

    plt.legend()
    plt.grid(True)

    plt.savefig(
        "results/fragmentation_q_profile.png",
        dpi=300
    )

    plt.show()


if __name__ == "__main__":

    results = run_fragmentation_analysis()

    save_results(results)

    plot_q_profile()

    print("Analysis completed.")