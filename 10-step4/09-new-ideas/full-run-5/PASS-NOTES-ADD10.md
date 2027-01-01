# Pass, addendum 10 

##: electron-targeted micro branch
The words: "the flow is for the electrons... ".

Output file: ELECTRON-.json

### Baseline: Standard Model ν–e elastic scattering
- **Rate.** Summed over pp, 7Be, pep and 8B solar neutrinos, a single electron is hit about 1.9e-34 times per second. That is roughly once per 1.7e26 years.
- **Order check against Borexino.**
  - The 7Be check gives 29 counts/day per 100 t. Borexino measured about 48.
  - The script undercounted electrons: pseudocumene has 66 electrons per molecule, and the script used 44.
  - With the right count the check gives about 44 counts/day, which agrees with the measurement.

### Bounds on new electron couplings
- **Neutrino magnetic moment.**
  - Current limits: XENONnT < 6.4e-12 μB, Borexino < 2.8e-11, GEMMA < 2.9e-11, red giants < 1.2e-12.
  - At the XENONnT bound, magnetic scattering is about 0.96× the weak rate at 1 keV recoil and 0.09× at 10 keV. So it only matters in very-low-threshold detectors.
- **Non-standard interactions (NSI).** Allowed values (|ε| ≈ 0.1–1) change the rate by at most order 1.

### Coherence
- In osmium, the MSW potential is 6.8e-13 eV.
- The Stodolsky first-order torque on polarized electrons is around 1e-23 to 1e-29 m/s² (model dependent).
- The best torsion balances reach about 1e-15 m/s². This effect is 8 or more orders of magnitude below that.

### Real levers in the settings

| Lever | Effect |
|---|---|
| Reactor on/off | ×150 in flux |
| Dense osmium capsule | ×16 per volume, ×1 per electron |
| keV threshold | opens the magnetic-moment channel |
| Polarized iron | up to about 8% asymmetry; reversing polarity flips its sign |
| Orbit (perihelion) | ×1.067 |
| Resonance | none below the Glashow resonance at 6.3 PeV |
| Anti-phase | lowers noise only |

### Settings search
- 7,290 setting combinations were searched.
- Global 5σ threshold: local z = 6.50.
- Survivors: 0, on simulated data with no added coupling.

### "Switch on when wanted" control path
The path is:
1. A dense, magnetized target.
2. The lowest available detection threshold.
3. Switch the source on and off: reactor on/off, or polarity flip.
4. Read out with a lock-in.
5. Compare on against off, with the trials-factor correction.

This path switches the known Standard Model rate. Any new electron coupling would appear as an on/off difference larger than the Standard Model predicts.
