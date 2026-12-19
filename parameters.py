
from dataclasses import dataclass

@dataclass(frozen=True)
class Parameters:
    # Constants
    G: float = 6.67430e-11
    c: float = 2.99792458e8
    k_B: float = 1.380649e-23
    m_H: float = 1.6735575e-27
    m_p: float = 1.67262192369e-27
    sigma_T: float = 6.6524587321e-29
    M_sun: float = 1.98847e30
    AU: float = 1.495978707e11
    pc: float = 3.085677581491367e16

    # Section 2.3 and Section 4 adopted model
    M_BH_solar: float = 4.1e6
    M_CND_solar: float = 1.0e4
    r_in_pc: float = 1.5
    r_out_pc: float = 7.0
    T_K: float = 350.0
    mu: float = 2.3

    # Section 4 present-day luminosities
    L_bol_erg_s: float = 1.0e36
    L_X_erg_s: float = 3.6e33

    # Equation (3) does not state a separately measured L_UV in the paper.
    # This value is inferred from the paper's reported r_sub = 2.68 AU.
    L_UV_inferred_erg_s: float = 1.0e36

    # Equations (1) and (3)
    T_ice_K: float = 170.0
    a_snow_micron: float = 0.1
    T_sub_K: float = 1500.0
    a_sub_micron: float = 0.05

    @property
    def M_BH(self):
        return self.M_BH_solar * self.M_sun

    @property
    def M_CND(self):
        return self.M_CND_solar * self.M_sun

    @property
    def r_in(self):
        return self.r_in_pc * self.pc

    @property
    def r_out(self):
        return self.r_out_pc * self.pc
