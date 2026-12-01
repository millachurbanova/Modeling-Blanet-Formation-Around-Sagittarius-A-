import math

import physics
import parameters


# Calculate the Stokes number
def calculate_stokes_number(radius, grain_size, grain_density):

    surface_density = physics.calculate_radial_surface_density(radius)

    stokes_number = (
        math.pi * grain_density * grain_size
        / (2 * surface_density)
    )

    return stokes_number

def calculate_dust_scale_height(radius, stokes_number, alpha):

    gas_scale_height = (
        physics.calculate_isothermal_sound_speed()
        / physics.calculate_orbital_frequency(radius)
    )

    dust_scale_height = gas_scale_height * math.sqrt(
        alpha / (alpha + stokes_number)
    )

    return dust_scale_height

def calculate_dust_scale_height_profile(radius, grain_size, grain_density, alpha):

    stokes_number = calculate_stokes_number(
        radius, grain_size, grain_density
    )

    gas_scale_height = (
        physics.calculate_isothermal_sound_speed()
        / physics.calculate_orbital_frequency(radius)
    )

    dust_scale_height = calculate_dust_scale_height(
        radius, stokes_number, alpha
    )

    return dust_scale_height

if __name__ == "__main__":

    radius = 3.0  # pc
    grain_size = 0.01  # m
    grain_density = 1000  # kg/m^3
    alpha = 1e-3

    stokes_number = calculate_stokes_number(
        radius, grain_size, grain_density
    )

    dust_scale_height = calculate_dust_scale_height(
        radius, stokes_number, alpha
    )

    gas_scale_height = (
        physics.calculate_isothermal_sound_speed()
        / physics.calculate_orbital_frequency(radius)
    )

        # Validate the Stokes number against the
    # equivalent surface-density expression
    stokes_check = (
        math.sqrt(2 * math.pi)
        * grain_density
        * grain_size
        / physics.calculate_radial_surface_density(radius)
    )
    print("Stokes number validation:", stokes_check)

    print("Radius:", radius, "pc")
    print("Stokes number:", stokes_number)
    print("Gas scale height:", gas_scale_height, "m")
    print("Dust scale height:", dust_scale_height, "m")
    print("Dust-to-gas scale-height ratio:", dust_scale_height / gas_scale_height)





