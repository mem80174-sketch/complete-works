# Q68 Test 52 (+52b, +52c): loop sizing sets, gravity check, per-loop magnets 
PRIVATE. Rough first estimate (first-order numbers, cited public inputs, sweeps marked needs_measurement). Run. Folder full-run-/sizing-/. Existing run files unchanged except one pointer line in STATUS.md.

## Short answer
- **Winner: an irrational size set (the golden steps, or the improve-loop find "golden quarter-steps" phi^(k/4)) PLUS narrow per-color pattern walls (gel-pair walls, stopband about 6.7%).** Realistic band, equal total coil length, locked loops: 0 shared colors, 0 three-loop, 0 four-loop, four-wave-mixing landing rate about 0.005-0.012% (golden alone: about 28-30 shared, 3.5 three-loop, 1.5 four-loop).
- **Runner-up: the same sizes with SiO2/Si3N4 walls (stopband about 20%): 1-2.7 shared** (golden 2.7, golden quarter-steps 1.0, primes 1.7).
- **Yes, a hybrid beats golden alone.** The walls do most of the work: golden 28 -> 2.7 (SiO2/Si3N4 walls) -> 0 (gel walls). Wide walls (SiO2/TiO2, about 32%) leave 5-7 shared because neighbor bands overlap.
- **Sizes alone (no walls):** on the Test 49 scorer the improve loop found golden quarter-steps phi^(k/4) = **25 shared vs golden 131** (noble numbers 24, square roots of primes 39). But most of that drop comes from the smaller size spread (fewer total resonances). Against a random-placement expectation, golden sits at 0.98x random, primes 0.83x, noble 0.76x, golden quarter-steps 0.64x (best). On the realistic visible band with equal total coil length, all irrational sets tie at about 26-34 shared (the random floor, about 31).
- **Golomb rulers used as loop lengths lose** (3,884 shared on the Test 49 scorer): 1 + g*0.02 makes rational ratios. Golomb spacing is the right tool for channel slots on one comb (its WDM use), not for loop lengths.
- **Tolerance:** a 2 nm waveguide-width error moves a resonance about 1,240 linewidths. Without a per-loop lock, fabrication scrambles every design to the random floor (even identical loops). With the per-loop lock (monitor PIN / Syldrun, holding 0.5 linewidth), rational sets (identical, integer, Fibonacci, Golomb-lengths) snap back to thousands of shared colors, while irrational sets stay at the floor. A thermal gradient across the cluster acts like a second, unlocked error (swept 0.01-1 K, needs_measurement).
- **52b gravity: orientation-independent.** Shift g*h/c^2 = 1.09e-16 per metre (1.1e-17 over 10 cm), about 1e-10-2e-10 of one linewidth; around a closed loop the net is exactly zero (conservative field). Loss (absorption, scattering, bend, wall leak) does not depend on momentum or up/down. Vertical vs horizontal: same. Longer loops do not hold longer (hold depends on loss per metre, not length) and they add resonances (more shared colors). Gentler bends (larger radius) do help, but that is geometry, not gravity.
- **52c magnets: the fixed magnet beats the spinning pin. An isolator gives one-way entry but does not hold light by itself, so the door is still needed.** Put the garnet in each loop's feed, never inside the loop (inside, the hold drops from 351 ns to 35 ps at 1550 nm, and to below 1 ps in the visible).

