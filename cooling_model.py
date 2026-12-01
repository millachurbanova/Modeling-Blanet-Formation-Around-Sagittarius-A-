import physics
import parameters
import math

def calculate_scale_height(radius):

    sound_speed = physics.calculate_isothermal_sound_speed()
    omega = physics.calculate_orbital_frequency(radius)

    scale_height = sound_speed / omega

    return scale_height

def calculate_midplane_density(radius):

    surface_density = physics.calculate_radial_surface_density(radius)
    scale_height = calculate_scale_height(radius)

    density = surface_density / (2 * scale_height)

    return density

def calculate_opacity(radius):

    density = calculate_midplane_density(radius)
    temperature = parameters.GAS_TEMPERATURE

    # Convert SI units to CGS
    density_cgs = density * 1e-3
    temperature_cgs = temperature

    # Bell & Lin (1994): dust-grain regime
    kappa_0 = 0.1
    a = 0
    b = 0.5

    opacity = kappa_0 * (density_cgs ** a) * (temperature_cgs ** b)

    return opacity

def calculate_optical_depth(radius):

    opacity = calculate_opacity(radius)

    surface_density = physics.calculate_radial_surface_density(radius)

    # Convert surface density from kg/m^2 to g/cm^2
    surface_density_cgs = surface_density * 0.1

    optical_depth = opacity * surface_density_cgs / 2

    return optical_depth

def calculate_effective_optical_depth(radius):

    optical_depth = calculate_optical_depth(radius)

    effective_optical_depth = optical_depth + 1 / optical_depth

    return effective_optical_depth

def calculate_cooling_time(radius):

    gamma_ad = 7 / 5
    surface_density = physics.calculate_radial_surface_density(radius)
    sound_speed = physics.calculate_isothermal_sound_speed()
    temperature = parameters.GAS_TEMPERATURE
    effective_optical_depth = calculate_effective_optical_depth(radius)

    sigma_sb = 5.670374419e-8  # Stefan-Boltzmann constant (SI)

    cooling_time = (
        3 * gamma_ad * surface_density * sound_speed**2 * effective_optical_depth
    ) / (
        32 * (gamma_ad - 1) * sigma_sb * temperature**4
    )

    return cooling_time

def calculate_beta_cooling(radius):

    cooling_time = calculate_cooling_time(radius)
    omega = physics.calculate_orbital_frequency(radius)

    beta_cooling = cooling_time * omega

    return beta_cooling

if __name__ == "__main__":

    test_radius = 3

    print("Scale height:", calculate_scale_height(test_radius), "m")
    print("Midplane density:", calculate_midplane_density(test_radius), "kg/m^3")
    print("Opacity:", calculate_opacity(test_radius), "cm^2/g")
    print("Optical depth:", calculate_optical_depth(test_radius))
    print("Effective optical depth:", calculate_effective_optical_depth(test_radius))
    print("Cooling time:", calculate_cooling_time(test_radius), "seconds")
    print("Cooling beta:", calculate_beta_cooling(test_radius))

def debug_cooling_calculation(radius):

    print("Surface density:", physics.calculate_radial_surface_density(radius))
    print("Sound speed:", physics.calculate_isothermal_sound_speed())
    print("Temperature:", parameters.GAS_TEMPERATURE)
    print("Optical depth:", calculate_optical_depth(radius))
    print("Effective optical depth:", calculate_effective_optical_depth(radius))
    print("Scale height:", calculate_scale_height(radius))
    print("Midplane density:", calculate_midplane_density(radius))
    print("Opacity:", calculate_opacity(radius))
    print("Orbital frequency:", physics.calculate_orbital_frequency(radius))
    print("Cooling time:", calculate_cooling_time(radius))
    print("Cooling beta:", calculate_beta_cooling(radius))