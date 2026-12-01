import numpy as np
import csv
import os
import matplotlib.pyplot as plt

import physics
import parameters


# Generate radii across the CND
radii = np.linspace(
    parameters.CND_INNER_RADIUS,
    parameters.CND_OUTER_RADIUS,
    100
)


# Store calculated results
results = []

for radius in radii:

    surface_density = physics.calculate_radial_surface_density(radius)

    orbital_frequency = physics.calculate_orbital_frequency(radius)

    orbital_period = physics.calculate_orbital_period(radius)

    gas_toomre_q = physics.calculate_toomre_q(radius)

    results.append([
        radius,
        surface_density,
        orbital_frequency,
        orbital_period,
        gas_toomre_q
    ])


# Save results to CSV
results_folder = "results"
os.makedirs(results_folder, exist_ok=True)

file_path = os.path.join(results_folder, "baseline_profile.csv")

with open(file_path, "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Radius_pc",
        "Surface_Density_kg_m2",
        "Orbital_Frequency_s-1",
        "Orbital_Period_s",
        "Gas_Toomre_Q"
    ])

    writer.writerows(results)


# Print results
print("Baseline radial analysis complete.")
print(f"Data saved to: {file_path}")
print(f"Number of radial points: {len(results)}")

import matplotlib.pyplot as plt

# Extract columns from results
radius_values = [row[0] for row in results]
surface_density_values = [row[1] for row in results]
orbital_period_values = [row[3] / (365.25 * 24 * 3600) for row in results]
q_values = [row[4] for row in results]


# Create three graphs
fig, axes = plt.subplots(3, 1, figsize=(8, 12))

# Surface density
axes[0].plot(radius_values, surface_density_values)
axes[0].set_xlabel("Radius (pc)")
axes[0].set_ylabel("Surface Density (kg/m²)")
axes[0].set_title("CND Surface Density Profile")
axes[0].grid(True)

# Orbital period
axes[1].plot(radius_values, orbital_period_values)
axes[1].set_xlabel("Radius (pc)")
axes[1].set_ylabel("Orbital Period (years)")
axes[1].set_title("CND Orbital Period Profile")
axes[1].grid(True)

# Gas Toomre Q
axes[2].plot(radius_values, q_values)
axes[2].set_xlabel("Radius (pc)")
axes[2].set_ylabel("Gas Toomre Q")
axes[2].set_title("CND Gas Stability Profile")
axes[2].grid(True)

plt.tight_layout()

plt.savefig("results/baseline_profiles.png", dpi=300)

plt.show()