## Test 52, Frame A: Test 49 scorer (same loader/scorer, 2000 resonances, finesse 3000) + 3-/4-loop + four-wave mixing
| set | shared (Test 49 scorer) | random expectation | ratio to random | pairs (both-linewidth) | 3-loop | 4-loop | FWM 2fa-fb landing | FWM fa+fb-fc landing |
|---|---|---|---|---|---|---|---|---|
| identical | 41979 | 28 | 1500.00 | 41979 | 4664 | 3498 | 49.540% | 66.420% |
| plain integer steps | 26114 | 73 | 355.63 | 51974 | 6663 | 3498 | 21.825% | 13.090% |
| Fibonacci | 23834 | 143 | 167.25 | 47976 | 4664 | 3498 | 11.810% | 4.220% |
| golden-ratio steps (the, baseline) | 131 | 134 | 0.98 | 173 | 20 | 10 | 0.135% | 0.125% |
| Golomb-ruler lengths (eps=0.02) | 3884 | 35 | 112.07 | 4099 | 411 | 188 | 3.755% | 0.655% |
| sqrt of distinct primes | 39 | 47 | 0.83 | 47 | 0 | 0 | 0.105% | 0.070% |
| noble numbers | 24 | 31 | 0.76 | 23 | 0 | 0 | 0.075% | 0.140% |
| golden-scaled Golomb (phi^(g/4)) | 182 | 192 | 0.95 | 193 | 0 | 0 | 0.070% | 0.095% |
| improve-loop find: golden steps phi^(a k) a=0.25 | 25 | 39 | 0.64 | 24 | 0 | 0 | 0.065% | 0.095% |
Baseline check: golden steps give 131 on the Test 49 scorer, same as the main run.

## Improvement loop (start: the golden steps; walk family parameters, then a per-loop coordinate walk with spread capped at golden's 17.94)
| iter | family | parameter | score (pairs+3x3-loop+10x4-loop) | Test 49 shared | size spread |
|---|---|---|---|---|---|
| 1 | golden steps phi^(a k) | 0.25 | 24 | 25 | 2.06 |
| 2 | golden steps phi^(a k) | 0.5 | 65 | 48 | 4.24 |
| 3 | golden steps phi^(a k) | 0.75 | 92 | 68 | 8.72 |
| 4 | golden steps phi^(a k) | 1.25 | 306 | 209 | 36.93 |
| 5 | golden steps phi^(a k) | 1.5 | 677 | 351 | 76.01 |
| 6 | golden-scaled Golomb phi^(a g) | 0.05 | 37 | 38 | 1.82 |
| 7 | golden-scaled Golomb phi^(a g) | 0.1 | 44 | 47 | 3.33 |
| 8 | golden-scaled Golomb phi^(a g) | 0.15 | 77 | 77 | 6.08 |
| 9 | golden-scaled Golomb phi^(a g) | 0.2 | 115 | 112 | 11.09 |
| 10 | golden-scaled Golomb phi^(a g) | 0.3 | 336 | 311 | 36.93 |
| 11 | golden-scaled Golomb phi^(a g) | 0.4 | 1007 | 804 | 122.99 |
| 12 | Golomb eps | 0.005 | 1612 | 840 | 1.12 |
| 13 | Golomb eps | 0.01 | 2262 | 1255 | 1.25 |
| 14 | Golomb eps | 0.03 | 3342 | 1792 | 1.75 |
| 15 | Golomb eps | 0.05 | 14502 | 5684 | 2.25 |
| 16 | Golomb eps | 0.1 | 29450 | 11969 | 3.50 |
| 17 | Golomb eps | 0.2 | 50150 | 14945 | 6.00 |
| 18 | sqrt primes scaled | 0.25 | 30 | 29 | 1.71 |
| 19 | sqrt primes scaled | 0.75 | 70 | 58 | 4.98 |
| 20 | sqrt primes scaled | 1.0 | 45452 | 12290 | 8.50 |
| 21 | sqrt primes scaled | 1.5 | 255 | 179 | 24.78 |
| 22 | noble^a | 0.5 | 28 | 29 | 1.15 |
| 23 | noble^a | 2 | 49 | 48 | 1.77 |
| 24 | noble^a | 3 | 56 | 60 | 2.35 |
| 25 | noble^a | 4 | 51 | 49 | 3.13 |
| 49 | coordinate walk pass 1 | [1.0, 1.12784, 1.27202, 1.43463, 1.61803, 1.82488, 2.05817] | 24 | | |
Converged: the coordinate walk found no change. Ratios: 1.0000, 1.1278, 1.2720, 1.4346, 1.6180, 1.8249, 2.0582 (phi^(k/4): golden kept, quarter steps).

