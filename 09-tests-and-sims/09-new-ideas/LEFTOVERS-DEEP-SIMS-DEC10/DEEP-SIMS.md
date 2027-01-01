# DEEP-SIMS

Script: sims/deep_sims.py. Numbers: sims/DEEP_SIMS.json. Run with python3 on the box, Dec 10, 2026 (PT). Worst / middle / best everywhere. Labels: PUBLISHED, DERIVED, MODELED, ASSUMED. Before = R2 values; after = this pass.

## B1. Salt-liquid regeneration with working solutions (#384, JX-PPA-042) - MODELED
Regeneration start temperature (C), where the solution vapour pressure first exceeds the air's water vapour pressure (threshold, zero driving force).

| Ambient air | Before: saturated LiCl (R2) | After: LiCl 0.40 / 0.35 / 0.30 | After: CaCl2 0.40 / 0.35 / 0.30 |
|---|---|---|---|
| 25 C 50 % | 52.95 | 40.79 / 33.72 / 27.64 | 28 / 23.96 / 20.81 |
| 30 C 50 % | 59.35 | 45.89 / 38.73 / 32.55 | 32.81 / 28.7 / 25.55 |
| 35 C 40 % | 60.65 | 46.89 / 39.84 / 33.59 | 33.83 / 29.76 / 26.45 |
| 40 C 30 % | 60.3 | 46.61 / 39.53 / 33.3 | 33.54 / 29.46 / 26.2 |
| 30 C 80 % | 70.3 | 54.51 / 47.13 / 40.88 | 40.94 / 36.68 / 33.44 |

Check: Conde LiCl at 0.45 and 25 C gives 11.5186 %RH; Greenspan saturated LiCl is 11.30 +/- 0.27 %RH.

CaCl2 0.40 in the R2 C1 grid (same ASSUMED effectiveness 0.5 / 0.7 / 0.9): mean extra wet-bulb drop 0.9949 / 1.4192 / 1.8646 C, max 3.6023 / 5.1821 / 6.8752 C. Before, LiCl: 3.5947 / 5.3561 / 7.4879 C; MgCl2: 1.646 / 2.3736 / 3.1625 C.

## B2. Heat of dilution and the PN-9C warm loop to #384 (X1) - MODELED
- Dilution heat at 80 C: LiCl 122.9474 / 205.0909 / 285.8053 kJ per kg water (0.30 / 0.35 / 0.40); CaCl2 56.9015 / 114.8348 / 197.516. Latent heat at 80 C 2308.004 kJ/kg (NIST).
- X1 water driven out: worst 12.9077 kg/h (before 14.506), middle 24.3066 (before 26.4665), best 34.0874 (before 35.9032); latent cooling 8.7545 / 16.4858 / 23.1196 kW. Regenerator efficiency still ASSUMED 0.5 / 0.7 / 0.85.

## B3. Battery waste heat for regeneration (#383 x #384 near-miss) - MODELED
Highest LiCl strength that can start regenerating with battery heat (threshold), and the driest air it then gives at the ambient temperature:
- 35 C heat: 0.3575 (27.322 %RH) in 25 C 50 % air; 0.235 (60.5182 %RH) in 30 C 80 % air; not drier than the air in 35 C 40 % and 40 C 30 % air.
- 40 C heat: 0.3925 (20.0836 %RH) in 25 C 50 % air; 0.29 (45.4233 %RH) in 30 C 80 % air; not drier than the air in 40 C 30 % air.
- 45 C heat: 0.4275 (14.4081 %RH) in 25 C 50 % air; 0.3325 (33.9468 %RH) in 30 C 80 % air; drier than the air in all five climates.
- CaCl2 (capped at 0.40, ASSUMED solubility margin): 0.40 at 35 C heat in 25 C 50 % air, floor 41.068 %RH.
Before (R2): "not shown hot enough". After: hot enough for working solutions; real regeneration rate needs a margin above the threshold.

## B4. Hybrid store selector with real cells (#383, JX-PPA-041) - DERIVED
- Battery: A123 LFP, 108.5526 Wh/kg (DERIVED from datasheet), 2171.0526 W/kg continuous (worst) and 2600 W/kg (datasheet; middle and best). Capacitor: Maxwell, 6.0 Wh/kg x 0.75 usable, 5900 W/kg (worst, middle), 12000 W/kg (best, impedance-match).
- Lightest choice of 40 load cases: battery 36, capacitor 0, hybrid 4 in all three cases. Before: battery 17 / 20 / 26, capacitor 2 / 2 / 0, hybrid 21 / 18 / 14 (filed PPA-17 per-kg figures with 1 / 2 / 4C ASSUMED).
- Lightest hybrid over battery alone: 0.564295 / 0.675786 / 0.454015 (at the highest peak ratios).
- Reading: with a high-power cell the hybrid's weight edge shrinks to extreme peaks; with high-energy cells (filed figures) it wins often. Both today-equipment versions stay valid.

## B5. Passive parallel resistance split (4s battery beside 6s capacitor) - MODELED
Battery cell DC resistance: worst 6 mOhm (PUBLISHED 1 kHz AC value, a lower bound), middle and best 2x and 3x (ASSUMED DC / AC ratio). Capacitor string 1.74 mOhm, 500 F.

