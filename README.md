# Sgr A* Blanet Model — Phase 1 Validation

This phase reproduces numerical anchors from Sections 4.1–4.5 of the base manuscript. It is a validation baseline, not yet a grain-growth or blanet
formation simulation.

## Run

```bash
python -m pip install numpy pytest
python validation.py
pytest -q
```

## Important manuscript interpretation notes

1. Section 4.5 states Sigma proportional to r^-1. Normalizing this profile
   against the total disk mass gives Sigma=M_CND/[2*pi*r*(r_out-r_in)].
2. The rendered Equation (12) appears to show an additional factor r_in/r.
   That factor would instead make Sigma proportional to r^-2 and would not reproduce the reported Q at 7 pc. The implementation therefore follows the stated r^-1 profile and reported Q values, and explicitly calculates the alternative as a diagnostic.
3. The paper reports r_sub=2.68 AU but does not independently specify L_UV
   in the supplied text. The code labels the UV luminosity as inferred from the reported radius, rather than presenting it as an observed input.
4. The RATD conclusion is not independently recalculated in this phase.
   Eddington ratio is reproduced, but a full RATD calculation requires additional radiation-field, grain, gas-damping, and tensile-strength assumptions.
5. The timescale scenarios are not coded yet. They require
   separate isolated, continuously replenished, and episodically replenished models rather than a single Boolean test.

## Files

- parameters.py — manuscript baseline values and constants
- physics.py — equations from Sections 4.1–4.5
- validation.py — numerical comparison against manuscript values
- test_validation.py — regression tests