## Test loop, Frame B: realistic visible band (400-700 nm), SiN loops, 1 mm reference, equal total coil length, finesse 3000; pairs shared (mean of Monte-Carlo trials)
| set | design (no error) | fab worst (28 nm width sigma), no lock | fab mid (2 nm), no lock | fab best (0.6 nm, within one chip), no lock | fab any, locked (0.5 linewidth) | locked + gradient 1 K | locked + gradient 0.1 K | locked + gradient 0.01 K |
|---|---|---|---|---|---|---|---|---|
| identical | 46368 | 29.8 | 5.2 | 552 | 43898.8 | 0 | 1472 | 16898 |
| plain integer steps | 14352 | 28.5 | 23 | 12.5 | 9940.2 | 108.7 | 1171.3 | 6919.3 |
| Fibonacci | 7007 | 26.8 | 22.2 | 13.5 | 6556.2 | 98.3 | 962 | 5023.3 |
| golden-ratio steps (the, baseline) | 28 | 31 | 27 | 29.2 | 29.5 | 25 | 27.7 | 33 |
| Golomb-ruler lengths (eps=0.02) | 3698 | 35 | 31.2 | 26.2 | 2769.8 | 23.3 | 69 | 896.7 |
| sqrt of distinct primes | 26 | 35.2 | 36.5 | 27.2 | 26.5 | 34.3 | 35.3 | 29 |
| noble numbers | 30 | 29.8 | 29 | 27.5 | 27.8 | 29 | 33 | 28 |
| golden-scaled Golomb (phi^(g/4)) | 34 | 29.2 | 31.5 | 26.5 | 32.8 | 31.7 | 31.3 | 34.7 |
| improve-loop find: golden steps phi^(a k) a=0.25 | 32 | 26.5 | 34 | 29.2 | 32 | 27.3 | 31.7 | 31 |
3-loop / 4-loop, design vs locked: identical 5152/3864 -> 5132/3785; Fibonacci 681/511; golden 3/2 -> 3.5/1.5; primes, noble, golden-scaled Golomb, golden quarter-steps 0/0. Four-wave-mixing landing: identical about 37-50%, Fibonacci about 7-12%, irrational sets about 0.07-0.13% (the random level).
Worst / mid / best (fab tolerance): worst 28 nm width sigma (wafer scale, SiN rings, Opt. Express doi 10.1364/oe.489164), mid 2 nm (chip to chip), best 0.6 nm (within one chip) (193 nm lithography figures cited in Open-Photonics ch. 38); SiN strip sensitivity dn_eff/dW 1.05e-4 per nm, n_g 2.061 (Open-Photonics Table 38.2). Shift at mid = 1238 linewidths. Thermal: dn/dT Si3N4 2.45e-5 /K (handbook); gradient across the mat not measured, so it is swept 0.01 / 0.1 / 1 K (needs_measurement).

