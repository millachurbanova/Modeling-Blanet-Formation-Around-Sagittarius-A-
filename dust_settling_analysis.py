import numpy as np
import csv
import os

import physics
import dust_settling
import parameters


# Model inputs
grain_sizes = [1e-4, 1e-3, 1e-2, 1e-1, 1.0]
grain_density = 1000  # kg/m^3
alpha_values = [1e-4, 1e-3, 1e-2]

radii = np.linspace(
    parameters.CND_INNER_RADIUS,
    parameters.CND_OUTER_RADIUS,
    100
)

results = []

for radius in radii:

    gas_scale_height = (
        physics.calculate_isothermal_sound_speed()
        / physics.calculate_orbital_frequency(radius)
    )

    for grain_size in grain_sizes:

        stokes_number = dust_settling.calculate_stokes_number(
            radius, grain_size, grain_density
        )

        for alpha in alpha_values:

            dust_scale_height = dust_settling.calculate_dust_scale_height(
                radius, stokes_number, alpha
            )

            ratio = dust_scale_height / gas_scale_height

            results.append([
                radius,
                grain_size,
                alpha,
                stokes_number,
                gas_scale_height,
                dust_scale_height,
                ratio
            ])


# Save results
os.makedirs("results", exist_ok=True)

file_path = "results/dust_settling_analysis.csv"

with open(file_path, "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Radius_pc",
        "Grain_Size_m",
        "Alpha",
        "Stokes_Number",
        "Gas_Scale_Height_m",
        "Dust_Scale_Height_m",
        "Dust_Gas_Height_Ratio"
    ])

    writer.writerows(results)


print("Dust settling analysis complete.")
print("Saved to:", file_path)
print("Number of data points:", len(results))