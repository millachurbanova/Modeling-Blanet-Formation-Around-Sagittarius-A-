import numpy as np
import math

import physics
import dust_settling
import parameters


# Independent reference formulas
grain_density = 1000  # kg/m^3

grain_sizes = [1e-4, 1e-3, 1e-2, 1e-1, 1.0]
alpha_values = [1e-4, 1e-3, 1e-2]

radii = np.linspace(
    parameters.CND_INNER_RADIUS,
    parameters.CND_OUTER_RADIUS,
    100
)

stokes_errors = []
height_errors = []

for radius in radii:

    sigma_g = physics.calculate_radial_surface_density(radius)

    gas_height = (
        physics.calculate_isothermal_sound_speed()
        / physics.calculate_orbital_frequency(radius)
    )

    gas_density = sigma_g / (
        math.sqrt(2 * math.pi) * gas_height
    )

    for grain_size in grain_sizes:

        # Independent reference Stokes number
        expected_stokes = (
            math.pi * grain_density * grain_size
            / (2 * sigma_g)
        )

        calculated_stokes = (
            dust_settling.calculate_stokes_number(
                radius, grain_size, grain_density
            )
        )

        stokes_errors.append(
            abs(calculated_stokes - expected_stokes)
        )

        for alpha in alpha_values:

            calculated_height = (
                dust_settling.calculate_dust_scale_height(
                    radius, calculated_stokes, alpha
                )
            )

            # Independent reference dust height
            expected_height = gas_height * math.sqrt(
                alpha / (alpha + expected_stokes)
            )

            height_errors.append(
                abs(calculated_height - expected_height)
            )


print("PHYSICS PRESCRIPTION AUDIT")
print("=========================")

print("Maximum Stokes discrepancy:",
      max(stokes_errors))

print("Maximum scale-height discrepancy:",
      max(height_errors))

print("Number of Stokes comparisons:",
      len(stokes_errors))

print("Number of scale-height comparisons:",
      len(height_errors))

print()

print("Stokes number range:")

all_stokes = []

for radius in radii:

    for grain_size in grain_sizes:

        all_stokes.append(
            dust_settling.calculate_stokes_number(
                radius, grain_size, grain_density
            )
        )

print("Minimum:", min(all_stokes))
print("Maximum:", max(all_stokes))

print()

print("Stokes numbers greater than 1:",
      sum(st > 1 for st in all_stokes))

print("Stokes numbers greater than 10:",
      sum(st > 10 for st in all_stokes))

print("Audit complete.")