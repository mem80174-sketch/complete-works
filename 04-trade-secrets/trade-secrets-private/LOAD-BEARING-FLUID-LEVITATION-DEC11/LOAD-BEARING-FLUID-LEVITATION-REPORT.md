# Load-Bearing Core: Zero-Contact Fluid and Field Levitation (ref-item)

PRIVATE - TRADE SECRET - DO NOT SHARE.. Idea source: project (float the core on a fluid that repels, water or superfluid, and ionize or DC / AC charge the inner walls), plus the Switchoff Bat Phone / 3rd phone upgrade and the "Pasta-Maker" micro-strand extrusion idea (Dec 11, 2026).

Every number is tagged: [PUBLISHED] recalled literature value (re-verify before citing), [MODELED] simulation output, [DERIVED] closed form from stated inputs, [ASSUMED] input chosen for this run. Figures are printed to 6 significant digits; the full-precision values are in results/sim_fluid_levitation_core.json. All results are paper models that need hardware prototyping, bench tests and red-teaming.

## 0. Anchors and method

- Wave-3 anchors [MODELED, Wave 3]: aerogel band mean -106.926 dB / worst -44.3275 dB, SF 0.01, impact 303592 N; nanolattice gel phi 0.002 + QZS q 0.005: -83.2222 / -27.5387 dB, SF 6 (gap 16.7888 dB worst).
- The Wave-3 stack model was copied and re-run here. Reproduction [MODELED]: aerogel -106.926 / -44.3275 dB, nanolattice QZS -83.2222 / -27.5387 dB (matches Wave 3 to its printed digits).
- Stack metric: same 1-D compressional soil-to-steel stack, 20 Hz to 5 kHz, 160 log points; both soft layers are replaced by the levitation gap (a massless areal spring, or a fluid layer, or both in parallel). The spring stiffness at the 1 MPa design load [ASSUMED, Wave 3] is s = (P/g)(2 pi f0)^2 [DERIVED].
- SDOF metric: payload on the levitation spring, |(1+j eta)/(1-(f/f0)^2+j eta)| over the same band [DERIVED]. It is listed beside the stack metric because the stack metric does not include the payload mass.
- Load safety factor (SF) = what the mechanism can hold per area / 1 MPa.

Key reading [DERIVED]: in the stack metric the aerogel acts as an areal spring of 181818 N/m3. Any linear spring that holds 1 MPa that softly has payload f0 = 0.202884 Hz (eta 0.05) and a static sag of 6.03485 m. So no linear support, fluid or field, beats aerogel by itself. Only a quasi-zero-stiffness (QZS) support, soft for motion but still holding the static load, gets there. Field levitation pairs well with QZS because it has no contact and no solid path.

## 1. Diamagnetic levitation (water, pyrolytic graphite, bismuth, PM float with diamagnetic stabilizing)

chi (SI volume) [PUBLISHED approx]: water -9.05e-6, pyrolytic graphite (perpendicular) -4.5e-4, bismuth -1.66e-4. Floating condition: B dB/dz = mu0 rho g / |chi| [DERIVED]. Max lift pressure with field B under the lower face and about 0 above it: |chi| B^2 / (2 mu0) [DERIVED bound].

| material | B dB/dz to float itself (T2/m) | B to hold a 1 MPa core (T) | lift at 1.4 T Halbach (Pa / SF) | lift at 16 T (Pa / SF) | lift at 45.5 T (Pa / SF) |
|---|---|---|---|---|---|
| bismuth | 726.041 [DERIVED] | 123.046 [DERIVED] | 129.457 / 0.000129457 | 16908.6 / 0.0169086 | 136739 / 0.136739 |
| pyrolytic_graphite_perp | 60.2477 [DERIVED] | 74.7332 [DERIVED] | 350.937 / 0.000350937 | 45836.6 / 0.0458366 | 370677 / 0.370677 |
| water | 1358.98 [DERIVED] | 526.982 [DERIVED] | 7.05773 / 7.05773e-06 | 921.825 / 0.000921825 | 7454.72 / 0.00745472 |

