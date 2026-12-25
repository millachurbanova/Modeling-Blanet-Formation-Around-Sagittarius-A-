from physics import sigma_g, omega, q_gas, snow_pc, q_dust

def radial_screen(d, n=201, dispersions=(0.1, 1.0, 10.0, 100.0)):
    if n < 2:
        raise ValueError('n must be >= 2')
    rows = []
    for i in range(n):
        r = d.rin_pc + (d.rout_pc-d.rin_pc)*i/(n-1)
        r = min(d.rout_pc, max(d.rin_pc, r))
        for v in dispersions:
            q = q_dust(r,d,v)
            rows.append(dict(r_pc=r, sigma_g_kg_m2=sigma_g(r,d),
                omega_s_inv=omega(r,d), q_gas=q_gas(r,d),
                sigma_d_kg_m2=d.dust_to_gas*sigma_g(r,d),
                assumed_radial_dispersion_m_s=v, q_dust=q,
                beyond_snowline=r>snow_pc(d), dust_q_below_1=q<1))
    return rows
