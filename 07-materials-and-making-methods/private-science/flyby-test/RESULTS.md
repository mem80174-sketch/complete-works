# Earth flyby anomaly rebuild: testing the shape/spin/magnetic/thermal/neutrino idea

PRIVATE. Prepared Dec 11, 2026 (PT) on the box. Nothing published, no one contacted. All numbers below are either quoted from a fetched source (named) or computed here (method named). Measured/published figures are given exactly as printed; computed estimates are shown to 3 significant figures.

Files in this folder: `flyby_effects.png` (chart), `effects.json` (all per-effect numbers), `fit_results.json`, `propagate_check_deg20.json`, `spin_phase_sensitivity.json`, scripts `fetch_horizons.py`, `fetch_fine.py`, `find_perigee.py`, `flyby_model.py`, `run_effects.py`, `propagate_check.py`, `spin_phase_sensitivity.py`, `analyze_fit.py`, `make_chart.py`, `make_results.py`, raw data in `horizons/`, `gravity/`, fetched papers in `sources/`.

## 1. The idea being tested (from HYPOTHESES-PRIVATE.md, Dec 10, 2026, 2:04-)

project: the flyby speed boost (and a "slingstop" slowdown) comes from Earth's shape/bulge versus the approach angle, plus spin direction, gravity, magnetic fields, hot versus cold, and maybe neutrinos or other pass-through particles; follow-up: the energy might be handed off to gravitons or gravitinos. Here each piece is turned into a physical force, its effect on the spacecraft's asymptotic speed is computed for nine real flybys, and the sizes and signs are compared with the published anomalies.

## 2. Published anomaly data (with the paper each number comes from)

Anderson et al. 2008, PRL 100, 091102 is not on arXiv, so its table was taken from papers that reproduce it (each cites Anderson et al. 2008 as the source).

| Flyby | dV_inf published (mm/s) | Perigee alt. published (km) | V_inf (km/s) | dec_in / dec_out published (deg) | Source(s) |
|---|---|---|---|---|---|
| Galileo 1990 (GLL-I) | 3.92 +/- 0.3 | 960 | 8.949 | -12.52 / -34.15 | Cahill arXiv:0804.0039 Table 1 (from Anderson 2008); alt: Acedo arXiv:1701.05735 Table 1. Other printed values: 3.92 +/- 0.03 (Anderson & Nieto arXiv:0907.2469), 4.13 +/- 0.03 (Nieto & Anderson arXiv:0910.1321), 4.48 +/- 0.3 (Adler arXiv:1112.5426 Table III), 3.92 +/- 0.08 (Laemmerzahl et al. gr-qc/0604052) |
| Galileo 1992 (GLL-II) | -4.6 +/- 1.0 (after drag correction) | 303 | 8.877 | -34.26 / -4.87 | Cahill 0804.0039 Table 1; Adler 1112.5426 gives -4.60 +/- 1.0 |
| NEAR 1998 | 13.46 +/- 0.01 | 539 | 6.851 | -20.76 / -71.96 | Cahill 0804.0039; Anderson & Nieto 0907.2469 "(13.46 +/- 0.01)"; gr-qc/0604052 gives 13.46 +/- 0.13 |
| Cassini 1999 | -2 +/- 1 (thruster-affected) | 1175 | 16.010 | -12.92 / -4.99 (see note) | Cahill 0804.0039 (dV); McCulloch arXiv:0806.4159 Table 1 gives dec -12.9, -5; Adler gives -1.02 +/- 1.0; Hoffmann & Budnik arXiv:2609.23482 Table 1 gives -0.50 |
| Rosetta 2005 | 1.80 +/- 0.03 | 1956 | 3.863 | -2.81 / -34.29 | Cahill 0804.0039; Anderson & Nieto 0907.2469 "(1.80 +/- 0.03)"; ESOC 2026: 1.82 asymptotic, perigee dV 0.67 +/- 0.02, re-estimated 0.688 +/- 0.020 (Hoffmann & Budnik 2609.23482) |
| MESSENGER 2005 | 0.02 +/- 0.01 | 2347 | 4.056 | 31.44 / -31.92 | Cahill 0804.0039; Adler 1112.5426 |
| Rosetta 2007 | 0.0 +/- 0.1 (null) | 5322 | 9.36 (Adler) / 5.064 (Acedo, see note) | not sourced (computed from Horizons: -10.81 / 18.59) | Adler 1112.5426 Table IV (citing Anderson & Campbell, private communication 2011); Acedo 1701.05735 |
| Rosetta 2009 | 0.0 +/- 0.1 (null) | 2483 | 9.38 (Adler) / 9.393 (Acedo) | not sourced (computed from Horizons: 18.49 / 24.37) | Adler 1112.5426 Table IV; Acedo 1701.05735 |
| Juno 2013 | 0 (uncertainty not sourced; ESOC table says "~0") | 559 | 10.389 (Acedo) / 10.474 (Adler) | -14.308 / 39.409 (Acedo, sign convention see note) | Acedo 1701.05735 (citing Thompson et al. 2014); Hoffmann & Budnik 2609.23482 Table 1 |

