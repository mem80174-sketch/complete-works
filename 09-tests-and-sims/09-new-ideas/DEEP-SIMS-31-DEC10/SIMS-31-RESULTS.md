# SIMS-31-RESULTS - the 31 queued Bucket B deeper single-part sims

Run: Thu Dec 10, 2026 (America/Los_Angeles). . No claim text in this file.
Source list: LEFTOVERS-DEEP-SIMS-DEC10/LEFTOVER-CLASSIFICATION.csv, all 31 rows with bucket B and status QUEUED.
Script: sims/run_31_sims.py. Output: sims/SIMS_31.json. Every number below is copied from SIMS_31.json.
Labels: PUBLISHED (cited, unrounded), DERIVED (arithmetic on published relations), MODELED (model output), ASSUMED (input swept worst / middle / best).
Recapture ledger: 58 energy or power ratios checked, all at or below 1 (largest 1.0000000000000089, a lossless two-row resonance that is exactly 1 apart from float rounding). No over-unity.

Status count: 23 COMPLETED, 7 PARTLY (core physics run, one named sub-part moved to bench or datasheet), 1 GAP (bench). Total 31.

---

## Packet 382 (interlocking layers)

### #14 Square grid off-axis stiffness - COMPLETED
- Before: square grid off-axis stiffness ASSUMED to be the same order as a hex comb.
- After (DERIVED closed form, Euler-Bernoulli walls; MODELED 12 x 12 frame FE check): on-axis E/Es = rho/2; shear G/Es = rho^3/16; 45 degree E/Es = 3.12305e-05 / 0.000249377 / 0.0019802 at relative density 0.05 / 0.1 / 0.2 (worst / middle / best).
- Square 45 degree stiffness over hex comb (PUBLISHED relation 1.5 rho^3, Fleck, Deshpande and Ashby 2010): 0.166563 / 0.166251 / 0.165017. So it is the same rho^3 order, but about one sixth of the hex comb.
- Square 45 degree over its own on-axis stiffness: 0.00124922 / 0.00498753 / 0.019802.
- FE check over closed form (45 degree): 1.0536 / 1.05353 / 1.05334 (boundary stiffening of a 12 x 12 patch).
- Packet impact: the square grid is strong only along its two wall families; the three-set triangulated net (rho/3) stays the in-plane pick; text can say "about one sixth of the hex comb off-axis" instead of "same order".

### #15, #118 (XRUN-L1), #136 (XRUN-U8) Lock strength with friction, tooth shear, tab and layer bending - COMPLETED (capacities; load cases still not in the words)
- Before: geometric sum-of-sines only; no friction, tab height or pull-out load; real lock strength not computed.
- After (DERIVED; PUBLISHED yields: ASTM A36/A36M-19 min yield 36 ksi [250 MPa]; 6061-T6 typical yield 276 MPa; Ti-6Al-4V Grade 5 annealed yield 880 MPa; von Mises shear sy/sqrt(3); geometry ASSUMED: root 1 / 2 / 4 mm, tab height 2 mm, layer 2 / 4 / 8 mm):
  - Governing tab capacity, N per metre of tab (tab bending governs in every case): A36 20833.3 / 83333.3 / 333333; 6061-T6 23000 / 92000 / 368000; Ti-6Al-4V 73333.3 / 293333 / 1173330.
  - Root shear capacity (for comparison): A36 144338 / 288675 / 577350 N/m.
  - Layer first-yield bending moment, N m per m: A36 166.667 / 666.667 / 2666.67; Ti-6Al-4V 586.667 / 2346.67 / 9386.67.
  - Weakest-direction capacity (A36 middle x X8 direction share): 2 sets 58925.5, 3 sets 72168.8, 4 sets 76989.9 N/m.
  - Friction wedge pull-out gain F/N (PUBLISHED RoyMech coefficients), static / kinetic: mild steel dry (0.74 / 0.57) 0.88477 / 0.691998 at 5 deg flank, 1.25724 / 0.989 at 15 deg, 2.3 / 1.71014 at 30 deg, 6.69231 / 3.65116 at 45 deg; Ti-6Al-4V on Ti-6Al-4V (0.36 / 0.30) 2.125 / 1.85714 at 45 deg; PTFE on PTFE (0.04) 1.08333 at 45 deg.