Field notes: 1.4 T NdFeB Halbach surface, 0 W [ASSUMED achievable]; 16 T is the Berry and Geim frog field in a resistive Bitter magnet (a few MW of power) [PUBLISHED approx]; 45.5 T is the highest DC field reported (NHMFL 2019 test coil) [PUBLISHED approx]. A 1 MPa graphite core would need 74.7332 T [DERIVED], water 526.982 T, which is beyond any magnet built.

PM float with diamagnetic stabilizing: a 1.2 T permanent-magnet pair can push 572958 Pa [DERIVED bound], but Earnshaw makes it unstable in at least one axis. Graphite plates (1.4 T) restore stability only while their stiffness beats the PM negative stiffness. With a decay-length ratio of 10 [ASSUMED] the stable load is 3509.37 Pa, SF 0.00350937 [DERIVED].

Isolation: a field that falls off as exp(-z/lambda) gives f0 = sqrt(2 g / lambda) / (2 pi) for ANY material [DERIVED], so diamagnetic floats are stiff:

| decay length | f0 Hz [DERIVED] | stack mean / worst dB [MODELED] | SDOF mean / worst dB [MODELED] |
|---|---|---|---|
| 0.002m | 15.7609 | -19.0848 / -12.3222 | -51.4755 / 4.28881 |
| 0.01m | 7.04848 | -31.8114 / -12.8331 | -65.9718 / -16.965 |
| 0.05m | 3.15218 | -50.3803 / -14.497 | -80.0349 / -31.8779 |

Reading: diamagnetism gives a stable float with no contact, but its SF is far too low (graphite on a Halbach array is 0.000350937), and its plain stiffness puts the worst band at -12.3222 to -14.497 dB, behind the -27.5387 dB nanolattice QZS anchor.

## 2. Ferrofluid, superconducting, and "float on water"

- Ferrofluid second-order buoyancy: pressure bound Ms B = 38400 Pa (Ms 32000 A/m, B 1.2 T [ASSUMED]), SF 0.0384 [DERIVED]. It is stable with no Earnshaw problem, but the magnet rides on liquid. As an enclosed 0.55 m fluid layer: stack -11.077 / -6.53832 dB, f0 24.231 Hz, SDOF mean -42.8042 / worst 29.1376 dB [MODELED].
- Float on water, enclosed: stack -11.1477 / -5.22147 dB, f0 31.5218 Hz [MODELED/DERIVED]. Float on water, free surface: vertical transmissibility 1 (0 dB) [DERIVED]. When the floor accelerates, the pool acts like a pool in stronger gravity and the floating body rides along with it, as long as the water wavelength (74.2363 m at 20 Hz) is much longer than the depth. Holding 1 MPa by buoyancy needs a 102.176 m draft [DERIVED]. Water does help horizontally (no shear path apart from viscosity and waves).
- Superconducting bearings: YBCO bulk + PM at 77 K holds 100000 Pa [ASSUMED], SF 0.1. Trapped-field magnets at 50 K: 3 T bound 3.58099e+06 Pa, usable at 0.3 utilization 1.0743e+06 Pa, SF 1.0743; 5 T usable 2.98416e+06 Pa, SF 2.98416 [DERIVED from ASSUMED B and utilization]. The record trapped field is 17.6 T in bulk GdBCO at 26 K (Durrell 2014) [PUBLISHED approx]. Cryo at 77 K: 2 W/m2 leak x 15 W/W = 30 W/m2 at the wall [ASSUMED/DERIVED].

