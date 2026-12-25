import unittest, math
from dataclasses import replace
from parameters import Disk, PC, MSUN
from physics import sigma_g, q_gas, q_dust, snow_pc
from simulation import radial_screen

class Tests(unittest.TestCase):
    def test_mass(self):
        d=Disk(); r=3
        mass=2*math.pi*r*PC*sigma_g(r,d)*(d.rout_pc-d.rin_pc)*PC
        self.assertAlmostEqual(mass/(d.gas_mass_solar*MSUN),1)
    def test_scaling(self):
        d=Disk()
        self.assertAlmostEqual(q_gas(2,d)/q_gas(6,d),math.sqrt(6/2))
        self.assertAlmostEqual(q_gas(3,replace(d,gas_mass_solar=2*d.gas_mass_solar))/q_gas(3,d),0.5)
        self.assertAlmostEqual(q_gas(3,replace(d,temperature_k=4*d.temperature_k))/q_gas(3,d),2)
    def test_dust(self):
        d=Disk()
        self.assertAlmostEqual(q_dust(3,d,2)/q_dust(3,d,1),2)
        self.assertAlmostEqual(q_dust(3,replace(d,dust_to_gas=0.02),1)/q_dust(3,d,1),0.5)
    def test_snow(self):
        d=Disk()
        self.assertAlmostEqual(snow_pc(replace(d,lx_erg_s=4*d.lx_erg_s))/snow_pc(d),2)
    def test_grid(self):
        rows=radial_screen(Disk(),n=5)
        self.assertEqual(len(rows),20)
        self.assertTrue(all(math.isfinite(r['q_dust']) for r in rows))
    def test_invalid(self):
        with self.assertRaises(ValueError): Disk(rin_pc=8)
        with self.assertRaises(ValueError): sigma_g(0,Disk())

if __name__=='__main__': unittest.main()