- Packet impact: give tab root width to tab height as the main strength lever (bending governs); flank angle and surface pair set how much clamping load turns into pull-out resistance. A real margin needs the frame and engine load cases (still none in the words).

### #28 Fe-Ni furnace plates with faster-diffusing routes - COMPLETED
- Before: plates of nanometres (0.0017314 um at 1 C/s; 42.94431 nm after 1000 h at 600 C); faster routes not modeled.
- After (DERIVED scaling of the on-file model, width ~ sqrt(D t); phosphorus speed-up 3 to 10 fold PUBLISHED, NASA abstract on file), worst x3 / middle x5.477226 / best x10:
  - Width at 1 C/s: 0.00299887 / 0.00405208 / 0.00547517 um.
  - Width after 1000 h at 600 C: 74.3817 / 100.505 / 135.802 nm.
  - Hold at 600 C to reach 0.2 mm (finest natural class edge): 824757 / 451738 / 247427 years.
  - Cooling rate for 0.2 mm: 7095.13 / 12953.9 / 23650.4 C per million years.
- Packet impact: confirms "finer than natural, no width claimed"; even a 10 fold faster route needs about a quarter million years at 600 C. No furnace route gives meteorite-size plates.

### #30 Steel grain-size effect - COMPLETED (direction reproduced; not calibrated)
- Before: growth-only model reached half the grain in 17 of 18 cases; could not reproduce S7.
- After (MODELED: Cahn 1956 grain-boundary site saturation X = 1 - exp(-2 Sv y), Sv = 2/d; boundary layer y ASSUMED): austenite left for plates at y = 5 um: 30 um grain 0.513417, 55 um 0.695144, 100 um 0.818731. At 10 C/s (y scaled by R^-1/2): 0.809921 / 0.891373 / 0.938713.
- Grain effect (log change 30 to 100 um) 0.466667 vs rate effect (1 to 10 C/s) 0.248644: grain size has the larger effect, matching the published S7 statement.
- Packet impact: the grain-size rule in the spec now has a mechanism behind it (nucleation on grain boundaries uses up austenite before plates start). S7 percentages were not read, so no number is calibrated.

## Packet 044 (gel-ring LightGate)

### #39 Thermo-optic tip switching time - COMPLETED
- Before: thermo-optic door weight 0.5 ASSUMED; no switching-time run.
- After (MODELED 1-D heat diffusion through silica; PUBLISHED Corning HPFS 7980 diffusivity 0.0075 cm2/s; PUBLISHED Si3N4 dn/dT (2.45 +/- 0.09)e-5 per K and film index 1.977 +/- 0.003, Arbabi and Goddard 2013; heater distance 3 / 2 / 1 um, step 5 / 10 / 20 K, detune 10 / 5 / 3 linewidths ASSUMED):
  - Switch time: 4.75582e-07 / 1.75191e-07 / 3.80883e-08 s.
  - Share of held light kept during the switch: silicon nitride ring at Q 422 million (photon lifetime 3.51732e-07 s): 0.258692 / 0.607696 / 0.897369. CaF2 at Q about 3e11 (2.46861e-04 s): 0.998075 / 0.999291 / 0.999846. Gel loop (0.8503 ns): effectively 0 (1.24243e-243 / 3.3152e-90 / 3.51747e-20).
- Packet impact: replace the flat 0.5 weight with "thermo-optic door usable only on high-Q loops; electro-optic door for gel and short holds".

