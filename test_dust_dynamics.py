import numpy as np,pytest
from parameters import Parameters
from disk_structure import gas_scale_height,gas_midplane_density,gas_density
from dust_dynamics import is_epstein_regime,stopping_time_epstein,stokes_number
def test_gas_structure_positive():
    p=Parameters(); r=3*p.pc
    assert gas_scale_height(r,p)>0 and gas_midplane_density(r,p)>0
    assert np.isclose(gas_density(r,0,p),gas_midplane_density(r,p))
def test_density_decreases_with_height():
    p=Parameters(); r=3*p.pc; H=gas_scale_height(r,p)
    assert gas_density(r,H,p)<gas_density(r,0,p)
def test_small_grain_epstein_coupling():
    p=Parameters(); r=3*p.pc; a=1e-6
    assert is_epstein_regime(a,r,0,p)
    ts=stopping_time_epstein(a,1000.,r,0,p)
    assert ts>0 and stokes_number(ts,r,p)>0
def test_epstein_rejects_large_particle():
    p=Parameters()
    with pytest.raises(ValueError): stopping_time_epstein(10.,1000.,3*p.pc,0,p)