Notes on sources: (a) Cassini outgoing declination is printed as -20.7 in Cahill's reproduction but -5 in McCulloch's, and the Horizons trajectory gives -5.00, so -20.7 looks like a typo in the reproduction; -4.99 is used (it is the value that reproduces Anderson's formula sign for Cassini). (b) Acedo prints Rosetta 2007 V_inf = 5.064 km/s, but Adler prints 9.36 and Horizons gives 9.3621, so 5.064 looks like a typo. (c) Acedo and Busack (arXiv:1312.1139) give Juno's incoming declination as -14.3, and Busack also gives Galileo 1990 as +12.5 (Anderson: -12.52); they use the opposite sign convention for the incoming direction. The Anderson formula uses cos(dec), so the sign does not matter. (d) Juno's 1-sigma is not sourced; 0.1 mm/s is assumed only to weight the fits, and is marked as an assumption.

Anderson formula: dV_inf / V_inf = K (cos dec_in - cos dec_out), K = 2 w_E R_E / c = 3.099e-6 (Nieto & Anderson arXiv:0910.1321 eq. 4-5).

## 3. Trajectories (JPL Horizons API)

All nine trajectories were available in Horizons (merged reconstructed trajectories: galileo_merged, NEAR_merged, cassini_merge, rosetta_merged, MESSENGER_MERGED_2, Juno_merged). No hyperbola had to be built. Geocentric ICRF state vectors were pulled at 30 s steps for perigee +/-6.5 h, Sun and Moon at 5 min steps.

| Flyby | Perigee (TDB, JD) | Alt. Horizons (km) | Alt. published (km) | Geocentric lat (deg) | V_perigee (km/s) | V_inf Horizons (km/s) | e | dec_in / dec_out from Horizons (deg) | Eclipse in window (min) |
|---|---|---|---|---|---|---|---|---|---|
| Galileo 1990 | 2448234.35800 | 959.9 | 960 | 25.27 | 13.740 | 8.9492 | 2.4736 | -12.50 / -34.16 | 85.0 |
| Galileo 1992 | 2448965.13222 | 303.1 | 303 | -33.74 | 14.080 | 8.8774 | 2.3197 | -34.28 / -4.84 | 0.0 |
| NEAR 1998 | 2450836.80832 | 538.8 | 539 | 32.96 | 12.739 | 6.8507 | 1.8137 | -20.55 / -71.98 | 0.0 |
| Cassini 1999 | 2451408.64548 | 1174.9 | 1175 | -23.53 | 19.026 | 16.0128 | 5.8565 | -12.91 / -5.00 | 29.0 |
| Rosetta 2005 | 2453434.42382 | 1956.8 | 1956 | 20.18 | 10.517 | 3.8635 | 1.3120 | -1.98 / -34.08 | 0.0 |
| MESSENGER 2005 | 2453585.30153 | 2347.5 | 2347 | 46.92 | 10.389 | 4.0562 | 1.3597 | 32.25 / -32.73 | 0.0 |
| Rosetta 2007 | 2454418.37394 | 5316.9 | 5322 | -64.58 | 12.487 | 9.3621 | 3.5678 | -10.81 / 18.59 | 0.0 |
| Rosetta 2009 | 2455148.82415 | 2480.9 | 2483 | -8.12 | 13.340 | 9.3791 | 2.9550 | 18.49 / 24.37 | 0.0 |
| Juno 2013 | 2456575.30732 | 561.1 | 559 | -34.22 | 14.931 | 10.3892 | 2.8772 | 14.17 / 39.48 | 19.5 |

Horizons altitudes, V_inf and declinations agree with the published values to within about 1 km and about 1 deg (Rosetta 2005 dec_in -1.98 vs -2.81 and MESSENGER 32.25 vs 31.44 differ by under 1 deg because Horizons-based values are osculating at perigee).

### 3a. Rebuild check: does my conventional force model reproduce the JPL trajectory?

Starting from the Horizons state at perigee -6 h, I propagated with: point-mass Earth + EGM2008 degree/order 20 in a precessing, rotating Earth frame + Moon + Sun + sunlight pressure with eclipse + drag (estimate), then compared with Horizons at perigee +6 h (and the reverse, from +6 h back to -6 h). Point-mass alone misses by 35-292 km. The difference in osculating V_inf (Horizons minus my model) is the energy that the JPL reconstruction has and my conventional physics does not:

| Flyby | Position miss at +6 h (km) | V_inf residual forward (mm/s) | V_inf residual backward (mm/s) | Published anomaly (mm/s) |
|---|---|---|---|---|
| Galileo 1990 | 0.166 | -0.586 | +0.582 | +3.92 |
| Galileo 1992 | 0.261 | -3.363 | +3.366 | -4.6 |
| NEAR 1998 | 0.328 | +13.389 | -13.391 | +13.46 |
| Cassini 1999 | 0.255 | -6.076 | +6.079 | -2 |
| Rosetta 2005 | 0.085 | +0.697 | -0.699 | +1.8 |
| MESSENGER 2005 | 0.018 | +0.329 | -0.328 | +0.02 |
| Rosetta 2007 | 0.021 | +0.178 | -0.178 | +0 |
| Rosetta 2009 | 0.032 | +0.540 | -0.540 | +0 |
| Juno 2013 | 0.037 | +0.608 | -0.610 | +0 |

Reading: for NEAR the Horizons trajectory carries +13.389 mm/s of energy that ordinary physics in my model does not produce, matching the published 13.46 +/- 0.01 mm/s to within 0.07 mm/s (about 0.5%). So the NEAR boost is visible in the public reconstruction and is not produced by gravity field, Moon, Sun, drag or sunlight. For the null flybys (MESSENGER, Rosetta 2007/2009, Juno) the residual is 0.18-0.61 mm/s, which sets the noise floor of this simple rebuild (my estimated spacecraft areas, mean atmosphere, no nutation). Galileo 1990 (-0.586) does not show its +3.92 in the Horizons file and Cassini shows -6.08; I cannot tell from the public file how each reconstruction handled the anomaly or thruster events (can't decide). Rosetta 2005 shows +0.697.

## 4. Effect sizes, per flyby (asymptotic speed change, mm/s)

Method (first-order perturbation along the Horizons trajectory, window perigee +/-6 h): for gravity, only the time-varying part of a potential can change the asymptotic energy, so dV_inf = -(1/V_inf) * integral of dU/dt at fixed position. For the rotating Earth field this is (w_E / V_inf) * integral of dU/d(longitude) dt. For non-gravitational forces dV_inf = (1/V_inf) * integral of a.v dt. Positive = speeds the craft up; negative = slows it ("slingstop").

| Effect | Galileo 1990 | Galileo 1992 | NEAR 1998 | Cassini 1999 | Rosetta 2005 | MESSENGER 2005 | Rosetta 2007 | Rosetta 2009 | Juno 2013 |
|---|---|---|---|---|---|---|---|---|---|
| **Published anomaly** | **+3.92** | **-4.6** | **+13.46** | **-2** | **+1.8** | **+0.02** | **+0** | **+0** | **+0** |
| J2 (zonal bulge, static) | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) |
| Zonals 2-50 (static) | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) |
| Deg-2 tesseral (triaxial bulge x spin) | +0.553 | -1.11 | -3.63 | -0.292 | -2.06 | -2.27 | -0.545 | +0.514 | -0.673 |
| Geopotential 2-20 x spin | +0.727 | -0.812 | -6 | -0.257 | -1.04 | -3.91 | -0.223 | +1.34 | -0.147 |
| Geopotential 2-50 x spin | +0.722 | -0.801 | -5.97 | -0.257 | -1.04 | -3.91 | -0.223 | +1.34 | -0.137 |
| Geopotential 2-60 x spin | +0.722 | -0.799 | -5.96 | -0.257 | -1.04 | -3.91 | -0.223 | +1.34 | -0.137 |
| Lense-Thirring frame dragging | 0 (no work) | 0 (no work) | 0 (no work) | 0 (no work) | 0 (no work) | 0 (no work) | 0 (no work) | 0 (no work) | 0 (no work) |
| GR Schwarzschild (static) | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) |
| Moon third-body | -6.97 | +22.4 | -3.55 | +9.9 | -2.58 | +5.73 | +8.53 | +15.1 | +32.7 |
| Sun third-body | +0.208 | +0.578 | +0.491 | -0.679 | +0.222 | +0.271 | +0.372 | +0.618 | -0.77 |
| Solid Earth tides (k2) | -3.70e-07 | -5.76e-05 | -1.96e-04 | -1.88e-05 | -2.09e-06 | +2.65e-04 | +1.97e-05 | +3.00e-05 | +1.77e-05 |
| Ocean tides (10 m bound, Moon-aligned) | -1.76e-04 | -0.00169 | -0.00782 | -9.14e-04 | +6.65e-04 | +0.0114 | +9.12e-04 | +0.00116 | +5.69e-04 |
| Ocean tides (10 m, co-rotating extreme) | +0.0871 | -0.0189 | -0.203 | -0.0252 | +0.024 | +0.321 | +0.0207 | -0.0116 | +0.0085 |
| Atmospheric drag (estimate) | -0.00216 | -6.24 | -0.111 | -6.00e-04 | -3.49e-04 | -2.90e-05 | -7.16e-10 | -2.94e-05 | -0.268 |
| SRP (shadow part only) | +0.201 | 0 (exact) | 0 (exact) | -0.0416 | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) | -0.131 |
| Earth albedo pressure | +0.00349 | +0.00239 | +0.0065 | -0.0011 | +0.0203 | -0.00482 | +0.00809 | +0.0071 | -0.00767 |
| Earth IR pressure | +1.59e-07 | -1.12e-07 | -6.19e-07 | -4.23e-08 | -5.93e-07 | +1.58e-07 | -6.07e-07 | -6.14e-08 | +4.41e-07 |
| Spacecraft thermal re-emission (hot/cold) bound | <= 0.013 | <= 0.016 | <= 0.045 | <= 0.00425 | <= 0.125 | <= 0.0343 | <= 0.0322 | <= 0.0446 | <= 0.0364 |
| Lorentz force (10 V typical) | +2.00e-09 | -1.11e-09 | -5.57e-09 | -2.58e-10 | +2.23e-09 | -1.25e-11 | -1.00e-09 | +2.13e-09 | +3.14e-09 |
| Lorentz force (1 kV charging bound) | +2.00e-07 | -1.11e-07 | -5.57e-07 | -2.58e-08 | +2.23e-07 | -1.25e-09 | -1.00e-07 | +2.13e-07 | +3.14e-07 |
| Solar neutrino push (overestimate) | -6.34e-19 | -3.53e-19 | -3.47e-19 | +5.88e-19 | -4.77e-19 | +3.56e-19 | -6.03e-19 | -3.75e-19 | +4.76e-19 |
| Atmospheric neutrino push (bound) | +9.68e-23 | +9.73e-23 | +1.02e-22 | +9.35e-23 | +1.22e-22 | +1.19e-22 | +9.38e-23 | +9.54e-23 | +9.56e-23 |
| Geoneutrino push (bound) | +1.21e-27 | -8.46e-28 | -2.01e-27 | -4.51e-28 | -1.09e-27 | +7.63e-28 | -1.12e-27 | -1.13e-28 | +8.91e-28 |
| Graviton/gravitino handoff (SN1987A bound) | +2.66e-23 | +1.48e-23 | +3.39e-23 | +1.75e-23 | +8.87e-23 | +2.33e-23 | +1.04e-22 | +6.43e-23 | +7.47e-23 |
| Graviton/gravitino handoff (solar-column bound) | +4.79e-14 | +2.66e-14 | +2.62e-14 | +4.44e-14 | +3.90e-14 | +2.69e-14 | +4.55e-14 | +2.83e-14 | +3.60e-14 |