### #40 Double-wall 73 % / 95 % for loops - COMPLETED
- Before: 73 % / 95 % taken from flat concentrator data, another geometry.
- After (MODELED Monte Carlo, 400000 rays, seed 20261210, skew rays included; silica index 1.44402 at 1550 nm from Malitson 1965; band-stop reflectance 0.816479 DERIVED from the PUBLISHED 73.3 % / 95.1 % pair):
  - Loop (cylinder) trapping without band-stop: 0.0248825 (gel 1.35 in gel 1.333) / 0.45261 (gel in air) / 0.520153 (silica in air). Flat slab relation gives 0.158198 / 0.671791 / 0.721409.
  - With inner and outer band-stop: 0.821046 / 0.899543 / 0.911938.
- Packet impact: a round loop traps less than a flat sheet (about 0.45 to 0.52 in air instead of about 0.73), so the band-stop matters more for loops; with it, 0.82 to 0.91 stays in. Tight bends not modeled.

## Packet 046 (pipe protection and sensing)

### #59 Pressure rating with pins through the wall - COMPLETED
- Before: not run.
- After (DERIVED; API 5L Grade B / ISO 3183 L245 min yield 245 MPa PUBLISHED; pipe 0.10 m radius, 6 mm wall and design factor 0.72 ASSUMED; ASME VIII-1 UG-36(c)(3) small-opening rule PUBLISHED, used as a conservative reference):
  - Plain pipe: yield pressure 14.7 MPa, design 10.584 MPa; first yield at an unreinforced hole edge (Kt 2.5) 5.88 MPa.
  - Largest hole that keeps the cluster spacing rule ((1 + 1.5 cos theta)(d1 + d2); 5 d along a row): high-potential magnesium 6.726 / 42.54 / 116.5 mm; zinc 0.998 / 6.312 / 17.284 mm (worst / middle / best spacing).
  - Ligament rating with a 12.7 mm hole: high-potential magnesium 6.58707 / 9.95205 / 10.3532 MPa; zinc worst spacing 0.00499 m is narrower than any pin hole (not buildable).
- Packet impact: pin metal and spacing now set a hole-size limit. Zinc at worst-case water is not buildable as through-wall pins; magnesium at middle spacing keeps about 94 % of the rating with a 12.7 mm hole. Real rating still uses the fitting datasheet and the pipeline code.

## Packet HY (hyperid gel medium)

### #66 Twist-stack near-miss recheck - COMPLETED
- Before: 0.02403 vs about 0.027 (5 layers) and 0.0009 vs about 0.003 (10 layers) between two runs.
- After (MODELED raster, square holes, open share 0.5, hole pitch and raster size swept): at 5 deg per layer the 5-layer share runs 0.0171694 to 0.0345245 and the 10-layer share 0.00101378 to 0.00446531 depending on hole pitch versus window. Independent-layer limit (DERIVED): 0.03125 and 0.0009765625. At 1.1 deg the spread is much wider (10 layers 0.00373265 to 0.0855735).
- Packet impact: both earlier values sit inside the spread; the gap came from an unstated hole pitch, not an error. The spec should state the hole pitch with any open-share number.

## Packet V (vessel and gyro)

### #79 Curved W crotch apex ridge - COMPLETED
- After (DERIVED: Wagner 1932 Cp = 1 + (pi^2/4) cot^2 beta; von Karman 1929 Cp = pi cot beta; seawater 1026.0210 kg/m3 at 15 C, ITTC 7.5-02-01-03 Rev 03; entry 8 / 5 / 3 m/s ASSUMED):
  - Ridge 10 deg: Wagner Cp 80.3601, peaks 2638.44 / 1030.64 / 371.03 kPa. 20 deg: Cp 19.6255, 644.358 / 251.702 / 90.6128 kPa. 30 deg: Cp 8.4022, 275.867 / 107.76 / 38.7938 kPa. 40 deg: Cp 4.50439, 147.891 / 57.77 / 20.7972 kPa.
- Packet impact: an apex ridge of 30 deg or more keeps crotch slam near the lobe values; without a ridge the level apex falls under #80.

