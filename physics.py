import math
from parameters import G, KB, MH, MSUN, PC

def sigma_g(r_pc, d):
    if not d.rin_pc <= r_pc <= d.rout_pc:
        raise ValueError('radius outside disk')
    # Sigma = A/r; integral 2 pi r Sigma dr = M
    r = r_pc * PC
    return d.gas_mass_solar * MSUN / (2*math.pi*r*(d.rout_pc-d.rin_pc)*PC)

def omega(r_pc, d):
    return math.sqrt(G*d.bh_mass_solar*MSUN/(r_pc*PC)**3)

def sound_speed(d):
    return math.sqrt(KB*d.temperature_k/(d.mu*MH))

def q_gas(r_pc, d):
    return sound_speed(d)*omega(r_pc,d)/(math.pi*G*sigma_g(r_pc,d))

def snow_pc(d):
    # Wada et al. 2021 eq. 22; X-ray luminosity in erg/s
    return 1.5*(d.lx_erg_s/1.3e41)**0.5*(d.t_ice_k/170)**(-2.8)*(d.grain_um/0.1)**(-0.5)

def q_dust(r_pc, d, radial_dispersion_m_s):
    # Wada et al. 2021 eq. 19: radial dispersion = v_d/sqrt(3)
    if radial_dispersion_m_s <= 0:
        raise ValueError('dispersion must be positive')
    return radial_dispersion_m_s*omega(r_pc,d)/(3.36*G*d.dust_to_gas*sigma_g(r_pc,d))
