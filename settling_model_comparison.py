import numpy as np
import csv
import os
import math

import physics
import dust_settling
import parameters


grain_density = 1000
grain_sizes = [1e-4, 1e-3, 1e-2, 1e-1, 1.0]
alpha_values = [1e-4, 1e-3, 1e-2]

radii = np.linspace(
    parameters.CND_INNER_RADIUS,
    parameters.CND_OUTER_RADIUS,
    100
)

results = []

for radius in radii:

    gas_height = (
        physics.calculate_isothermal_sound_speed()
        / physics.calculate_orbital_frequency(radius)
    )

    sigma_g = physics.calculate_radial_surface_density(radius)

    for grain_size in grain_sizes:

        st = dust_settling.calculate_stokes_number(
            radius, grain_size, grain_density
        )

        for alpha in alpha_values:

            # Existing prescription
            height_old = gas_height * math.sqrt(
                alpha / (alpha + st)
            )

            # Alternative prescription
            height_new = gas_height * math.sqrt(
                1 / (
                    1 + (st / alpha)
                    * ((1 + 2 * st) / (1 + st))
                )
            )

            ratio_old = height_old / gas_height
            ratio_new = height_new / gas_height

            results.append([
                radius,
                grain_size,
                alpha,
                st,
                height_old,
                height_new,
                ratio_old,
                ratio_new,
                ratio_new / ratio_old
            ])


os.makedirs("results", exist_ok=True)

file_path = "results/settling_model_comparison.csv"

with open(file_path, "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Radius_pc",
        "Grain_Size_m",
        "Alpha",
        "Stokes_Number",
        "Height_Old_m",
        "Height_Alternative_m",
        "Height_Ratio_Old",
        "Height_Ratio_Alternative",
        "Alternative_to_Old"
    ])

    writer.writerows(results)


print("Settling model comparison complete.")
print("Saved to:", file_path)
print("Number of comparisons:", len(results))