| SC spring f0 (eta 0.01) | stack mean / worst dB [MODELED] | SDOF mean / worst dB [MODELED] |
|---|---|---|
| f0_0.5Hz | -103.861 / -21.1984 | -112.04 / -64.0765 |
| f0_1Hz | -82.3668 / -18.0448 | -99.9975 / -52.019 |
| f0_3Hz | -51.6574 / -16.4898 | -80.8964 / -32.7583 |

## 3. DC / AC electrostatic, ionized-wall, EDS and MHD

| gap medium | eps_r | E_bd V/m | max pressure Pa [DERIVED] | SF | Joule W/m2 per 1 mm gap at E_bd [DERIVED] |
|---|---|---|---|---|---|
| air_1atm | 1 | 3e+06 [ASSUMED/PUBLISHED approx] | 39.8438 | 3.98438e-05 | 0 |
| deionized_water_pulsed_us | 80 | 3e+07 [ASSUMED/PUBLISHED approx] | 318751 | 0.318751 | 4.95e+06 |
| tap_water | 80 | 3e+07 [ASSUMED/PUBLISHED approx] | 318751 | 0.318751 | 4.5e+10 |
| transformer_oil | 2.2 | 1e+07 [ASSUMED/PUBLISHED approx] | 973.961 | 0.000973961 | 0.1 |
| vacuum_mm_gap | 1 | 3e+07 [ASSUMED/PUBLISHED approx] | 3984.38 | 0.00398438 | 0 |

- Holding 1 MPa across a vacuum gap needs E = 4.7527e+08 V/m [DERIVED], about 15.8423 times the 3e+07 V/m mm-gap vacuum breakdown [ASSUMED]. Water (eps_r 80) reaches 318751 Pa only under microsecond pulses; deionized water dissipates 4.95e+06 W/m2 in a 1 mm gap and tap water 4.5e+10 W/m2 [DERIVED], so a charged "float on water" wall boils its own fluid. Static charge float is unstable (Earnshaw), so it needs active feedback or AC. Active electrostatic at a 1 Hz controller f0 [ASSUMED]: stack -82.3668 / -18.0448 dB [MODELED], with the sensor noise floor not modeled.
- AC eddy-current (EDS) repulsion over an aluminum plate: plate loss = pressure x omega x skin depth [DERIVED]. At 1 MPa it costs 3.64179e+06 W/m2 at 50 Hz and 1.62866e+07 W/m2 at 1 kHz (B peak 2.242 T); at 10 kPa it costs 36417.9 W/m2 at 50 Hz. Coil copper loss comes on top. Isolation with a 0.02 m decay: f0 4.98403 Hz, stack -39.26 / -14.2023 dB [MODELED].
- MHD J x B lift for 1 MPa over 0.1 m of fluid: seawater at 1 T needs J 1e+07 A/m2 and dissipates 2e+12 W/m2; galinstan at 5 T dissipates 115607 W/m2 [DERIVED]. The core still rests on fluid pressure, so compressional waves pass: galinstan layer stack -20.7935 / -0.652726 dB [MODELED].

## 4. Superfluid He-4 (< 2.17 K) and hybrid wall stacks

- He-4 at about 1.5 K: rho 145 kg/m3, first sound 238 m/s [PUBLISHED approx], giving Z = 34510 Pa s/m and K = 8.21338e+06 Pa [DERIVED]. Lambda point 2.17 K [PUBLISHED]. It solidifies near 2.5 MPa [PUBLISHED approx], so 1 MPa keeps it liquid. Linear static strain at 1 MPa is 0.121753 [DERIVED]; sound speed rises with pressure and is held constant here [ASSUMED].
- Shear (horizontal) waves: the superfluid part has zero viscosity, and normal-fluid viscosity 1.3e-06 Pa s [ASSUMED] couples through the gap. Fluid shear path at a 1 mm gap: mean -223.854 / worst -199.875 dB; at 10 mm: -243.854 / -219.875 dB [DERIVED]. Any lateral guide spring or service line takes over long before that.
- Compressional (P) waves still pass. Single-interface power transmission [DERIVED]:
  - concrete (Z 8.48528e+06): -17.9219 dB per interface, -35.8437 dB for two interfaces (incoherent)
  - steel (Z 3.96232e+07): -24.587 dB per interface, -49.174 dB for two interfaces (incoherent)
  - water (Z 1.48176e+06): -10.5077 dB per interface, -21.0154 dB for two interfaces (incoherent)