### #80 Odd face counts (flat keel face) - PARTLY
- After (DERIVED: water-hammer bound p = rho c V with Mackenzie 1981 sound speed 1521.46 m/s at 20 C, S 35; Wagner on the next faces):
  - Flat-face upper bound: 12.4884 / 7.80527 / 4.68316 MPa (8 / 5 / 3 m/s).
  - Faces next to the flat face (deadrise 180/n): 3 faces 60 deg, Cp 1.82247; 5 faces 36 deg, Cp 5.67431; 7 faces 25.7143 deg, Cp 11.6393; 9 faces 20 deg, Cp 19.6255 (peaks at 5 m/s 23.3736 / 72.7745 / 149.277 / 251.702 kPa).
- Open part: real flat-face peaks are cut by an air cushion; needs a drop test.

### #81 Keels and ridges: damping and drag - PARTLY
- After (MODELED: Ikeda normal-force component, CD = 22.5 bBK/(pi l phia f) + 2.4, f = 1 + 0.3 exp(-160(1 - sigma)), PUBLISHED via ITTC 7.5-02-07-04.5 Rev 02 eqs. 48 and 51; ship 60 x 10 m, 10 s roll ASSUMED):
  - Keel 0.2 / 0.4 / 0.6 m at 15 / 10 / 5 deg roll: CD 3.37874 / 5.33623 / 11.2087; added damping ratio 0.00819781 / 0.017263 / 0.0271955.
  - Friction drag increase share: 0.0111111 / 0.0222222 / 0.0333333 (ITTC-1957 Cf 0.00182999 at 5 m/s).
- Open part: the Ikeda hull-pressure component was not run (lower bound on damping).

### #82 Plan-view walnut tapers - PARTLY
- After (DERIVED: Holtrop 1984 form factor, PUBLISHED; L/B 6, lcb 0 ASSUMED): 1 + k1 for the 4-face walnut section: blunt Cp 0.80 1.34662; mild taper Cp 0.70 1.2559; medium Cp 0.62 1.21695; strong Cp 0.55 1.19515. V 20 deg section: 1.4188 / 1.31237 / 1.26667 / 1.24109.
- Packet impact: tapering from blunt to strong cuts the viscous form factor by about 11 % on the walnut section.
- Open part: wave resistance and seakeeping need hull lines and a tank or CFD run.

### #83 Rate gate sweep - COMPLETED
- Before: gate 0.3 ASSUMED; at forcing 0.05 the gate kept the gyro off (0.25 vs 0.125).
- After (MODELED, same roll model as R4; gate swept 0 to 0.5): the gate trades motion for recapture.
  - Forcing 0.05: gate 0 gives amplitude 0.1 with recaptured power 0.000249996; gate 0.3 gives 0.250001 with 0.00156248.
  - Forcing 0.1: gate 0 0.257236 (0.0016563); gate 0.3 0.360476 (0.00323625).
  - Forcing 0.2: gate 0 0.746517; gate 0.3 0.765855. Forcing 0.4: gate 0 1.7454; gate 0.3 1.74905 (gyro torque limit governs).
- Packet impact: the gate is a dial, not a fixed number: low gate for comfort, high gate for harvest; in big seas the gyro torque limit, not the gate, sets the motion.

### #84 Magnetic supports: eddy and gap forces - PARTLY
- After (DERIVED low-speed eddy drag F = sigma v B^2 x plate volume; PUBLISHED resistivities Al 2.65e-8, Cu 1.68e-8 ohm m; 10 t inner, GM 0.5 m, ring 2 m, 1 m2 pole, 10 mm plate ASSUMED): aluminum inner tilt 57.5604 / 17.6875 / 1.93458 deg at 0.5 / 0.3 / 0.1 T; copper "turns with the shell" / 28.6363 / 3.05243 deg.
- Packet impact: magnetic supports are not drag-free; the field must stay low or the plates slotted to keep the inner hull level.
- Open part: active gap-control power (passive magnetic support cannot be stable in all directions).