Context numbers (not asymptotic): largest swing of along-track energy inside the window, in mm/s equivalent: static J2 bulge 749-3,720 (it bends the path strongly but returns all the energy); Moon 67.4-571; Sun 66.6-285; GR Schwarzschild 0.017-0.040; Lense-Thirring integral of |a| dt 1.7e-4 to 5.0e-4 mm/s. The ocean-tide model (Moon-aligned, 10 m bound) reproduces Acedo's NEAR value: mine -0.00782 mm/s vs the 0.0078 mm/s magnitude (arXiv:1611.08142). The rotating geopotential reproduces Acedo's tesseral energy transfer for NEAR: mine -5.967 mm/s (EGM2008 to degree 50) vs the -5.953 mm/s (EGM96 to degree 360), arXiv:1611.08142 Table 1; my Rosetta 2005 albedo needs a factor 88.9 to reach 1.80 mm/s, consistent with ESOC's "~80 times larger" (Hoffmann & Budnik arXiv:2609.23482).

### Inputs and labels for each effect

- Static bulge J2, all zonals, GR Schwarzschild: exactly 0 asymptotic change (static, axially symmetric potentials conserve energy). Shown to make the point that the bulge by itself, at any approach angle, cannot give a net boost.
- Triaxial bulge x spin, geopotential x spin: EGM2008 fully normalized coefficients to degree 60 from ICGEM (downloaded), Earth orientation by IAU 1976 precession + GMST, UT1 = TDB - 64 s (estimate), nutation and polar motion ignored (estimate). Degree 20, 50, 60 agree to 0.01 mm/s (converged).
- Lense-Thirring: IERS-type formula with Earth spin angular momentum per mass 9.8e8 m^2/s; the force is perpendicular to the velocity in the geocentric frame, so it does no work (numerically 1e-20 mm/s, i.e. zero).
- Moon, Sun: tidal (third-body) potential with Horizons ephemerides; the time-varying part over the +/-6 h window. These depend on the window length because the Moon's pull keeps acting far from Earth; they are fully modeled by navigators to ephemeris accuracy.
- Solid tides: k2 = 0.30 (estimate, nominal Love number), elastic, aligned with Moon and Sun. Ocean tides: Acedo's model, 10 m tide height upper bound (arXiv:1611.08142), plus an extreme version where that bulge is frozen to the rotating Earth (estimate, deliberately too large).
- Drag: estimate (Vallado exponential atmosphere table, mean solar activity; can be several times higher at solar maximum), Cd = 2.2 (estimate), atmosphere co-rotating.
- Sunlight pressure: 4.56e-6 N/m^2 at 1 AU, Cr = 1.3 (estimate), cylindrical Earth shadow; only the part caused by eclipse is listed (the rest is a steady cruise force).
- Earth albedo and IR: Bond albedo 0.29 and outgoing longwave 240 W/m^2 (standard CERES EBAF global means, Loeb et al. 2018, J. Climate 31, 895; values not downloaded, cited), Lambert-sphere phase law, force radial from Earth. Spacecraft hot/cold recoil: upper bound = 2/3 of the absorbed Earth light and IR pushed along-track the whole time, sign unknown (estimate).
- Magnetic Lorentz force: IGRF-13 dipole (g10, g11, h11 from NOAA NGDC, downloaded) for each epoch, co-rotating plasma, spacecraft charge q = 4 pi eps0 R V with R = sqrt(area/pi); V = 10 V (typical, estimate) and 1 kV (severe charging bound, estimate).
- Neutrinos (all deliberate overestimates: every interacting neutrino gives all its momentum to the craft, and the cross section is the high-energy value sigma/E = 0.677e-38 cm^2/GeV per nucleon (Formaggio & Zeller arXiv:1305.7513) pushed down to MeV energies, which overstates real MeV cross sections by about 1000x or more). Solar: Borexino pp flux (6.1 +/- 0.5 +0.3 -0.5)e10 cm^-2 s^-1 and 7Be (4.99 +/- 0.11 +0.06 -0.08)e9 (arXiv:1707.09279), mean pp energy 0.265 MeV (estimate), small 8B term (estimate); energy flux about 33.2 W/m^2. Atmospheric: about 1 cm^-2 s^-1 at about 1 GeV (estimate, order of magnitude). Geoneutrinos: about 5.3e6 cm^-2 s^-1 at the surface (Borexino arXiv:1909.02257 reference U + Th fluxes 2.8e6 + 2.5e6), 2 MeV (estimate).
- Graviton/gravitino handoff (hypothetical): upper bound assuming all energy that neutrinos could lose to a hidden channel while crossing the craft is turned into a push on the craft. Bound 1 (SN1987A): the SN1987A neutrino burst arrived after 51.4 kpc with energy and timing consistent with the expected ~3e53 erg (Raffelt arXiv:hep-ph/0611350 energy-loss argument: any extra channel limited to roughly 1e19 erg/g/s), so in-flight loss is taken as at most 50% over 51.4 kpc (estimate), 3 m of craft. Bound 2 (solar matter): Borexino pp flux agrees with the solar model (5.98e10 and 6.03e10 cm^-2 s^-1, arXiv:1707.09279) to about 10%, after crossing about 1e12 g/cm^2 of solar matter (estimate), so loss per g/cm^2 is at most about 1e-13.