- He-4 bulk fill (0.55 m) carrying 1 MPa: f0 1.92602 Hz [DERIVED]; stack -37.8833 / -12.1423 dB; SDOF -88.6061 / -40.5739 dB [MODELED]. He-4 is soft enough to act like a liquid gas spring, but the stack worst band is set by the core layers between the fills.
- Cryo below 2.17 K: Carnot at 1.8 K is 165.667 W/W [DERIVED]; at 1000 W/W [ASSUMED plant] and a 0.1 to 1 W/m2 leak, the wall power is 100 to 1000 W/m2.

Hybrids [MODELED]:

| hybrid | stack mean dB | stack worst dB |
|---|---|---|
| enclosed_He4_film_1mm_plus_SC_f0_1Hz | -13.4961 | -11.3151 |
| vacuum_SC_1Hz_with_steel_service_flank_0.0001 | -48.0113 | -18.0436 |
| vacuum_SC_1Hz_with_steel_service_flank_1e-05 | -54.4411 | -18.0447 |
| vacuum_SC_1Hz_with_steel_service_flank_1e-06 | -60.2991 | -18.0448 |
| vacuum_gap_plus_SC_f0_1Hz | -82.3668 | -18.0448 |
| vacuum_gap_plus_air_vessel_QZS_0.5Hz | -103.954 | -32.1168 |
| vacuum_gap_plus_air_vessel_QZS_1Hz | -82.4567 | -26.9835 |

An enclosed He-4 film filling the magnetic gap adds 8.21338e+09 N/m3 of bulk stiffness in parallel [DERIVED] and pulls the worst band to -11.3151 dB. A vacuum gap is the better gap; the He-4 belongs in a vented bath or as a shear-only layer.

## 5. Magnetic QZS in a vacuum gap (field levitation + negative-stiffness magnets): the route that closes the gap

An SC or trapped-field bearing holds the static load. Negative-stiffness magnets cancel most of its stiffness, so the tangent f0 drops while the load stays held, with no static sag (unlike a linear spring). Eddy-current damping sets eta [ASSUMED].

| f0 Hz | eta | stack mean dB | stack worst dB | SDOF worst dB | sag a LINEAR spring would need (m) |
|---|---|---|---|---|---|
| 0.05 | 0.05 | -184.978 | -114.081 | -104.072 | 99.3621 [DERIVED] |
| 0.05 | 0.2 | -184.659 | -113.763 | -103.912 | 99.3621 [DERIVED] |
| 0.07 | 0.05 | -173.242 | -101.875 | -98.2263 | 50.695 [DERIVED] |
| 0.07 | 0.2 | -172.923 | -101.559 | -98.0668 | 50.695 [DERIVED] |
| 0.15 | 0.05 | -146.37 | -70.2377 | -84.9862 | 11.0402 [DERIVED] |
| 0.15 | 0.2 | -146.057 | -70.0988 | -84.8267 | 11.0402 [DERIVED] |
| 0.1 | 0.05 | -160.747 | -88.274 | -92.0301 | 24.8405 [DERIVED] |
| 0.1 | 0.2 | -160.429 | -87.9709 | -91.8706 | 24.8405 [DERIVED] |
| 0.2 | 0.05 | -135.775 | -46.8473 | -79.9883 | 6.21013 [DERIVED] |
| 0.2 | 0.2 | -135.549 | -52.3894 | -79.8288 | 6.21013 [DERIVED] |
| 0.3 | 0.05 | -120.976 | -36.5516 | -72.9436 | 2.76006 [DERIVED] |
| 0.3 | 0.2 | -120.995 | -47.426 | -72.7841 | 2.76006 [DERIVED] |
| 0.5 | 0.05 | -103.954 | -32.1168 | -64.0661 | 0.993621 [DERIVED] |
| 0.5 | 0.2 | -104.007 | -43.1473 | -63.9066 | 0.993621 [DERIVED] |
| 1 | 0.05 | -82.4567 | -26.9835 | -52.0086 | 0.248405 [DERIVED] |
| 1 | 0.2 | -82.5428 | -37.1827 | -51.8491 | 0.248405 [DERIVED] |

