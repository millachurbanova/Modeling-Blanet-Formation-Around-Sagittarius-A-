import physics
import dust_settling
import math

radius = 3.0
grain_size = 1e-2
grain_density = 1000
alpha = 1e-3

surface_density = physics.calculate_radial_surface_density(radius)

stokes_number = dust_settling.calculate_stokes_number(
    radius, grain_size, grain_density
)

expected_stokes = (
    math.pi * grain_density * grain_size
    / (2 * surface_density)
)

dust_scale_height = dust_settling.calculate_dust_scale_height(
    radius, stokes_number, alpha
)

gas_scale_height = (
    physics.calculate_isothermal_sound_speed()
    / physics.calculate_orbital_frequency(radius)
)

height_ratio = dust_scale_height / gas_scale_height

expected_height_ratio = math.sqrt(
    alpha / (alpha + expected_stokes)
)

print("Surface density:", surface_density)
print("Stokes number:", stokes_number)
print("Expected Stokes number:", expected_stokes)
print("Dust/Gas scale height:", height_ratio)
print("Expected height ratio:", expected_height_ratio)

assert math.isclose(stokes_number, expected_stokes)
assert math.isclose(height_ratio, expected_height_ratio)

print("Model consistency checks passed.")