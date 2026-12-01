import math
import physics

# Assumed molecular properties
mean_molecular_weight = 2.3
hydrogen_mass = 1.6735575e-27  # kg
molecular_cross_section = 2e-19  # m^2 (assumed)

# Test location and grain
radius = 3.0  # pc
grain_size = 0.01  # m

# Calculate gas properties
surface_density = physics.calculate_radial_surface_density(radius)

sound_speed = physics.calculate_isothermal_sound_speed()

omega = physics.calculate_orbital_frequency(radius)

gas_scale_height = sound_speed / omega

gas_density = surface_density / (
    math.sqrt(2 * math.pi) * gas_scale_height
)

# Calculate molecular mean free path
mean_free_path = (
    mean_molecular_weight * hydrogen_mass
) / (gas_density * molecular_cross_section)

# Epstein regime check (approximate criterion)
epstein_limit = (9 / 4) * mean_free_path

print("Radius:", radius, "pc")
print("Gas volume density:", gas_density, "kg/m^3")
print("Mean free path:", mean_free_path, "m")
print("Grain size:", grain_size, "m")
print("Approximate Epstein limit:", epstein_limit, "m")

if grain_size < epstein_limit:
    print("Grain is within the approximate Epstein size criterion.")
else:
    print("Grain exceeds the approximate Epstein size criterion.")