### #85 Pressure hull at 200 m and deeper - COMPLETED
- After (DERIVED: hoop yield, Bresse-Bryan long cylinder, Zoelly sphere; seawater density PUBLISHED; E 200 GPa, safety factor 1.5, knockdown 0.2 / 0.5 / 0.75 ASSUMED). Gauge pressure at 200 m with the ITTC density: 2012370 Pa (on file 2,010,363.25 Pa used 1025 kg/m3).
  - 5 m diameter, A36: cylinder yield 30.1855 mm, long unstiffened cylinder buckling 95.0378 mm; sphere 19.7394 / 15.0927 / 15.0927 mm.
  - 5 m diameter, 80 ksi class steel (ASSUMED grade): cylinder yield 13.6814 mm, buckling 95.0378 mm; sphere 19.7394 / 12.4843 / 10.1934 mm.
  - Full table for 2 / 5 / 10 m and 200 / 400 / 1000 m in SIMS_31.json.
- Packet impact: unstiffened cylinders are buckling-governed (about 3 times the yield thickness); a sphere or ring frames are the efficient route.

### #86 Wave array reflections - COMPLETED (physics; prior-art search not part of a sim)
- After (DERIVED: Wiegel single-row energy exp(-2kd); rows combined with incoherent multiple reflection and a coherent lossless transfer matrix):
  - draft/wavelength 0.1, two rows: independent 0.918997 blocked; incoherent 0.834085; coherent 0.0 to 0.972472 depending on spacing.
  - draft/wavelength 0.159, three rows: independent 0.997507; incoherent 0.950308; coherent 0.00263382 to 0.999807.
- Packet impact: "rows independent" overstated blocking; row spacing must be set against wavelength, or a second row can pass nearly all energy at a resonance.

### #88 Vessel store sizing (eutectic latent heat) - PARTLY
- After (DERIVED from PUBLISHED Wang, Del Rincon, Li, Zhao, Vidal, J. Sol. Energy Eng. 143(4):041005 (2021): MgCl2-KCl-NaCl 45.98-38.91-15.11 wt%, melt 401.4 +/- 1.3 C, fusion 248.32 +/- 7.37 kJ/kg, density 1958.8438 - 0.56355 T, cp 1.30138 - 0.0005 T J/g K):
  - Stored energy 293.853 / 354.417 / 401.151 kJ/kg (charge to 450 / 500 / 537.78 C); 12.251 / 10.1575 / 8.97418 kg per kWh; 0.00718432 / 0.00605672 / 0.00541992 m3 per kWh; 12251 / 10157.5 / 8974.18 kg per MWh.
  - Exhaust check for this mix: low end 382.22 C is 19.18 K below its melt; top end 537.78 C has 136.38 K margin.
- Open part: the 388.5 C mix on file (49.0-18.5-32.5 mol%) still has no published fusion heat; DSC on that mix.

## Packet T (two-note trumpet)

Model check: the vectorized model reproduces the on-file standard peaks exactly (79.0, 233.0, 350.5, 424.0, 545.5, 752.0 Hz).

### #93 Split points walked - COMPLETED
- After (MODELED, 1134 rows, split 0.10 to 0.90 m): best octave notes of 5 by band: below 20.27 %: 3 (split 6.75676 %); 20.27 to 33.11 %: 3 (20.2703 %, short 0.14 m, narrowing 0.5, same as on file); 33.11 to 35 %: 3 (33.7838 %); above 35 % to the bell end: 3 (55.4054 %).
- Packet impact: no band beats 3 of 5; the up-to-35 % range is not limiting.

### #91 Search for 5 of 5 - COMPLETED (result: not reached)
- After (MODELED, 1944 configs incl. bell 2 end radius 0.03 / 0.045 / 0.0619 m and length 0.2 / 0.3 / 0.5 m): best 3 of 5 (split 0.2 m, short 0.5 m, narrowing 0.5).
- Packet impact: keep "two notes on part of the range"; full range needs real bore shaping (bench).

### #95 Fifth and fourth ratios - COMPLETED
- After: fifth 3:2 best 2 of 5 (split 25.6757 %); fourth 4:3 best 2 of 5 (split 36.4865 %).