## Hybrid: sizes + per-color pattern walls (loop is high-Q only inside its own wall stopband; 7 colors evenly spaced in frequency)
| set | wall pair (stopband) | shared, design | shared, locked | shared, fab mid unlocked | 3-loop locked | FWM 2fa-fb landing, locked |
|---|---|---|---|---|---|---|
| golden-ratio steps (the, baseline) | gel (1.35/1.50) (6.7%) | 0 | 0 | 0 | 0 | 0.0067% |
| golden-ratio steps (the, baseline) | SiO2/Si3N4 (1.45/2.0) (20.4%) | 2 | 2.7 | 2 | 0 | 0.0250% |
| golden-ratio steps (the, baseline) | SiO2/TiO2 (1.45/2.4) (31.7%) | 7 | 5 | 5.3 | 0.3 | 0.0250% |
| sqrt of distinct primes | gel (1.35/1.50) (6.7%) | 0 | 0 | 0 | 0 | 0.0050% |
| sqrt of distinct primes | SiO2/Si3N4 (1.45/2.0) (20.4%) | 3 | 1.7 | 1.7 | 0 | 0.0183% |
| sqrt of distinct primes | SiO2/TiO2 (1.45/2.4) (31.7%) | 7 | 7.3 | 10 | 0 | 0.0333% |
| identical | gel (1.35/1.50) (6.7%) | 0 | 0 | 0 | 0 | 10.6767% |
| identical | SiO2/Si3N4 (1.45/2.0) (20.4%) | 3131 | 2750 | 164.7 | 396.7 | 10.1100% |
| identical | SiO2/TiO2 (1.45/2.4) (31.7%) | 8422 | 5928 | 2.3 | 1514.3 | 12.8000% |
| improve-loop find: golden steps phi^(a k) a=0.25 | gel (1.35/1.50) (6.7%) | 0 | 0 | 0 | 0 | 0.0117% |
| improve-loop find: golden steps phi^(a k) a=0.25 | SiO2/Si3N4 (1.45/2.0) (20.4%) | 2 | 1 | 2 | 0 | 0.0133% |
| improve-loop find: golden steps phi^(a k) a=0.25 | SiO2/TiO2 (1.45/2.4) (31.7%) | 7 | 7 | 5 | 0 | 0.0333% |
Gel walls give 0 shared even for identical loops (bands do not overlap), but identical loops still land about 10% of four-wave-mixing products on another loop; irrational sizes cut that about 1,000x. So walls + irrational sizes is the pair that wins on all four counts.

## Cost, complexity, footprint (proxies; real mask/process cost needs_measurement)
| set | distinct coil designs | size spread max/min | total length if smallest = 1 | largest coil at equal total length | smallest coil at equal total length |
|---|---|---|---|---|---|
| identical | 1 | 1.00 | 7.0 | 1.00 | 1.000 |
| plain integer steps | 7 | 7.00 | 28.0 | 1.75 | 0.250 |
| Fibonacci | 7 | 21.00 | 53.0 | 2.77 | 0.132 |
| golden-ratio steps (the, baseline) | 7 | 17.94 | 45.4 | 2.77 | 0.154 |
| Golomb-ruler lengths (eps=0.02) | 7 | 1.50 | 8.6 | 1.22 | 0.812 |
| sqrt of distinct primes | 7 | 2.92 | 13.5 | 1.51 | 0.519 |
| noble numbers | 7 | 1.33 | 7.9 | 1.17 | 0.883 |
| golden-scaled Golomb (phi^(g/4)) | 7 | 20.24 | 51.9 | 2.73 | 0.135 |
| improve-loop find: golden steps phi^(a k) a=0.25 | 7 | 2.06 | 10.3 | 1.39 | 0.677 |
- Golden steps span 17.9x: at the same total length the smallest coil is 0.15 of the reference, which pushes toward the bend-loss limit and takes the most footprint. Golden quarter-steps span 2.06x and noble numbers 1.33x: both are more compact and easier to fit and wind.
- Every non-identical set needs 7 coil designs; identical needs 1 (cheapest) but is worst on every count unless gel walls are added, and even then it fails on four-wave mixing.
- Every set needs a per-loop lock after fabrication (the fab shift is about 1,240 linewidths), so the lock is a cost shared by all sets. Gel-pair walls are an extra patterned layer (needs_measurement).

## Test 52b: gravity / vertical "lower and longer" loops
- Gravitational frequency shift g*h/c^2: 1.091e-16 per metre (g 9.80665, c 2.998e8). Over 1 mm: 1.1e-19; over 10 cm: 1.1e-17.
- One linewidth (finesse 3000, modes 2944-5153 in the 1 mm SiN loop) is 6.5e-08-1.1e-07 of the frequency. So 10 cm of height is 9.6e-11-1.7e-10 of a linewidth.
- Closed loop: light going down gains what it loses coming back up, so the net per round trip is 0 (conservative field). Light does not lose momentum to friction. Its loss comes from absorption, scattering, bend radiation and wall leak, and none of these depends on direction relative to gravity.
- Vertical vs horizontal orientation: same hold and same shared-color counts (orientation-independent). Longer loops: the hold time is unchanged (depends on loss per metre; Si3N4 0.060 dB/m -> 351 ns either way), and they add resonances, so more shared colors at fixed finesse. A larger bend radius helps only where a bend is near its critical radius (Test 48), which is a geometry effect.