- Crossover to the aerogel worst band (-44.3275 dB) [MODELED]: f0 0.202884 Hz at eta 0.05, f0 0.435014 Hz at eta 0.2. Damping matters because the worst band is a stack resonance between the two gaps.
- f0 0.2 Hz, eta 0.2: worst -52.3894 dB (8.06192 dB past aerogel, 24.8507 dB past the nanolattice QZS anchor); f0 0.15 Hz: worst -70.0988 dB; f0 0.1 Hz: worst -87.9709 dB [MODELED]. Load comes from the trapped-field SC (SF 1.0743 at 3 T, 0.3 utilization).
- Flanking through service lines (steel bridging, Wave-3 column model) on the f0 0.15 Hz, eta 0.2 core [MODELED]:
  - area fraction 0.0001: mean -52.3098 / worst -52.2351 dB
  - area fraction 1e-05: mean -62.2949 / worst -61.6387 dB
  - area fraction 1e-06: mean -72.1845 / worst -68.0536 dB
  - area fraction 1e-07: mean -81.751 / worst -69.8452 dB

Impact, 10 kg at 10 m/s onto a 1 m2 floated core at design load [ASSUMED]; support force = M w0 v_core [DERIVED] (a different model from the Wave-3 series-stack impact):

| case | core excursion m | gap m [ASSUMED] | bottoms out | support peak N |
|---|---|---|---|---|
| He4_bulk_f0_1.926Hz | 8.10286e-05 | 0.05 | False | 1210.03 |
| SC_f0_0.5Hz_gap2mm | 0.000312125 | 0.002 | False | 314.128 |
| SC_f0_1Hz_gap2mm | 0.000156062 | 0.002 | False | 628.257 |
| air_vessel_f0_1Hz_gap20mm | 0.000156062 | 0.02 | False | 628.257 |
| diamag_f0_15.76Hz_gap0.5mm | 9.90188e-06 | 0.0005 | False | 9901.88 |

## 6. Summary versus the Wave-3 anchors (worst band is the honest figure)

| concept | worst dB | mean dB | SF at 1 MPa | power / field cost |
|---|---|---|---|---|
| Wave-3 aerogel (anchor) | -44.3275 | -106.926 | 0.01 | passive |
| Wave-3 nanolattice QZS (anchor) | -27.5387 | -83.2222 | 6 | passive |
| diamagnetic graphite on 1.4 T Halbach (lambda 10 mm) | -12.8331 | -31.8114 | 0.000350937 | 0 W, 1.4 T |
| ferrofluid enclosed | -6.53832 | -11.077 | 0.0384 | 1.2 T magnet |
| float on water, enclosed / free surface | -5.22147 / 0 (SDOF) | -11.1477 | buoyancy needs 102.176 m draft | none |
| SC bearing f0 1 Hz, eta 0.01 | -18.0448 | -82.3668 | 0.1 (YBCO 77 K) to 1.0743 (3 T trapped) | 30 W/m2 at 77 K |
| electrostatic vacuum, active 1 Hz | -18.0448 | -82.3668 | 0.00398438 | breakdown-capped |
| AC EDS on Al, 50 Hz | -14.2023 | -39.26 | 1 at 3.64179e+06 W/m2 | 2.242 T peak |
| MHD galinstan layer | -0.652726 | -20.7935 | 1 at 115607 W/m2 (5 T) | 5 T |
| He-4 bulk fill 0.55 m | -12.1423 | -37.8833 | liquid to about 2.5 MPa | 100 to 1000 W/m2 |
| vacuum gap + air-vessel QZS 0.5 Hz, eta 0.05 | -32.1168 | -103.954 | gas-spring rated [ASSUMED] | compressor top-up |
| vacuum gap + magnetic QZS 0.2 Hz, eta 0.2 | -52.3894 | -135.549 | 1.0743 (3 T trapped SC) | 30 W/m2 at 77 K class |
| vacuum gap + magnetic QZS 0.15 Hz, eta 0.2 | -70.0988 | -146.057 | 1.0743 | same |