| Case | tau (s) | Initial split | 0.1 s pulse (cap share / battery heat vs alone) | 1 s | 10 s | 60 s |
|---|---|---|---|---|---|---|
| worst (battery cell R 6 mOhm) | 12.87 | 0.932401 | 0.928788 / 0.005076 | 0.897097 / 0.010994 | 0.64826 / 0.144654 | 0.19811 / 0.697011 |
| mid (battery cell R 12 mOhm) | 24.87 | 0.965018 | 0.963081 / 0.001364 | 0.945874 / 0.00305 | 0.794592 / 0.050676 | 0.364165 / 0.463124 |
| best (battery cell R 18 mOhm) | 36.87 | 0.976404 | 0.975081 / 0.000622 | 0.963281 / 0.001405 | 0.855193 / 0.025447 | 0.482129 / 0.317358 |

Replaces the ASSUMED 0.5 passive credit.

## B6. Cycle life (Wang 2011 LFP model, 25 C) - MODELED
Fade per Ah relative to C/2: 1C 0.96457, 2C 0.857612, 4C 0.922982, 6C 0.929907.

| Duty | Life ratio, hybrid over battery alone, at capacitor share 0.198 / 0.5 / 0.648 / 0.9 |
|---|---|
| worst (1C base, 2C peaks, 10 % duty) | 0.989049 / 0.976565 / 0.972073 / 0.966546 |
| middle (1C base, 4C peaks, 20 % duty) | 1.00607 / 1.011438 / 1.010428 / 0.969331 |
| best (0.5C base, 6C peaks, 20 % duty) | 0.975199 / 0.973932 / 0.97086 / 0.915679 |

Temperature route (DERIVED, Arrhenius with 31700 J/mol): fade-rate multiplier 1.234805 / 1.514342 / 1.845098 for a cell 5 / 10 / 15 K warmer. Peak shaving alone does not buy life in this model; cooler cells do. Cell temperature rise needs a bench test.

## B7. PN-9C heat-store hold time - MODELED
NaCl latent store (28.0 kJ/mol, 1075.2 K, 2.17 g/cm3), cube, Microtherm PANEL-1000R, flat-wall conduction at the mean temperature (k 0.026338 W/m K), no edge loss, sensible heat not counted (conservative), 25 C room.

| Store and insulation | Cube side (m) | Loss (W) | Latent-only hold (h) |
|---|---|---|---|
| 100 kg | 50 mm | 0.35852 | 409.8659 | 32.4699 |
| 100 kg | 100 mm (2 panels) | 0.35852 | 258.1676 | 51.5491 |
| 100 kg | 200 mm (4 panels) | 0.35852 | 191.5281 | 69.4849 |
| 1000 kg | 50 mm | 0.772408 | 1661.0768 | 80.1186 |
| 1000 kg | 100 mm (2 panels) | 0.772408 | 934.5969 | 142.3963 |
| 1000 kg | 200 mm (4 panels) | 0.772408 | 580.5667 | 229.2297 |
| 10000 kg | 50 mm | 1.664103 | 7215.8695 | 184.4312 |
| 10000 kg | 100 mm (2 panels) | 1.664103 | 3821.49 | 348.2493 |
| 10000 kg | 200 mm (4 panels) | 1.664103 | 2133.51 | 623.7756 |

Before: not computed.

## B8. Exhaust share at 537.78 C (045 x PN-9C) - DERIVED
450 C 0.072157; 500 C 0.128067; 537.78 C 0.16278; 550 C 0.172913. Before: no value at 537.78 C.

## B9. Diesel basis (045) - DERIVED
AFDC HHV 38.599416 MJ/L, LHV 35.811696 MJ/L. d* on LHV 56.9886 / 132.6954 / 162.4443 km; on HHV 52.8728 / 123.1119 / 150.7123 km. Before 52.872 / 123.11 / 150.71 km.

## B10. Vessel salt gap (051) - DERIVED
Gap from exhaust (382.22 / 537.78 C) to melt, K (positive = exhaust short): MgCl2-KCl-NaCl onset 5.98 / -149.58; recommended melt 6.28 / -149.28; recommended minimum operating 420 C 37.78 / -117.78; NaCl (R2) 418.48 / 262.92; NaCl (NIST) 419.83 / 264.27.

## B11-B15. Small swaps - DERIVED
- Steel reach factor vs 1.6e-7 ohm m: 1010 1.057772; 1020 1.00314; 1030 0.981761.
- CSZ vs 8YSZ at 1000 C: 0.34375; equal ohmic loss needs 2.909091 x area or thinness.
- PVDF band: factor 0.894427 (2 GPa) to 1.264911 (4 GPa); low end 6.8413 to 9.6751 Hz; high end 6797.9143 to 9613.7025 Hz.
- Gel hold exact: 0.850295 ns (earlier 843 ps).
- See-through relay layer: transmission 0.38 (0.33 with touch film); 150 / 400 nit.

## B16. Gravity both ways (the decision) - DERIVED recheck
Standalone 047 returns 0.0227912 / 0.0243648 / 0.0251147 kWh per tonne per 10 m (round trip 0.70 / 0.80 / 0.85 ASSUMED). Folded 045 drop line 0.069721 / 0.124469 / 0.278231 kWh_e per tonne (R2). Both apply.

## Recapture ledger
Asserted in the script: X1 cooling below heat in; gravity return below lift energy. No over-unity anywhere.