## Test 52c: per-loop magnets for an all-in-one you can carry
| option | entry back-leak | effect on hold | size / weight / portability | verdict |
|---|---|---|---|---|
| (a) spinning pin or diode per loop | makes a field only if the pin is magnetized; a rotating field flips the Faraday / nonreciprocal sign each half turn, so one-way action averages out | none useful; vibration from the motor shakes loop lengths (moves locks) | needs a motor, power and bearings per loop; wear | worst: no steady one-way effect, moving parts |
| (b) fixed tiny permanent magnet (NdFeB) + magneto-optic garnet in each loop's feed | isolation 32 dB at 2.3 dB loss (best: Ce:YIG on Si microring, 1555 nm, Huang/Pintus et al. OFC 2016) / 19.5 dB at 18.8 dB loss (worst: Bi et al. 2011); bulk YIG at 1300 nm: 33 dB, 1.4 dB (IEEE TMAG 1984) | none if the garnet stays in the feed; if placed inside the loop: 351 ns -> 3.512537734269888e-11 (Ce:YIG 60 dB/cm, 100 um = 45 deg at 4500 deg/cm, 1 mm loop) | passive, no power; NdFeB about 7.5 mg per mm^3 (handbook density); portable | best for near-IR loops; in the visible, garnets absorb 1100-5000 /cm near 633 nm and are near-opaque below 500 nm, so blue-green loops cannot use them |
| (c) one shared magnet + one garnet at the entry tip | same isolation figures, once for the shared entry | none (outside loops) | lightest: one magnet, one garnet | mid: simplest, but only for colors the garnet passes; all colors meet at the tip, so visible colors are absorbed |
- Visible-band garnet inside a loop: hold about 9.706344970966108e-14-4.4119706646925873e-13 (Bi-substituted iron garnet films, 1100-5000 /cm near 633 nm). Public option with no permanent magnet: a current-driven on-chip coil (Huang/Pintus 2016), which needs power.
- Honest limit: an isolator only makes travel one-way at the entry. It does not hold light by itself (Test 16-19: a passive structure cannot hold light it let in without a time-varying door). So the gated door is still needed. The magnet makes the entry cut back-leak while the door is open.

## Prior-art facts (generic terms; facts only)
- Unequal (Golomb-ruler) channel spacing to keep four-wave-mixing products off the channels: public since 1994-95 (Forghieri, Tkach, Chraplyvy, IEEE PTL / JLT; US 5,546,210, AT&T, granted 1996).
- Ring resonators with non-integer, including irrational, circumference ratios: US 2021/0384693 A1 (tunable laser, three or more rings, claims 4-5: ratio with two or more decimal digits or irrational). Vernier multi-ring filters with different radii are widely public (US 7,389,028; EP 1699119; Opt. Eng. 2007).
- Fibonacci / quasi-periodic ring arrays: Opt. Express 17, 5176 (2009); EPJ B (2005) (already in the Test 49 sources). Two-ring optical buffer with integer ratio 2m: US 8,081,852.
- WDM demux feeding wavelength-specific microresonator buffers: US 7,313,329 (main run).
- Not found in this short search: per-color pattern-walled loops in one gel mat, sized by golden quarter-steps (or another irrational set), meeting at one shared reverse-prism entry, with per-loop locks, aimed at holding light. Not found does not mean it does not exist; a full search is needed before any claim of novelty.

## Checks
- Baseline reproduced: golden 131 on the Test 49 scorer: PASS
- Rational sets regain coincidences under lock; irrational sets stay at the random floor: PASS (see Frame B table)
- All numbers are from cited sources or computed from them; the thermal gradient is a sweep (needs_measurement); no claim text; private items not read.
