import numpy as np
import csv
import os

import parameters
import physics


def run_radial_analysis():

    radii = np.linspace(
        parameters.CND_INNER_RADIUS,
        parameters.CND_OUTER_RADIUS,
        500
    )

    beta_values = [1, 3, 5, 10]

    results = []

    for radius in radii:

        q = physics.calculate_toomre_q(radius)

        for beta in beta_values:

            result = physics.check_fragmentation_conditions(radius,beta)

            row = {
                "radius_pc": radius,
                "toomre_q": q,
                "beta": beta,
                "cooling_time_seconds": result["cooling_time_seconds"],
                "gravitationally_unstable": result["gravitationally_unstable"],
                "rapid_cooling": result["rapid_cooling"],
                "fragmentation_conditions_met": result["fragmentation_conditions_met"]
            }

            results.append(row)

    return results


def save_results(results):

    os.makedirs("results", exist_ok=True)

    filename = "results/radial_fragmentation_analysis.csv"

    with open(filename, "w", newline="") as file:

        writer = csv.DictWriter(file, fieldnames=results[0].keys()
        )

        writer.writeheader()
        writer.writerows(results)

    print("Saved:", filename)


if __name__ == "__main__":

    results = run_radial_analysis()

    save_results(results)

    total = sum(row["fragmentation_conditions_met"] for row in results
    )

    print("Total evaluated combinations:", len(results))
    print("Combinations meeting both criteria:", total)