### #96 Dual-source mouthpiece - COMPLETED
- After (MODELED two separate bores; 15 cent match ASSUMED): best 2 of 5 notes with bore 2 lead 0.44 m.

### #97 Valve action - COMPLETED
- After (MODELED on the best S93 arrangement; slides DERIVED from equal temperament, 0.0880054 / 0.181244 / 0.280027 / 0.384683 m): open 3 of 5; with valves 0 to 2 of 5 depending on layout; a proportional second valve block keeps 2 of 5 on the semitone valve, where a long-branch-only bypass keeps 0.
- Packet impact: valves break the octave pairing; branch-proportional slides are the better layout.

### #98 Lip model - GAP (bench)
- Needs measured lip mass, stiffness, damping and opening per player, and an artificial-mouth test. Nothing stated.

## Packet C (chaos uses)

### #99 Alternating fins: heat gain and pressure drop - COMPLETED (published proxy)
- After (DERIVED: Manglik and Bergles 1995 offset-strip fin j and f as the published interrupted-fin proxy; plain channel Shah and London 1978, fRe 18.234, Nu 4.43532 at aspect 0.25; fin ratios 0.25 / 0.03 / 0.06 ASSUMED):
  - Water (Pr 5.83): j ratio 3.29007 / 6.03807 / 11.0675, f ratio 2.15213 / 3.03343 / 5.78135, heat at equal pumping power 2.54829 / 4.17112 / 6.16654 (Re 300 / 1000 / 3000).
  - Air (Pr 0.707): j ratio 1.6285 / 2.98869 / 5.47816, heat at equal pumping power 1.26134 / 2.0646 / 3.05228.
  - j bracket printed two ways (5.269e-5 and 5.259e-5); results differ at most 0.0017 in the ratio.
- Packet impact: interrupted, alternating fins pay off most with liquid coolant; the exact alternating-turn field still needs its own CFD or bench test.

### #101 Non-Newtonian digester feed - COMPLETED
- After (DERIVED: Metzner-Otto shear ks N, ks 13 / 11 / 10 ASSUMED; PUBLISHED sludge rheology, Fuereder et al. 2017: digested 3.9 % TSS K 1.295 Pa s^n, n 0.37632, yield 2.6755 Pa; raw 7.2 % TSS K 13.737, n 0.35681, yield 57.815 Pa):
  - Digested: impeller Re 160.591 / 1783.65 / 12985.8; raw: 15.5785 / 174.812 / 1280.44.
- Packet impact: most practical cases are laminar or transitional with a yield stress, which is the regime where the alternating mixing protocol helps; cavern size needs the mixer power number.

## Packet F7 (anatomy sensing)

### #108 Salt wick moisture exchange - PARTLY
- After (MODELED: plane channel Nu 7.54, Chilton-Colburn, Le 0.865385; LiCl equilibrium by Conde 2004 with NIST saturation): at 30 C, 70 % air: water taken 2.52788 / 9.58629 / 13.6051 g per kg air; outlet 60.8274 / 34.8264 / 19.7608 % RH. At 25 C, 50 %: 0.53119 / 3.64546 / 6.15994 g/kg.
- Open part: salt carry-over from a held wick into the air (no published figure).

## Packet F8 (see-through relay)

### #113 Camera-to-layer lag - COMPLETED
- After (DERIVED; UNECE R46 para 6.2.2.3.4.3 latency below 200 ms PUBLISHED; 100 and 50 ms ASSUMED): pedestrian at 5 m: 3.43775 / 1.71887 / 0.859437 deg offset; 30 deg/s turn: 6.0 / 3.0 / 1.5 deg.
- Packet impact: only the top-up share (1 - T) lags; the relay share has no lag, which is a real advantage over camera-only pillars.