Note: the 50 K trapped-field cryo cost was not modeled separately; the 30 W/m2 figure is the 77 K estimate, and 50 K will cost more.

## 7. Switchoff upgrade: Bat Phone in the vault + 3rd phone

Paths: P1 physical analog switch / breaker; P2 primary phone 2-way; P3 primary phone 3-intent lock-screen pad; P4 email / fax out of band; P5 dead-man missed check-in (all as Wave 3) + P6 Bat Phone locked in the vault (works only when the owner is on site: availability 0.98 given on site, spoof 1e-5 [ASSUMED]) + P7 3rd phone. P7 has two variants: carried on the owner (availability 0.97, spoof 1e-4, lost along with the primary phone 30 pct of the time [ASSUMED]) or held off site by a trusted person, company, or authorities (availability 0.9, spoof 5e-4 [ASSUMED]). Common causes: P1 and P6 share "owner on site" (0.5 [ASSUMED]); P2 and P3 share the primary phone (0.95, Wave 3).

Wave-3 reproduction [MODELED]: 2-of-5 owner stop 0.997175, spoof 2.50815e-06; primary phone lost 0.945. With the dead-man override counted as a lone stop vote, the 2-of-5 spoof becomes 0.000502507.

| rule | owner stop normal | owner stop, primary phone lost | spoof (k votes) | spoof with dead-man override | owner unavailable 5 pct strict | with dead-man override | override + trustee may stop |
|---|---|---|---|---|---|---|---|
| 2_of_6 | 0.9972 | 0.94549 | 2.5351e-06 | 0.000502534 | 0.94734 | 0.99684 | 0.99684 |
| 2_of_7|offsite_trustee | 0.999697 | 0.994099 | 3.88756e-06 | 0.000503886 | 0.949712 | 0.999212 | 0.999662 |
| 2_of_7|on_person | 0.999105 | 0.982163 | 2.80559e-06 | 0.000502804 | 0.94915 | 0.99865 | 0.99865 |
| 3_of_7|offsite_trustee | 0.994583 | 0.900783 | 2.21679e-09 | 0.000500002 | 0.944854 | 0.994354 | 0.994804 |
| 3_of_7|on_person | 0.98991 | 0.801981 | 1.20313e-09 | 0.000500001 | 0.940415 | 0.989915 | 0.989915 |

Reading [MODELED]: the Bat Phone alone (2-of-6) moves phone-lost availability from 0.945 to only 0.94549, because it sits on site and shares the "owner on site" cause with the physical switch. The off-site 3rd phone is what closes the leftover: 2-of-7 (trustee) reaches 0.994099 phone-lost (+0.049099 over 0.945) and 0.999697 normal, at spoof 3.88756e-06. 3-of-7 cuts spoof to 2.21679e-09 but drops phone-lost availability to 0.900783. A dead-man override that can stop alone (safe direction) sets a spoof floor of about 5e-4 (the dead-man spoof). That is a nuisance safe-stop, for example from jamming the check-in, not an unsafe start.

## 8. "Pasta-Maker" piggyback extrusion (Wave-3 leftover: 0.507239 catch)

