import numpy as np
from physics import sigma_r_minus_1, omega_kepler, sound_speed
def gas_scale_height(r_m,p,T_K=None):
    T=p.T_K if T_K is None else T_K
    return sound_speed(T,p)/omega_kepler(r_m,p)
def gas_midplane_density(r_m,p,T_K=None):
    H=gas_scale_height(r_m,p,T_K)
    return sigma_r_minus_1(r_m,p)/(np.sqrt(2*np.pi)*H)
def gas_density(r_m,z_m,p,T_K=None):
    H=gas_scale_height(r_m,p,T_K)
    rho0=gas_midplane_density(r_m,p,T_K)
    return rho0*np.exp(-0.5*(np.asarray(z_m,dtype=float)/H)**2)
def radial_structure(r_pc,p,T_K=None):
    r_pc=np.asarray(r_pc,dtype=float); r=r_pc*p.pc
    return {"radius_pc":r_pc,"sigma_g_kg_m2":sigma_r_minus_1(r,p),
            "omega_s-1":omega_kepler(r,p),"scale_height_m":gas_scale_height(r,p,T_K),
            "midplane_density_kg_m3":gas_midplane_density(r,p,T_K)}