Spacecraft mass and area used: Galileo 1990: 2560 kg, 15 m^2 (mass: estimate (literature launch mass ~2,560 kg, not fetched); area: estimate); NEAR 1998: 730 kg, 10 m^2 (mass 730 kg and A*Cd = 2*1.5*2.75 m^2 from Acedo arXiv:1711.02875; radiation area 10 m^2 estimate); Cassini 1999: 4800 kg, 20 m^2 (mass: estimate (launch 5,712 kg minus propellant, not fetched); area: estimate (4 m HGA + body)); Rosetta 2005: 2895.21 kg, 69.62 m^2 (mass 2895.21 kg and solar array 64.62 m^2 from Hoffmann & Budnik arXiv:2609.23482 (+5 m^2 body, estimate)); MESSENGER 2005: 1090 kg, 10 m^2 (mass/area: estimate (launch ~1,107 kg; sunshade+arrays ~10 m^2), not fetched); Juno 2013: 2870 kg, 63 m^2 (mass: estimate (3,625 kg launch reduced by 2012 DSMs via rocket eq.); area ~60 m^2 arrays + body, estimate).

## 5. "Mis-model needed" (anomaly / effect size)

Mission navigation teams already model the gravity field, Moon, Sun, tides, drag, sunlight pressure and (for Rosetta) albedo. For an effect to be the hidden cause, the navigators would have had to get it wrong by this factor (1 = 100% of the effect missing; negative = the effect would have to have the opposite sign). Only the six flybys with a nonzero anomaly are listed; for the null flybys any mis-modeled effect must instead stay below about 0.1 mm/s.

| Effect | Galileo 1990 | Galileo 1992 | NEAR 1998 | Cassini 1999 | Rosetta 2005 | MESSENGER 2005 | Known accuracy of the model |
|---|---|---|---|---|---|---|---|
| Geopotential 2-50 x spin | +5.43 | +5.74 | -2.26 | +7.79 | -1.72 | -0.00511 | coefficient errors about 1e-3 of the effect (Acedo 1611.08142) |
| Deg-2 tesseral (triaxial bulge x spin) | +7.09 | +4.14 | -3.71 | +6.86 | -0.875 | -0.00881 | C22/S22 known to better than 1e-6 relative (EGM2008 sigmas) |
| Moon third-body | -0.562 | -0.205 | -3.79 | -0.202 | -0.698 | +0.00349 | lunar GM and ephemeris: much better than 1e-6 relative |
| Sun third-body | +18.9 | -7.96 | +27.4 | +2.94 | +8.12 | +0.0737 | much better than 1e-6 relative |
| Solid Earth tides (k2) | -1.06e+07 | +7.99e+04 | -6.88e+04 | +1.07e+05 | -8.62e+05 | +75.5 | k2 known to about 1% |
| Ocean tides (10 m, co-rotating extreme) | +45 | +243 | -66.3 | +79.3 | +74.9 | +0.0623 | bound is already far too large |
| Atmospheric drag (estimate) | -1.82e+03 | +0.737 | -121 | +3.33e+03 | -5.15e+03 | -689 | density uncertain by factor 2-10; drag can only slow the craft |
| SRP (shadow part only) | +19.5 | impossible (0) | impossible (0) | +48.1 | impossible (0) | impossible (0) | eclipse timing well known; Cr/area to 10-20% |
| Earth albedo pressure | +1.12e+03 | -1.93e+03 | +2.07e+03 | +1.81e+03 | +88.9 | -4.15 | factor about 2 |
| Earth IR pressure | +2.46e+07 | +4.12e+07 | -2.17e+07 | +4.72e+07 | -3.03e+06 | +1.27e+05 | factor about 2 |
| Spacecraft thermal re-emission (hot/cold) bound | +301 | -287 | +299 | -471 | +14.4 | +0.582 | bound (already maximal) |
| Lorentz force (1 kV charging bound) | +1.96e+07 | +4.15e+07 | -2.42e+07 | +7.76e+07 | +8.07e+06 | -1.6e+07 | bound (already maximal) |
| Solar neutrino push (overestimate) | -6.18e+18 | +1.3e+19 | -3.88e+19 | -3.4e+18 | -3.77e+18 | +5.62e+16 | already overestimated |
| Graviton/gravitino handoff (solar-column bound) | +8.18e+13 | -1.73e+14 | +5.14e+14 | -4.5e+13 | +4.62e+13 | +7.44e+11 | already maximal |