Model [ASSUMED]: a 1024-sample job at load 2.0 with a 0.5 piggyback (Wave 3). Each feature has AR(1) 0.95 drift (Wave-3 drift) plus white meter noise sd 0.3. Features (sensitivity, thermal tau): energy-per-op and current (1.0; current shares the energy rail, so it is one feature), heat (0.6, tau 30 samples), timing (0.8), memory (0.3). Job-model error is 0.01 shared plus 0.05 per strand; 1 in 16 strands is a canary with an exactly known budget. Every strand is bracketed by idle re-zero gaps (4 samples default). Detectors are the summed-strand z and the max-strand z, each at fq 0.005 (total 0.01), calibrated on genuine runs, with false rejects measured on fresh genuine runs. 3000 trials per case.

- Bulk reproduction (M 1, no gaps, energy only) [MODELED]: catch 0.503333 vs the Wave-3 derived 0.494503 (energy audit) and 0.507239 (with log, observers, probes).

| case | catch [MODELED] | false reject fresh genuine | latency ms | idle overhead |
|---|---|---|---|---|
| M128_uniform_amp0.5 | 1 | 0.00966667 | 1540 | 0.503906 |
| M128_uniform_amp0.5_gap1 | 1 | 0.0103333 | 1153 | 0.125977 |
| M128_uniform_amp0.5_gap2 | 1 | 0.00766667 | 1282 | 0.251953 |
| M16_uniform_amp0.5 | 0.711 | 0.012 | 1092 | 0.0664062 |
| M1_uniform_amp0.5 | 0.0323333 | 0.00566667 | 1032 | 0.0078125 |
| M1_uniform_amp0.5_no_gaps | 0.58 | 0.00733333 | 1024 | 0 |
| M256_concentrated_p0.0625_same_total | 1 | 0.00866667 | 2052 | 1.00391 |
| M256_concentrated_p0.25_same_total | 1 | 0.00833333 | 2052 | 1.00391 |
| M256_uniform_amp0.5 | 1 | 0.0166667 | 2052 | 1.00391 |
| M4_uniform_amp0.5 | 0.104 | 0.0116667 | 1044 | 0.0195312 |
| M64_concentrated_p0.0625_same_total | 1 | 0.011 | 1284 | 0.253906 |
| M64_concentrated_p0.25_same_total | 1 | 0.01 | 1284 | 0.253906 |
| M64_uniform_amp0.5 | 1 | 0.0106667 | 1284 | 0.253906 |
| M64_uniform_amp0.5_gap1 | 1 | 0.006 | 1089 | 0.0634766 |
| M64_uniform_amp0.5_gap2 | 1 | 0.00833333 | 1154 | 0.126953 |

Ultra-slow piggyback spread evenly across 128 strands (gap 4) [MODELED]; amplitude 0.05 is the same as splitting the Wave-3 payload across 10 jobs:

| amplitude | catch | false reject | with Wave-3 log + observers + probe layers (P_D) |
|---|---|---|---|
| 0.005 | 0.0136667 | 0.0106667 | 0.038517 |
| 0.01 | 0.015 | 0.0133333 | 0.0398167 |
| 0.02 | 0.0196667 | 0.012 | 0.0443658 |
| 0.05 | 0.103333 | 0.0163333 | 0.125925 |
| 0.1 | 0.503 | 0.00666667 | 0.515522 |
| 0.2 | 0.999333 | 0.0163333 | 0.99935 |

- With the Wave-3 layers kept (flag 0.0173333, mixed probe 0.008) [MODELED]: P_D at M 64 = 1, M 128 = 1, M 256 = 1, vs Wave-3 0.507239.
- Where the gain comes from: frequent idle re-zero references remove the slow drift that hides a bulk piggyback, and thinning is what makes frequent references possible. A single strand with re-zero only at its two ends does worse than no re-zero (0.0323333 vs 0.58), because a 1024-sample span decorrelates the drift. M 4 gives 0.104 and M 16 gives 0.711; from M 64 up, catch reaches 1 in these trials. Gap 1 at M 64 keeps catch 1 with 0.0634766 idle overhead.

