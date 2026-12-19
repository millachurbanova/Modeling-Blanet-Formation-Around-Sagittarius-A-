"""Equation implementations for manuscript Sections 4.1–4.5."""
import numpy as np

def sigma_r_minus_1(r_m, p):
    """Surface density for Sigma=A/r normalized to total mass M_CND.

    M_CND = integral(2*pi*r*Sigma dr) from r_in to r_out.
    Therefore A=M_CND/[2*pi*(r_out-r_in)].
    """
    r = np.asarray(r_m, dtype=float)
    return p.M_CND / (2.0 * np.pi * r * (p.r_out - p.r_in))

def sigma_r_minus_2_literal(r_m, p):
    """Alternative literal interpretation if Eq. (12) includes (r_in/r).

    This is NOT the adopted model because it conflicts with the paper's
    stated Sigma proportional to r^-1 and reported Q profile.
    """
    r = np.asarray(r_m, dtype=float)
    return p.M_CND * p.r_in / (2.0 * np.pi * r**2 * (p.r_out - p.r_in))

def omega_kepler(r_m, p):
    r = np.asarray(r_m, dtype=float)
    return np.sqrt(p.G * p.M_BH / r**3)

def sound_speed(T_K, p):
    return np.sqrt(p.k_B * T_K / (p.mu * p.m_H))

def toomre_q(r_m, p, T_K=None, profile="r^-1"):
    T = p.T_K if T_K is None else T_K
    sigma = sigma_r_minus_1(r_m, p) if profile == "r^-1" else sigma_r_minus_2_literal(r_m, p)
    # Paper Eq. (11): Q = c_s*kappa/(pi*G*Sigma); kappa ~= Omega.
    return sound_speed(T, p) * omega_kepler(r_m, p) / (np.pi * p.G * sigma)

def snow_line_pc(p, L_X_erg_s=None):
    Lx = p.L_X_erg_s if L_X_erg_s is None else L_X_erg_s
    return 4.7 * (Lx / 1.3e42)**0.5 * (p.T_ice_K / 170.0)**(-2.8) * (p.a_snow_micron / 0.1)**(-0.5)

def sublimation_radius_pc(p, L_UV_erg_s=None):
    Luv = p.L_UV_inferred_erg_s if L_UV_erg_s is None else L_UV_erg_s
    return 1.3 * (Luv / 1.0e46)**0.5 * (p.T_sub_K / 1500.0)**(-2.8) * (p.a_sub_micron / 0.05)**(-0.5)

def eddington_luminosity_erg_s(p):
    # Manuscript Eq. (5), electron-scattering opacity.
    L_si = 4.0 * np.pi * p.G * p.M_BH * p.c * p.m_p / p.sigma_T
    return L_si * 1e7

def eddington_ratio(p):
    return p.L_bol_erg_s / eddington_luminosity_erg_s(p)

def isco_radius_rg(a):
    """Kerr ISCO radius in gravitational radii; a in [-1,1]."""
    a = float(a)
    if not -1.0 <= a <= 1.0:
        raise ValueError("Dimensionless spin a must be between -1 and +1.")
    z1 = 1 + (1-a*a)**(1/3) * ((1+a)**(1/3) + (1-a)**(1/3))
    z2 = np.sqrt(3*a*a + z1*z1)
    sign = 1.0 if a >= 0 else -1.0
    return 3 + z2 - sign*np.sqrt((3-z1)*(3+z1+2*z2))

def isco_au(a, p):
    gravitational_radius_m = p.G * p.M_BH / p.c**2
    return isco_radius_rg(a) * gravitational_radius_m / p.AU
