import numpy as np
import csv
import os
import math

import physics
import parameters


# Grain properties
grain_sizes = [1e-4, 1e-3, 1e-2, 1e-1, 1.0]  # m
grain_density = 1000  # kg/m^3

# Molecular properties
mean_molecular_weight = 2.3
hydrogen_mass = 1.6735575e-27  # kg
molecular_cross_section = 2e-19  # m^2

# Radial range
radii = np.linspace(
    parameters.CND_INNER_RADIUS,
    parameters.CND_OUTER_RADIUS,
    100
)

results = []

for radius in radii:

    surface_density = physics.calculate_radial_surface_density(radius)

    sound_speed = physics.calculate_isothermal_sound_speed()

    omega = physics.calculate_orbital_frequency(radius)

    gas_scale_height = sound_speed / omega

    gas_density = surface_density / (
        math.sqrt(2 * math.pi) * gas_scale_height
    )

    mean_free_path = (
        mean_molecular_weight * hydrogen_mass
    ) / (gas_density * molecular_cross_section)

    epstein_limit = (9 / 4) * mean_free_path

    for grain_size in grain_sizes:

        stokes_number = (
            math.sqrt(2 * math.pi)
            * grain_density
            * grain_size
            / surface_density
        )

        is_epstein = grain_size < epstein_limit

        results.append([
            radius,
            grain_size,
            surface_density,
            gas_density,
            mean_free_path,
            epstein_limit,
            stokes_number,
            is_epstein
        ])


# Save data
os.makedirs("results", exist_ok=True)

file_path = os.path.join(
    "results", "stokes_radial_analysis.csv"
)

with open(file_path, "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Radius_pc",
        "Grain_Size_m",
        "Surface_Density_kg_m2",
        "Gas_Density_kg_m3",
        "Mean_Free_Path_m",
        "Epstein_Limit_m",
        "Stokes_Number",
        "Epstein_Applicable"
    ])

    writer.writerows(results)


print("Stokes radial analysis complete.")
print("Saved to:", file_path)
print("Number of data points:", len(results))