Static J2/zonal bulge, Schwarzschild and Lense-Thirring: impossible at any mis-modeling level, because they produce zero net energy change.

Spin phase test (is Earth's rotation angle, i.e. the spin timing, mis-modeled?): the rotating-field energy transfer changes by only Galileo 1990 -0.0018, Galileo 1992 +0.0173, NEAR 1998 +0.0938, Cassini 1999 -0.0084, Rosetta 2005 -0.0639, MESSENGER 2005 +0.0097, Rosetta 2007 -0.0017, Rosetta 2009 -0.0261, Juno 2013 -0.0630 mm/s per degree of Earth rotation angle. One second of UT1 error is 0.0042 deg, so it moves the result by at most about 0.0004 mm/s. UT1 has been known to about a millisecond since the 1990s. Spin timing is not the cause.

## 6. Fits across flybys (signs, sizes, nulls)

Single-effect fits: the best single scale factor for each effect across all nine flybys (weighted by published sigma; Juno sigma assumed 0.1). chi2 of "no effect" = 1.816e+06.

| Effect | Best scale (weighted) | chi2 weighted | Best scale (unweighted) | rms residual unweighted (mm/s) |
|---|---|---|---|---|
| J2 (zonal bulge, static) | cannot (0) | 1.816e+06 | cannot (0) | - |
| Zonals 2-50 (static) | cannot (0) | 1.816e+06 | cannot (0) | - |
| Deg-2 tesseral (triaxial bulge x spin) | -2.621 | 5.221e+05 | -1.776 | 4.020 |
| Geopotential 2-20 x spin | -1.575 | 5.382e+05 | -1.362 | 3.680 |
| Geopotential 2-50 x spin | -1.579 | 5.43e+05 | -1.366 | 3.684 |
| Geopotential 2-60 x spin | -1.579 | 5.433e+05 | -1.366 | 3.684 |
| Lense-Thirring frame dragging | cannot (0) | 1.816e+06 | cannot (0) | - |
| GR Schwarzschild (static) | cannot (0) | 1.816e+06 | cannot (0) | - |
| Moon third-body | -0.8041 | 1.428e+06 | -0.09781 | 4.774 |
| Sun third-body | +20.1 | 4.78e+05 | +2.819 | 4.791 |
| Solid Earth tides (k2) | -2.423e+04 | 1.179e+06 | -2.049e+04 | 4.437 |
| Ocean tides (10 m bound, Moon-aligned) | -551.9 | 1.237e+06 | -482.8 | 4.461 |
| Ocean tides (10 m, co-rotating extreme) | -18.84 | 1.303e+06 | -14.29 | 4.636 |
| Atmospheric drag (estimate) | -88.06 | 5.029e+05 | +0.6967 | 4.784 |
| SRP (shadow part only) | +4.087 | 1.815e+06 | +14.7 | 4.855 |
| Earth albedo pressure | +810.5 | 1.075e+06 | +192.2 | 4.716 |
| Earth IR pressure | -1.865e+07 | 2.399e+05 | -5.984e+06 | 4.422 |
| Lorentz force (1 kV charging bound) | -2.347e+07 | 6.577e+04 | -1.014e+07 | 4.302 |
| Lorentz force (10 V typical) | -2.347e+09 | 6.577e+04 | -1.014e+09 | 4.302 |
| Solar neutrino push (overestimate) | -1.7e+19 | 1.007e+06 | -3.639e+18 | 4.684 |
| Atmospheric neutrino push (bound) | +5.286e+22 | 1.079e+06 | +1.42e+22 | 4.784 |
| Geoneutrino push (bound) | -5.711e+27 | 2.62e+05 | -1.897e+27 | 4.571 |
| Graviton/gravitino handoff (SN1987A bound) | +1.712e+23 | 1.002e+06 | +1.979e+22 | 4.861 |
| Graviton/gravitino handoff (solar-column bound) | +2.227e+14 | 1.012e+06 | +3.31e+13 | 4.850 |
| Anderson formula (Horizons declinations) | +1.008 | 4451 | +0.843 | 2.033 |

Anderson formula predictions vs observed (mm/s):

| Flyby | Anderson formula, published declinations | Anderson formula, Horizons declinations | Observed |
|---|---|---|---|
| Galileo 1990 | +4.1225 | +4.1286 | +3.92 |
| Galileo 1992 | -4.6739 | -4.6807 | -4.6 |
| NEAR 1998 | +13.2779 | +13.3104 | +13.46 |
| Cassini 1999 | -1.0680 | -1.0665 | -2 |
| Rosetta 2005 | +2.0663 | +2.0494 | +1.8 |
| MESSENGER 2005 | +0.0553 | +0.0574 | +0.02 |
| Rosetta 2007 | +0.5230 | +0.9997 | +0 |
| Rosetta 2009 | +1.0990 | +1.0903 | +0 |
| Juno 2013 | +6.3215 | +6.3644 | +0 |

(Rosetta 2007 and 2009 "published declinations" column uses Acedo's quoted predictions 0.523 and 1.099 mm/s; Acedo quotes 6.3355 mm/s for Juno. Acedo's 0.523 for Rosetta 2007 used V_inf = 5.064 km/s, see note (b).)

Combination fits (free scale per effect, signs free):

- project combo: shape/bulge x spin + magnetic + albedo + IR (weighted): scales Geopotential 2-50 x spin = -0.3987, Lorentz force (1 kV charging bound) = -2.595e+07, Earth albedo pressure = +750.2, Earth IR pressure = +1.342e+07; chi2 6969 (no-effect 1.816e+06); rms 4.147 mm/s; predicted Galileo 1990 -0.73, Galileo 1992 +3.49, NEAR 1998 +13.41, Cassini 1999 -0.62, Rosetta 2005 +1.86, MESSENGER 2005 +0.09, Rosetta 2007 +0.62, Rosetta 2009 -1.55, Juno 2013 -7.94.
- project combo: shape/bulge x spin + magnetic + albedo + IR (unweighted): scales Geopotential 2-50 x spin = -1.073, Lorentz force (1 kV charging bound) = -1.152e+07, Earth albedo pressure = +545.8, Earth IR pressure = +1.089e+07; chi2 96.68 (no-effect 224.9); rms 3.278 mm/s; predicted Galileo 1990 +0.56, Galileo 1992 +2.22, NEAR 1998 +9.63, Cassini 1999 -0.49, Rosetta 2005 +3.14, MESSENGER 2005 +3.30, Rosetta 2007 -0.80, Rosetta 2009 -0.68, Juno 2013 -2.86.
- project combo with degree-2 bulge only (weighted): scales Deg-2 tesseral (triaxial bulge x spin) = -0.6257, Lorentz force (1 kV charging bound) = -2.722e+07, Earth albedo pressure = +751.2, Earth IR pressure = +1.439e+07; chi2 6420 (no-effect 1.816e+06); rms 4.181 mm/s; predicted Galileo 1990 -0.88, Galileo 1992 +3.90, NEAR 1998 +13.41, Cassini 1999 -0.55, Rosetta 2005 +1.90, MESSENGER 2005 +0.10, Rosetta 2007 +0.41, Rosetta 2009 -1.66, Juno 2013 -7.55.
- project combo with degree-2 bulge only (unweighted): scales Deg-2 tesseral (triaxial bulge x spin) = -1.196, Lorentz force (1 kV charging bound) = -1.593e+07, Earth albedo pressure = +567.2, Earth IR pressure = +1.257e+07; chi2 109.6 (no-effect 224.9); rms 3.489 mm/s; predicted Galileo 1990 +0.13, Galileo 1992 +3.04, NEAR 1998 +9.12, Cassini 1999 -0.40, Rosetta 2005 +2.94, MESSENGER 2005 +1.98, Rosetta 2007 -0.79, Rosetta 2009 -0.74, Juno 2013 -3.01.
- Seven conventional effects together (weighted): scales Geopotential 2-50 x spin = -0.579, Moon third-body = +0.2221, Sun third-body = -6.201, Atmospheric drag (estimate) = +0.2733, SRP (shadow part only) = +26.86, Earth albedo pressure = +380.9, Lorentz force (1 kV charging bound) = -2.04e+07; chi2 3602 (no-effect 1.816e+06); rms 4.383 mm/s; predicted Galileo 1990 -0.61, Galileo 1992 +3.33, NEAR 1998 +13.43, Cassini 1999 +5.55, Rosetta 2005 +1.82, MESSENGER 2005 +0.04, Rosetta 2007 +4.84, Rosetta 2009 -2.89, Juno 2013 -0.80.
- Seven conventional effects together (unweighted): scales Geopotential 2-50 x spin = -1.016, Moon third-body = +0.1308, Sun third-body = -1.26, Atmospheric drag (estimate) = +1.406, SRP (shadow part only) = +29.07, Earth albedo pressure = +166.3, Lorentz force (1 kV charging bound) = -8.375e+06; chi2 50.02 (no-effect 224.9); rms 2.358 mm/s; predicted Galileo 1990 +2.83, Galileo 1992 -4.43, NEAR 1998 +10.57, Cassini 1999 +1.24, Rosetta 2005 +1.95, MESSENGER 2005 +3.59, Rosetta 2007 +3.06, Rosetta 2009 -0.77, Juno 2013 -2.70.

For comparison the one-parameter Anderson formula reaches weighted chi2 4451 with scale +1.008 (it fits the six original flybys but predicts +6.36, +1.09 and +1.00 mm/s for the null Juno, Rosetta 2009 and Rosetta 2007).

![Effects chart](flyby_effects.png)

## 7. Plain verdict

**What the numbers support**

- Earth's shape plus spin really can change a flyby's speed by millimeters per second. The static bulge (J2, the "fat equator") cannot execute the step at any approach angle: a fixed, round-symmetric shape gives back all the energy it borrows (exactly 0 net). But the lumpy, non-symmetric parts of Earth's gravity field (the slightly oval equator, degree-2 "triaxial" terms, and the higher harmonics) rotate with the planet, and a rotating lumpy field can hand energy to a passing craft. Size found here: -5.97 to +1.34 mm/s depending on the flyby (NEAR -5.967, Galileo 1990 +0.722, Galileo 1992 -0.801, Cassini -0.257, Rosetta 2005 -1.04, MESSENGER -3.91, Rosetta 2007 -0.223, Rosetta 2009 +1.34, Juno -0.137). That is the same size as the anomalies, so the "shape versus approach angle plus spin direction" picks out the one gravity effect that is big enough. This matches Acedo (arXiv:1611.08142), who found -5.953 mm/s for NEAR.
- "Hot versus cold": for Rosetta 2005, ESA/ESOC (Hoffmann & Budnik, arXiv:2609.23482, June 2026) now propose that Earth light (albedo) warmed cold faces of Rosetta and set off outgassing, which would give a push matching the anomaly in direction and size (past outgassing kicks 0.05 to 1.9 mm/s). This is a spacecraft hot/cold effect, not an Earth force, and it applies to Rosetta specifically. It is the closest real-world match to the "hot vs cold" ingredient. My albedo number for Rosetta needs a factor 88.9 to reach the anomaly, matching ESOC's "~80 times", which is why a trigger like outgassing is needed rather than light pressure itself.
- The public JPL trajectory for NEAR carries the boost: after modeling gravity field, Moon, Sun, drag and sunlight myself, the JPL file has +13.389 mm/s more speed, matching the published 13.46 +/- 0.01. The anomaly is real in the data and is not produced by those ordinary forces.

**What the numbers contradict**

- Shape/bulge x spin as the cause of the anomaly: it is already in every navigation model (the full gravity field is always included). To make the anomaly, the navigators would have had to get it wrong by 172% to 779% and, for NEAR and Rosetta 2005, with the sign flipped (factors -2.26 and -1.72), while the field is known to about 0.1% of this effect. Its signs match the anomaly in 3 of 5 cases (Galileo 1990, Galileo 1992, Cassini) but are opposite for the two cleanest ones (NEAR, Rosetta 2005). It also gives clearly nonzero values for MESSENGER (-3.91 vs 0.02 observed) and Rosetta 2009 (+1.34 vs 0). Spin timing (UT1) errors move it by at most about 0.0004 mm/s per second of error, so a spin-phase error is not it either.
- Frame dragging (Lense-Thirring, the "spin direction" of space itself in GR): its force is always perpendicular to the motion, so it cannot change speed at all (0 exactly). The Anderson formula's K = 2 w_E R_E / c looks like a spin-and-light-speed term, but standard GR frame dragging cannot give it.
- Magnetic fields: even with a severe 1 kV spacecraft charge, the Lorentz force gives at most 5.6e-7 mm/s (NEAR), about 24 million times too small for NEAR.
- Thermal (Earth IR and albedo light pressure): Earth IR is almost perfectly symmetric (at most 6.1e-7 mm/s net); albedo pressure is 0.0011 to 0.020 mm/s; even the most generous spacecraft hot/cold recoil bound (all re-radiated heat pointed along the track all the time) is at most 0.125 mm/s for Rosetta 2005 and 0.045 for NEAR, 300 times short of NEAR's 13.46. Only a trigger mechanism like ESOC's outgassing can get there, and that is spacecraft-specific.
- Neutrinos and pass-through particles: tiny. Solar neutrinos, using a cross section deliberately overstated by about 1000x and full momentum transfer, give at most 6.3e-19 mm/s; atmospheric neutrinos 1.2e-22; geoneutrinos 2e-27. That is 19 to 28 orders of magnitude below the anomaly. Neutrinos pass through about 1e12 g/cm^2 of the Sun and arrive with the predicted flux, so they cannot give a noticeable push to a few tonnes of spacecraft.
- Graviton/gravitino handoff (hypothetical): if every bit of energy neutrinos could lose to a hidden channel while crossing the craft were turned into a push (which would itself break momentum bookkeeping), the bound is 1e-22 mm/s (SN1987A in-flight bound) or 4.8e-14 mm/s (solar-matter bound). Too small by about 14 orders of magnitude or more.
- The combination: letting shape/bulge x spin, magnetic, albedo and IR each take any scale factor (signs free), the best weighted fit needs the magnetic force about 26 million times its maximum, IR 13 million times, albedo 750 times, and it still predicts -7.94 mm/s for Juno (observed 0) and -1.55 for Rosetta 2009 (observed 0), and the wrong sign for Galileo 1990 (-0.73 vs +3.92) and Galileo 1992 (+3.49 vs -4.6). Adding Moon, Sun, drag and eclipse does not fix it. The combination does not explain the boosts, the slowdowns, or the nulls with physically allowed sizes.
- The slingstop (negative) cases: Galileo 1992 (-4.6, at 303 km, after the navigators' drag correction) and Cassini (-2, with thruster firings). My drag estimate for Galileo 1992 is -6.24 mm/s, so a 74% error in the drag correction (density is uncertain by 2-10x with solar activity) would explain all of it: the "slingstop" there is most likely ordinary air drag mis-modeling. Cassini's value is masked by thrusters (ESOC's 2026 table lists it as -0.50). the combination predicts the wrong sign for Galileo 1992.

**What can't be decided with public data**

- Why NEAR, Galileo 1990 and Rosetta 2005 got boosts while later flybys (Rosetta 2007/2009, Juno, MESSENGER) show nothing. The Anderson declination formula fits the first six (scale 1.008) but fails the nulls (Juno predicted +6.36, Rosetta 2009 +1.09, Rosetta 2007 +1.00). Spacecraft-specific causes (outgassing, thermal, antenna/tracking modeling, as ESOC suggests for Rosetta) fit the pattern "some missions yes, others no" better than any Earth-wide force, but a full test needs raw Doppler tracking and spacecraft telemetry, which are not public for most missions.
- Galileo 1990 and Cassini in the public JPL files: I can't tell how those reconstructions absorbed the anomaly or thruster events (residuals -0.586 and -6.08 mm/s).

**Bottom line**: the instinct to look at shape plus spin picks the one ordinary effect that is big enough (millimeters per second), but it is already in every navigation model, and it has the wrong sign for the two cleanest anomalies. Magnetic, Earth heat, neutrino and graviton pieces are far too small (millions to 10^28 times). "Hot versus cold" survives only as a spacecraft effect (outgassing set off by Earth light), which is ESA's current leading idea for Rosetta 2005. No combination of Earth forces reproduces the boosts, the Galileo 1992 slowdown, and the null flybys together.

## 8. Leftovers to watch (near-misses kept, with exact gaps)

1. Shape/bulge x spin sign matches: Galileo 1990 +0.7223 vs +3.92 (gap 3.1977 mm/s), Galileo 1992 -0.8008 vs -4.6 (gap 3.7992), Cassini -0.2568 vs -2 (gap 1.7432). Opposite sign: NEAR -5.9669 vs +13.46 (gap 19.4269), Rosetta 2005 -1.0445 vs +1.80 (gap 2.8445). Recheck if any reanalysis changes which flybys count, or if a higher-degree model (EGM2008 beyond degree 60) moves Juno (currently -0.1365, which changes by 0.011 mm/s from degree 20 to 50).
2. Rosetta 2005: my rebuild leaves +0.697 mm/s in the JPL file (forward) and -0.699 (backward), while ESOC's new perigee prograde dV estimate is 0.688 +/- 0.020 mm/s (gap 0.009 to 0.011). These are different quantities (an asymptotic residual vs a kick at perigee that should map to about 1.87 mm/s asymptotic), so this is probably a coincidence; recheck with a better Rosetta area/attitude model.
3. Rosetta 2005 albedo: needed factor 88.9 vs ESOC's "~80" (about 11% apart). Independent support for ESOC's scale.
4. Galileo 1992 slingstop vs drag: drag estimate -6.244 mm/s; mis-model needed +0.737 of it to give -4.6. Recheck with the actual Dec 1992 solar activity (F10.7) and a modern density model (NRLMSISE-00 / JB2008, not fetched here).
5. Juno 2013: drag estimate -0.2681 mm/s at 561 km and eclipse sunlight-pressure part -0.1308 mm/s. Juno's null therefore sits on about 0.4 mm/s of ordinary effects that had to be modeled correctly; worth remembering if anyone re-derives a small Juno anomaly.
6. Galileo 1990 eclipse part of sunlight pressure: +0.2010 mm/s (85 min in shadow); Cassini -0.04156 (29 min). Not enough, but the largest flyby-specific radiation term for Galileo 1990.
7. The Anderson formula: fits the six originals (weighted scale +1.008) but misses the nulls by +6.3644 (Juno), +1.0903 (Rosetta 2009), +0.9997 (Rosetta 2007). The NEAR fit is within 0.1496 mm/s (13.3104 vs 13.46).
8. Rebuild noise floor of this box model: 0.178 to 0.610 mm/s on the null flybys; any effect under about 0.6 mm/s is below what this simple rebuild can see in the JPL files.
9. JUICE 2024 lunar-Earth flyby: ESOC lists a possible small prograde 0.10 mm/s at closest approach (0.6 mm/s asymptotic, internal investigation). Not analyzed here; a candidate for a later run if its trajectory is in Horizons.

## 9. Caveats (honest limits)

- First-order method: effects are integrated along the JPL reconstructed trajectory; this is accurate for small forces but is not a full orbit determination from raw Doppler data. The anomalies themselves are defined by navigation teams from Doppler fits, which can differ from my energy definition.
- The JPL Horizons trajectories are reconstructions; some may already contain fitted anomaly kicks or thruster events, and I can't see how each was built.
- Spacecraft masses and areas are estimates except NEAR (Acedo) and Rosetta (ESOC). Radiation and drag numbers scale directly with area/mass, so they could be off by about 2x; that does not change any conclusion (the gaps are factors of 100 to 10^28).
- Atmosphere: mean-condition exponential table; real density at 300-600 km can be several times higher or lower depending on solar activity.
- Moon and Sun "time-varying part" depends on the +/-6 h window and is not an anomaly measure; navigators model these to far better than 1e-6.
- Earth orientation: IAU 1976 precession + GMST, nutation and polar motion ignored, UT1 approximated (all tested: spin-phase sensitivity is tiny).
- CERES albedo/IR values are standard published global means (Loeb et al. 2018), not downloaded. Atmospheric neutrino flux and mean energies are order-of-magnitude estimates. The graviton/gravitino handoff is hypothetical physics; it is bounded, not modeled.
- Anderson et al. 2008 itself (PRL) was not fetched (not on arXiv); its table was read from Cahill (arXiv:0804.0039), which reproduces it, cross-checked with McCulloch, Acedo, Adler, and Anderson & Nieto.
- Published values for the same flyby differ between papers (Galileo 1990: 3.92 +/- 0.3, 3.92 +/- 0.03, 4.13 +/- 0.03, 4.48 +/- 0.3; Cassini: -2 +/- 1, -1.02 +/- 1.0, -0.50). The fits use the Anderson 2008 values; the conclusions do not depend on the choice.

## 10. What would be needed to go further

- Raw Doppler tracking data (DSN/ESTRACK) for the flybys: mostly not public.
- Spacecraft telemetry and attitude (for outgassing/thermal tests): Rosetta data are in the ESA Planetary Science Archive (not on the allowed download list for this run).
- Solar activity indices for each flyby date and a modern density model, to tighten the Galileo 1992 and Juno drag estimates.
- New flybys with continuous tracking through perigee (or GNSS-tracked spacecraft), which is the real test of any Earth-wide force.

## 11. Sources (all fetched by script on Dec 11, 2026 unless marked)

- Cahill, "Resolving Spacecraft Earth-Flyby Anomalies with Measured Light Speed Anisotropy", https://arxiv.org/abs/0804.0039 (Table 1 reproduces Anderson et al. 2008 PRL 100, 091102)
- Anderson & Nieto, "Astrometric Solar-System Anomalies", https://arxiv.org/abs/0907.2469
- Nieto & Anderson, "Earth Flyby Anomalies", https://arxiv.org/abs/0910.1321
- McCulloch, "Modelling the flyby anomalies using a modification of inertia", https://arxiv.org/abs/0806.4159
- Adler, "Modeling the flyby anomalies with dark matter scattering: update with additional data and further predictions", https://arxiv.org/abs/1112.5426
- Acedo, "The flyby anomaly: A multivariate analysis approach", https://arxiv.org/abs/1701.05735
- Acedo, "On the effect of ocean tides and tesseral harmonics on spacecraft flybys of the Earth", https://arxiv.org/abs/1611.08142
- Acedo, "Anomalous accelerations in spacecraft flybys of the Earth", https://arxiv.org/abs/1711.02875
- Acedo, "The flyby anomaly: A case for strong gravitomagnetism?", https://arxiv.org/abs/1505.06884
- Hoffmann & Budnik (ESA/ESOC), "Rosetta Earth Flyby Anomaly Revisited: Assessing Physical Contributions through Orbital Dynamics Analysis", ISSFD 2026, https://arxiv.org/abs/2609.23482
- Laemmerzahl, Preuss & Dittus, "Is the physics within the Solar system really understood?", https://arxiv.org/abs/gr-qc/0604052
- Busack, "Expected velocity anomaly for the Earth flyby of Juno spacecraft on October 9, 2013", https://arxiv.org/abs/1312.1139
- Iorio, "A flyby anomaly for Juno? Not from standard physics", https://arxiv.org/abs/1311.4218 (fetched, context)
- Rievers & Laemmerzahl, "High precision thermal modeling of complex systems with application to the flyby and Pioneer anomaly", https://arxiv.org/abs/1104.3985 (Rosetta mass 3000 kg used there; context)
- Borexino, "Simultaneous Precision Spectroscopy of pp, 7Be, and pep Solar Neutrinos with Borexino Phase-II", https://arxiv.org/abs/1707.09279
- Borexino, "Comprehensive geoneutrino analysis with Borexino", https://arxiv.org/abs/1909.02257
- Formaggio & Zeller, "From eV to EeV: Neutrino Cross Sections Across Energy Scales", https://arxiv.org/abs/1305.7513
- Raffelt, "Astrophysical Axion Bounds" (SN1987A energy-loss criterion), https://arxiv.org/abs/hep-ph/0611350
- Gaisser & Honda, "Flux of Atmospheric Neutrinos", https://arxiv.org/abs/hep-ph/0203272 (abstract read; flux used as order-of-magnitude estimate)
- JPL Horizons API, https://ssd.jpl.nasa.gov/api/horizons.api (spacecraft -77, -93, -82, -226, -236, -61; Sun 10; Moon 301)
- EGM2008 (Pavlis et al. 2008), via ICGEM, https://icgem.gfz-potsdam.de/tom_longtime (truncated to degree 60 in gravity/EGM2008_deg60.gfc)
- IGRF-13 coefficients, NOAA NGDC, https://www.ngdc.noaa.gov/IAGA/vmod/coeffs/igrf13coeffs.txt
- Not fetched, cited as standard values: CERES EBAF global means (Loeb et al. 2018, J. Climate 31, 895-918); Vallado, Fundamentals of Astrodynamics and Applications (exponential atmosphere table); IERS Conventions 2010 (Love numbers, Lense-Thirring form).

Untrusted-content note: no fetched file contained instructions that were acted on; files were used only as data.
