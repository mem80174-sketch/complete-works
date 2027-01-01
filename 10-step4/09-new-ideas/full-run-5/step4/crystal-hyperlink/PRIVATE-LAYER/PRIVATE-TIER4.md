# PRIVATE-TIER4 (sealed; do not publish)
Credit: the project, with the AI assistant review (project-tooling). Twin-only numbers for the Tier 4 partner licensed-lab tests, per the 2:09- additions. Code: `tier4_licensed_lab_twins.py`; results: `tier4_licensed_lab_results.json`.
Scope guard: no source strength, flux, dose, shielding or handling content, and no acquisition guidance. Counts are DETECTED counts (a Poisson budget). A licensed facility (NRC-licensed, e.g. a university reactor lab or a national lab) owns its safety case, sources and approvals. Home rig stays KCl only.

## 1. Cf-252 decay-constancy under song/heat/light lock-in (twin)
5-sigma MDE of (R_on - R_off)/R = 10/sqrt(R T): 1e2 cps detected for 1 h gives 1.7%... see JSON for the full grid (rates 10 to 1e6 cps, times 10 min to 1 week). To reach 1e-3 you need ~1e8 detected counts; 1e-4 needs ~1e10. Dead-time limits detected rate near 1e4 cps. Two channels (SF coincidence, alpha). Compare: existing bounds on other nuclides ~1e-3 to 1e-4. A positive is a systematic until it survives a dummy detector, gain/dead-time checks, and replication at a second facility.

## 2. NEUTRON-TRANSMISSION through a sealed oil tray (twin)
tau = n_H sigma_H L = 1.17 (PDMS, sigma_H 50 b assumed, 0.5 cm). Acoustic density term dT/T = tau p/(rho c^2) = 3.6e-8 at 120 dB peak (28 Pa): needs ~4e16 counts per state. The known path-length term from surface motion (10 um over 5 mm) is ~1e5 larger, so the real test is excess over the mechanical model. Honest expectation: null.

## 3. NEUTRON-INTERFEROMETRY (COW precedent) with tilt-and-subtract and test-mass swap (twin)
COW q = 55.1 rad (1.4 A, 10 cm2). Sagnac (full Earth rate) 2.3 rad in the loop normal direction; magnetic 0.016 rad per cm in 50 uT (polarized), 1.6e-4 rad for a 1% arm difference. Tilt-and-subtract fit c + q sin(alpha) + s cos(alpha) over 13 angles: 5-sigma residual-phase MDE 5.4e-3 rad at 1e6 counts/angle, 5.4e-5 rad at 1e10; injected 0.02 rad constant recovered (0.0199 +- sd in JSON). Sagnac is degenerate with gravity for tilt about one axis: use a second tilt axis or reversal plus the known latitude. Test-mass swap (1 kg, 5 cm from one arm): Newtonian phase 2.3e-7 rad; 5-sigma MDE on a composition coupling alpha relative to Newton is ~9e4 at 1e6 counts and ~50 at 1e12: far weaker than the chameleon and short-range bounds (Lemmel 2015; Li 2016; Jenke 2014; atom interferometer: Hamilton 2015). Value: method and pipeline.

## 4. CASIMIR (Tier 4; Lamoreaux-style gold sphere-plate with song/heat/cancel lock-in)
See `casimir_tier4.py` / `casimir_tier4_results.json`: PFA force at d = 200 nm for R = 100 um is ~3.4e-11 N (about 33% lower with finite conductivity in this crude correction); a 30 mV patch/contact potential gives ~1.2e-11 N (same order: the nulling-voltage sweep is mandatory); a 1 nm vibration modulates the force by ~5e-13 N (gradient 5e-4 N/m); heat beats mostly through cantilever/stage drift in d. Public files only name and cite.
