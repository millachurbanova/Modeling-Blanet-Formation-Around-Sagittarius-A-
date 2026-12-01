import numpy as np
import csv
import os

import physics
import dust_settling
import parameters


# Model assumptions
dust_to_gas_ratio = 0.01
grain_density = 1000  # kg/m^3
grain_sizes = [1e-4, 1e-3, 1e-2, 1e-1, 1.0]
alpha_values = [1e-4, 1e-3, 1e-2]

radii = np.linspace(
    parameters.CND_INNER_RADIUS,
    parameters.CND_OUTER_RADIUS,
    100
)

results = []

for radius in radii:

    gas_surface_density = physics.calculate_radial_surface_density(radius)

    gas_scale_height = (
        physics.calculate_isothermal_sound_speed()
        / physics.calculate_orbital_frequency(radius)
    )

    dust_surface_density = dust_to_gas_ratio * gas_surface_density

    for grain_size in grain_sizes:

        stokes_number = dust_settling.calculate_stokes_number(
            radius, grain_size, grain_density
        )

        for alpha in alpha_values:

            dust_scale_height = dust_settling.calculate_dust_scale_height(
                radius, stokes_number, alpha
            )

            # Gaussian vertical density approximation
            dust_midplane_density = dust_surface_density / (
                np.sqrt(2 * np.pi) * dust_scale_height
            )

            gas_midplane_density = gas_surface_density / (
                np.sqrt(2 * np.pi) * gas_scale_height
            )

            midplane_density_ratio = (
                dust_midplane_density / gas_midplane_density
            )

            results.append([
                radius,
                grain_size,
                alpha,
                dust_surface_density,
                dust_scale_height,
                dust_midplane_density,
                gas_midplane_density,
                midplane_density_ratio
            ])


# Save results
os.makedirs("results", exist_ok=True)

file_path = "results/dust_density_analysis.csv"

with open(file_path, "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Radius_pc",
        "Grain_Size_m",
        "Alpha",
        "Dust_Surface_Density_kg_m2",
        "Dust_Scale_Height_m",
        "Dust_Midplane_Density_kg_m3",
        "Gas_Midplane_Density_kg_m3",
        "Midplane_Density_Ratio"
    ])

    writer.writerows(results)


print("Dust density analysis complete.")
print("Saved to:", file_path)
print("Number of data points:", len(results))