### #115 Clear drone shell mass - COMPLETED
- After (DERIVED: Makrolon polycarbonate 1.20 g/cm3, DJI Mini 4 Pro below 249 g): full spherical shell 508.938 / 235.619 / 75.3982 g = 204.393 / 94.6263 / 30.2804 % of 249 g.
- Packet impact: the 5 to 15 % figure is not supported for a full shell on a sub-250 g craft; use partial shells, thinner skins or larger craft.

## XRUN-L6 (channel switching)

### #123 Turbulence and entrance effects - PARTLY
- After (DERIVED: laminar r^3; turbulent Blasius gives r^1.714; Shah 1978 developing flow): flow ratio for gap ratio 2: laminar 8.0, with entrance 6.20167, turbulent 3.28134; gap ratio 5: 125.0 / 33.3962 / 15.7846 (wide gap Re 6679.25, so turbulent).
- Packet impact: the cube law overstates switching above gap ratio about 2; state laminar range.
- Open part: shaper wear on soft cell walls (no wear data).

## Citations (read this pass)
- ITTC 7.5-02-01-03 Rev 03 (2024), Table 3: seawater 15 C density 1026.0210 kg/m3, kinematic viscosity 1.1892E-06 m2/s.
- ITTC 7.5-02-07-04.5 Rev 02 (2024), eqs. 48 and 51 (Ikeda bilge keel CD and f).
- Mackenzie, J. Acoust. Soc. Am. 70(3):807 (1981), nine-term equation (via tsuchiya2.org).
- Holtrop, Int. Shipbuilding Progress (1984) form factor, as printed on the Engineering Bible Holtrop-Mennen page.
- Manglik and Bergles, Exp. Therm. Fluid Sci. (1995), j and f (Digital Tools Shed; Equinor NeqSim docs; Politecnico di Torino thesis 2023).
- Wang, Del Rincon, Li, Zhao, Vidal, J. Sol. Energy Eng. 143(4):041005 (2021).
- Arbabi and Goddard, Opt. Lett. 38:3878 (2013), via Photonica reference table.
- Corning HPFS 7979/7980/8655 product information (diffusivity 0.0075 cm2/s, k 1.38 W/m K, cp 0.770 J/g K, density 2.20 g/cm3).
- Malitson, J. Opt. Soc. Am. 55:1205 (1965), Sellmeier coefficients.
- ASTM A36/A36M-19 (min yield 36 ksi [250 MPa]); 6061-T6 (Clinton Aluminum datasheet, 276 MPa, E 68.9 GPa); Ti-6Al-4V Grade 5 annealed (aerospacemetals datasheet, 880 MPa, E 113.8 GPa); API 5L B / ISO 3183 L245 (Octal Steel, 245 MPa).
- RoyMech coefficient of friction tables (mild steel 0.74 / 0.57; Ti-6Al-4V pairs; PTFE 0.04).
- ASME BPVC VIII-1 UG-36(c)(3) (via Kezar Engineering and QA/QC Tips summaries).
- Fuereder et al., Water Sci. Technol. 2017 Bonus Issue 1:276-286, doi 10.2166/wst.2018.111.
- UNECE Regulation 46 para 6.2.2.3.4.3 (via Android AOSP camera view page).
- Makrolon 2405 datasheet (Protolabs), density 1.20 g/cm3 ISO 1183; DJI Mini 4 Pro specs, takeoff weight below 249 g.
- HyperPhysics resistivity table (Al 2.65e-8, Cu 1.68e-8 ohm m, CRC / Giancoli).
- Relations cited as published: Wagner 1932, von Karman 1929, Bresse-Bryan, Zoelly, Cahn 1956, Underwood Sv, Shah and London 1978, Shah 1978, Blasius, ITTC-1957, Chilton-Colburn, Carslaw and Jaeger erfc solution, Metzner-Otto 1957, Wiegel 1960, escape-cone sqrt(1 - 1/n^2).
- Already on file and reused: Conde 2004 LiCl parameters, NIST water saturation table, Fleck/Deshpande/Ashby 2010, Puckett 2021, Savchenkov 2007, Choi 2013, NASA phosphorus abstract.
