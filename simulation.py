import numpy as np
import csv
import os

import parameters
import physics


def run_radial_simulation(num_points=500):

    radii = np.linspace(
        parameters.CND_INNER_RADIUS,
        parameters.CND_OUTER_RADIUS,
        num_points
    )

    results = []

    for radius in radii:

        row = {
            "radius_pc": radius,
            "orbital_frequency": physics.calculate_orbital_frequency(radius),
            "orbital_period": physics.calculate_orbital_period(radius),
            "sound_speed": physics.calculate_sound_speed(gamma=1.4),
            "surface_density": physics.calculate_average_surface_density(),
            "toomre_q": physics.calculate_toomre_q(radius)
        }

        results.append(row)

    return results


def save_results(results):

    os.makedirs("results", exist_ok=True)

    filename = "results/parameter_results.csv"

    fieldnames = results[0].keys()

    with open(filename, "w", newline="") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(results)


if __name__ == "__main__":

    results = run_radial_simulation()

    print("Simulation completed!")
    print("Number of radial positions:", len(results))

    save_results(results)

    print("CSV saved!")