## 9. Honest physics limits and leftovers to watch

1. No linear support (fluid, field, or gel) holding 1 MPa matches the aerogel worst band unless f0 <= 0.202884 Hz (eta 0.05), which means a 6.03485 m static sag. Only QZS tangent stiffness avoids the sag; QZS is tuned to one load and one temperature, and a load change raises f0 (the sweep shows 1 Hz giving worst -26.9835 dB at eta 0.05).
2. Floating on water gives 0 dB vertical isolation with a free surface (the body comoves) and only -5.22147 dB worst when enclosed; water still carries P-waves. Buoyancy at 1 MPa needs a 102.176 m draft.
3. Superfluid He-4 removes the shear path (-199.875 dB worst at 1 mm) but not compression: Z 34510 Pa s/m gives -24.587 dB per steel interface. An enclosed He-4 film in a magnetic gap pulls the worst band to -11.3151 dB. He-4 needs < 2.17 K at 100 to 1000 W/m2 of wall power, and it solidifies near 2.5 MPa.
4. Diamagnetic: SF 0.000350937 (graphite, 1.4 T) and the 1 MPa core needs 74.7332 T; stiffness f0 = sqrt(2 g / lambda) / (2 pi) regardless of material.
5. Electrostatic: vacuum breakdown caps at 3984.38 Pa (SF 0.00398438); water charge walls dissipate 4.95e+06 to 4.5e+10 W/m2 per mm; Earnshaw forbids a passive static float.
6. EDS and MHD reach 1 MPa only at 3.64179e+06 W/m2 (EDS 50 Hz) or 115607 W/m2 (galinstan 5 T); MHD still uses a fluid load path (-0.652726 dB worst).
7. Service-line flanking caps the 0.15 Hz magnetic QZS core: -52.2351 dB worst at 1e-4 steel area vs -70.0988 dB bare; keeping the cap below the aerogel line needs flexible or optical services at area fractions near 1e-6 (-68.0536 dB).
8. The trapped-field SC load capacity (SF 1.0743 at 3 T) rests on an ASSUMED 0.3 utilization and 50 K cooling whose power was not modeled; field decay (flux creep) and quench behavior are untested.
9. The 1-D stack is a plane-wave model; rocking modes, lateral guidance, and 3-D flanking are not modeled.
10. Switchoff: the Bat Phone only helps when the owner is on site (2-of-6 phone-lost 0.94549, a gain of 0.00049); the off-site trustee phone brings in an insider spoof term (5e-4 [ASSUMED]); the dead-man override sets a nuisance safe-stop floor of about 5e-4.
11. Pasta-Maker: an ultra-slow piggyback at amplitude 0.05 (the payload split across 10 jobs) is caught 0.103333; at 0.02 it is caught 0.0196667, about the false-alarm floor, because the shared job-model error (0.01 of load [ASSUMED]) is the same size. Closing it needs a tighter per-job budget model or a cross-job ledger. Idle re-zero overhead is 0.503906 at M 128, gap 4, and 0.0634766 at M 64, gap 1. The heat feature blurs inside strands shorter than its 30-sample time constant.

## 10. Files

- sims/sim_fluid_levitation_core.py (deterministic, Monte Carlo seed 5157; 157 and 1570 are listed in meta but unused; no clock reads)
- results/sim_fluid_levitation_core.json
- CHECKSUMS.txt

Verification: two separate runs of sims/sim_fluid_levitation_core.py gave the identical SHA-256 on results/sim_fluid_levitation_core.json: 11192d97eb532e2b007adb42db742478adb553ffcceb669f5603ad40d2af403f.
