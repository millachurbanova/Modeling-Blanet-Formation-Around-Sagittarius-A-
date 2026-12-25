from dataclasses import dataclass

G = 6.67430e-11
KB = 1.380649e-23
MH = 1.6735575e-27
MSUN = 1.98847e30
PC = 3.085677581e16
YEAR = 31557600.0

@dataclass(frozen=True)
class Disk:
    bh_mass_solar: float = 4.1e6
    gas_mass_solar: float = 1e4
    rin_pc: float = 1.5
    rout_pc: float = 7.0
    temperature_k: float = 350.0
    mu: float = 2.3
    dust_to_gas: float = 0.01
    lx_erg_s: float = 3.6e33
    t_ice_k: float = 170.0
    grain_um: float = 0.1
    lifetime_yr: float = 1e7

    def __post_init__(self):
        from math import isfinite
        if any(not isfinite(v) or v <= 0 for v in self.__dict__.values()):
            raise ValueError('All parameters must be finite and positive')
        if self.rout_pc <= self.rin_pc:
            raise ValueError('rout must exceed rin')
