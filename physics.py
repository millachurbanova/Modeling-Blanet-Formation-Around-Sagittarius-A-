import parameters
import math

# Physical constants
G = 6.67430e-11  # m^3 kg^-1 s^-2
SOLAR_MASS = 1.98847e30  # kg
PARSEC = 3.085677581e16  # m
k_B = 1.380649e-23
m_H = 1.6735575e-27  # kg


def calculate_eddingtion_ratio(luminosity, black_hole_mass):
    """
    Calculate the Eddington ratio for a given luminosity and mass.

    Parameters:
    luminosity (float): The luminosity of the object in solar luminosities.
    mass (float): The mass of the object in solar masses.

    Returns:
    float: The Eddington ratio.
    """
    # Eddington luminosity formula: L_Edd = 1.26e38 * (M / M_sun) erg/s
    L_Edd = 1.26e38 * black_hole_mass  # in erg/s
    ratio = luminosity / L_Edd
    return ratio


def calculate_average_surface_density():
    # Convert parameters to SI units
    mass = parameters.CND_MASS * SOLAR_MASS
    r_inner = parameters.CND_INNER_RADIUS * PARSEC
    r_outer = parameters.CND_OUTER_RADIUS * PARSEC

    if r_outer <= r_inner:
       raise ValueError("Outer radius must be greater than inner radius.")

    # Area of the CND annulus
    area = math.pi * (r_outer**2 - r_inner**2)

    # Uniform surface density approximation
    surface_density = mass / area

    return surface_density


def calculate_orbital_frequency(radius):
    # radius is in parsecs
    r = radius * PARSEC
    mass = parameters.SAGITTARIUS_A_MASS * SOLAR_MASS

    omega = math.sqrt(G * mass / r**3)

    return omega


def calculate_orbital_period(radius):
    omega = calculate_orbital_frequency(radius)

    period = 2 * math.pi / omega

    return period

def calculate_gamma(cp, cv):
    gamma = cp / cv
    return gamma


def calculate_sound_speed(gamma, mean_molecular_weight=2.33):
    # Assumes ideal molecular gas

    temperature = parameters.GAS_TEMPERATURE

    sound_speed = math.sqrt(gamma * k_B * temperature / (mean_molecular_weight * m_H))
    return sound_speed

def calculate_isothermal_sound_speed(mean_molecular_weight=2.33):
    temperature = parameters.GAS_TEMPERATURE

    sound_speed = math.sqrt(k_B * temperature / (mean_molecular_weight * m_H))
    return sound_speed

def calculate_toomre_q(radius):
    # Toomre Q for a Keplerian disk
    surface_density = calculate_average_surface_density()
    omega = calculate_orbital_frequency(radius)
    sound_speed = calculate_isothermal_sound_speed()

    q = (sound_speed * omega) / (math.pi * G * surface_density)

    return q

if __name__ == "__main__":
    test_radius = 3.0

    omega = calculate_orbital_frequency(test_radius)
    period = calculate_orbital_period(test_radius)

    print(f"At {test_radius} pc:")
    print(f"Orbital frequency: {omega:.4e} rad/s")
    print(f"Orbital period: {period:.2f} years")

    if __name__ == "__main__":
        test_radius = 3.0

        print("Testing physics.py")
        print("------------------")

        print("Surface density:", calculate_average_surface_density())
        print("Orbital frequency:", calculate_orbital_frequency(test_radius))
        print("Orbital period:", calculate_orbital_period(test_radius))
        print("Sound speed:", calculate_sound_speed(gamma=1.4))

def calculate_radial_surface_density(radius):

    r_inner = parameters.CND_INNER_RADIUS * PARSEC
    r_outer = parameters.CND_OUTER_RADIUS * PARSEC
    r = radius * PARSEC
    mass = parameters.CND_MASS * SOLAR_MASS

    first = mass / (2 * math.pi * r_inner * (r_outer - r_inner))
    second = r_inner / r
    return first * second

def calculate_toomre_q(radius):
    # Toomre Q for a Keplerian disk
    surface_density = calculate_radial_surface_density(radius)
    omega = calculate_orbital_frequency(radius)
    sound_speed = calculate_sound_speed(gamma=1.4)
    mass = parameters.SAGITTARIUS_A_MASS * SOLAR_MASS
    r = radius * PARSEC
    kappa = math.sqrt((G * mass) / ((r)**3))

    q = (sound_speed * kappa) / (math.pi * G * surface_density)

    return q

def calculate_cooling_time(radius, beta):
    omega = calculate_orbital_frequency(radius)

    cooling_time = beta / omega

    return cooling_time

def check_fragmentation_conditions(radius, beta, beta_critical = 3):
    q = calculate_toomre_q(radius)

    cooling_time = calculate_cooling_time(radius, beta)
    gravitationally_unstable = q < 1
    rapid_cooling = cooling_time < beta_critical

    fragmentation_conditions_met = (gravitationally_unstable and rapid_cooling)

    return {
        "radius_pc": radius,
        "toomre_q": q,
        "beta": beta,
        "cooling_time_seconds": cooling_time,
        "gravitationally_unstable": gravitationally_unstable,
        "rapid_cooling": rapid_cooling,
        "fragmentation_conditions_met": fragmentation_conditions_met
    }

if __name__ == "__main__":

    original_temperature = parameters.GAS_TEMPERATURE

    for temperature in [75, 150, 300, 600, 1200]:

        parameters.GAS_TEMPERATURE = temperature

        print("\nTemperature:", temperature, "K")
        print("Sound speed:", calculate_isothermal_sound_speed())
        print("Q at 3 pc:", calculate_toomre_q(3.0))

    parameters.GAS_TEMPERATURE = original_temperature

    print("\nTesting cooling and fragmentation conditions")

    for beta in [1, 3, 10]:

        result = check_fragmentation_conditions(
            radius=3.0,
            beta=beta
        )

        print("\nBeta:", beta)
        print(result)