import numpy as np
from disk_structure import gas_density
from physics import omega_kepler,sound_speed
def mean_molecular_thermal_speed(T_K,p):
    return np.sqrt(8/np.pi)*sound_speed(T_K,p)
def mean_free_path(r_m,z_m,p,T_K=None,molecular_cross_section_m2=2e-19):
    T=p.T_K if T_K is None else T_K
    rho=gas_density(r_m,z_m,p,T)
    n=rho/(p.mu*p.m_H)
    return 1/(np.sqrt(2)*n*molecular_cross_section_m2)
def is_epstein_regime(a_m,r_m,z_m,p,T_K=None,molecular_cross_section_m2=2e-19):
    return np.asarray(a_m)<2.25*mean_free_path(r_m,z_m,p,T_K,molecular_cross_section_m2)
def stopping_time_epstein(a_m,rho_s_kg_m3,r_m,z_m,p,T_K=None,molecular_cross_section_m2=2e-19):
    if np.any(np.asarray(a_m)<=0) or rho_s_kg_m3<=0: raise ValueError("Positive grain size and density required.")
    if not np.all(is_epstein_regime(a_m,r_m,z_m,p,T_K,molecular_cross_section_m2)):
        raise ValueError("Epstein criterion fails; another drag law is required.")
    T=p.T_K if T_K is None else T_K
    rho=gas_density(r_m,z_m,p,T)
    return rho_s_kg_m3*np.asarray(a_m,dtype=float)/(rho*mean_molecular_thermal_speed(T,p))
def stokes_number(t_stop_s,r_m,p):
    return np.asarray(t_stop_s)*omega_kepler(r_m,p)
def vertical_settling_rhs(z_m,vz_m_s,t_stop_s,r_m,p):
    om=omega_kepler(r_m,p)
    return vz_m_s,-om**2*z_m-vz_m_s/t_stop_s
def integrate_vertical_settling(r_m,z0_m,vz0_m_s,a_m,rho_s_kg_m3,p,duration_s,steps=4000,T_K=None):
    if duration_s<=0 or steps<10: raise ValueError("duration_s>0 and steps>=10 required.")
    dt=duration_s/steps; t=np.linspace(0,duration_s,steps+1)
    z=np.empty(steps+1); vz=np.empty(steps+1); z[0]=z0_m; vz[0]=vz0_m_s
    def f(zz,vv):
        ts=stopping_time_epstein(a_m,rho_s_kg_m3,r_m,zz,p,T_K)
        return np.array(vertical_settling_rhs(zz,vv,ts,r_m,p),float)
    y=np.array([z0_m,vz0_m_s],float)
    for i in range(steps):
        k1=f(*y); k2=f(*(y+.5*dt*k1)); k3=f(*(y+.5*dt*k2)); k4=f(*(y+dt*k3))
        y += dt*(k1+2*k2+2*k3+k4)/6
        z[i+1],vz[i+1]=y
    return {"time_s":t,"z_m":z,"vz_m_s":vz}
