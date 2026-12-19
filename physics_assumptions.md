# Physics Assumptions and Validation

## 1. Disk structure

- The CND is modeled using a central-mass-dominated
  Keplerian approximation.
- Gas surface density follows the adopted radial profile.
- Gas temperature is initially held constant.

## 2. Dust-gas coupling

- The Stokes number is calculated using the Epstein
  drag expression:

  St = pi * rho_grain * grain_size / (2 * Sigma_g)

- Epstein applicability is checked using an approximate
  mean-free-path criterion.

## 3. Dust settling

Two settling prescriptions are compared:

- Original equilibrium settling prescription.
- Youdin and Lithwick (2007) alternative prescription.

Their differences are quantified across the modeled
radial range, grain sizes, and turbulence parameters.

## 4. Dust vertical distribution

- Dust is approximated as vertically Gaussian.
- Dust scale height is used to estimate midplane density.
- Dust-to-gas surface-density ratio is initially
  prescribed rather than evolved dynamically.

## 5. Limitations

- The CND is not modeled with full hydrodynamics.
- Grain growth and fragmentation are not yet dynamically
  evolved.
- Radial dust drift is not yet modeled.
- The turbulence parameter is prescribed.
- The settling equilibrium prescriptions require
  validation under the CND conditions.
- Large Stokes numbers may require careful treatment
  of particle dynamics and assumptions.

## 6. Research objective

Investigate whether dust growth, vertical settling,
and gravitational instability could occur under
plausible circumnuclear disk conditions around
Sagittarius A*.