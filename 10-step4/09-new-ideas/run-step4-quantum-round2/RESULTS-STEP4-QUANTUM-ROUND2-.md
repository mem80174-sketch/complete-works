# Step 4 Quantum Upgrades Round 2 + Domes All-Against-All Combine & Physics Report (-)

- **Date:** December 17, 2026 (PT)
- **Physics Suite:** (exit 0; all conservation & physics assertions passed)
- **Combine Engine:** 10-step4/09-new-ideas/run-step4-quantum-round2/step4/run_combine_quantum_r2_.py (3,105 items, 9,637,920 directed pairs, 0 skipped)
- **Methodology:** Honest first-order physics & Monte Carlo simulations (pointers, not proof; strict energy conservation; zero over-unity; conversion and storage losses counted throughout).

---

## Executive Summary: End-to-End Full-Stack Jump (Round 1 vs Round 2)

| System Metric | Round 1 Baseline | Round 2 Worst | **Round 2 Middle** | Round 2 Best | Net Improvement (Middle) |
|---|---:|---:|---:|---:|---|
| Single-Photon Collection (eta_c) | 45.00% | 83.06% | **92.11%** | 96.03% | **+47.11 pts (4.1901x 2-ph)** |
| Serrodyne 2-Photon Survival | 69.44% | 95.51% | **96.84%** | 97.43% | **+27.40 pts (1.3946x)** |
| Inter-Module Entanglement Rate | 16,880.66 Hz | 79,105.36 Hz | **98,639.56 Hz** | 107,863.22 Hz | **5.8433x (+81,758.90 Hz)** |
| Operating Temperature | 0.100 K (100 mK) | 4.0 K | **4.0 K** | 4.0 K | **40x warmer (no dilution fridge)** |
| Cryostat Unit Cost / Wall Power | $850,000 / 16.0 kW | $62,000 / 2.2 kW | **$62,000 / 2.2 kW** | $62,000 / 2.2 kW | **13.71x cheaper / 7.27x less power** |
| QEC Tier-1 Hit Rate (d=5, 9-Barrel) | 99.9840% | 100.0000% | **100.0000%** | 100.0000% | **0.0000% Tier-2 overflow** |
| Avg Decode Latency (d=5 / d=9) | 3.5609 ns / 3.6684 ns | 3.5506 ns | **3.5506 ns / 3.5509 ns** | 3.5506 ns | **Flat optical speed + 58% recycle** |
| 15-to-1 T-Gate Factory (d=5) | 539 qubits (SC) | 352 qubits | **352 qubits (Hex CC)** | 352 qubits | **34.69% qubits / 54.88% spacetime** |
| Q-FADING-NOISE-1 T2 / p_L Gain | 1.00x / 1.00x | 2.0409x / 2.68x | **6.1285x / 6.36x** | 18.9846x / 9.10x | **6.36x logical error drop** |
| 150 m Hex-Body Capsule Dome Cluster | N/A | 1,200 racks | **1,200 racks / 637.25 kW solar** | 1,200 racks | **30.002 dB FSO / 86 Gbps link** |

---

## Part 1: Upgrade #1 - Diamond Light-Trap Breakout (45.0% -> 92.11% Middle)

- **3D Monte Carlo Ray-Trace (200,000 isotropic dipole rays, diamond n = 2.417, critical angle theta_c = 24.4408 deg, normal Fresnel reflection 17.1965%):**
  - Bare planar diamond escape is only 3.5216% per face (7.0432% two-face), with 91.0340% of rays hitting total internal reflection (TIR).
  - **Mapped Snell TIR Bounce Zones (emitter depth z0 = 5.0 um):**
    - Zone 1 (near-critical 24.44-45.0 deg, r = 2.27-5.00 um): 20.2400% of emission.
    - Zone 2 (mid-TIR 45.0-68.0 deg, r = 5.00-12.38 um): 33.0925% of emission.
    - Zone 3 (shallow waveguide-trapped > 68.0 deg, sidewall r > 12.38 um): 37.7015% of emission.
  - All recapture calculations strictly respect conservation (eta_collection + eta_side_herald + loss = 1.0000; full-stack adds 1.97% middle side-herald tap on remaining unescaped photons).

| Extraction Architecture | Worst eta_c | **Middle eta_c** | Best eta_c | **2-Ph Mult vs R1** | Rate w/ R1 Serrodyne |
|---|---:|---:|---:|---:|---:|
| R1 Baseline (3D Cone-Funnel Manifold) | 45.00% | **45.00%** | 45.00% | **1.0000x** | 16,880.66 Hz |
| 1a. Concentric Bullseye Bragg Rings + Bottom Mirror | 70.31% | **78.33%** | 85.11% | **3.0302x** | 51,152.12 Hz |
| 1b. 1D Nanobeam Purcell Cavity on Pre-Stressed Arches | 69.64% | **81.63%** | 88.60% | **3.2910x** | 55,553.53 Hz |
| 1c. Carved Diamond SIL / Inverted Cone-Horn | 61.44% | **72.89%** | 81.51% | **2.6237x** | 44,289.45 Hz |
| 1d. R1 + 24.44 deg Snell Bounce-Mapped Deflector/Recapture | 70.30% | **78.00%** | 84.60% | **3.0044x** | 50,717.00 Hz |
| Hybrid 1c+1d (Carved SIL/Cone-Horn + Bounce-Mapped Recapture) | 75.32% | **85.36%** | 91.68% | **3.5982x** | 60,740.63 Hz |
| Hybrid 1a+1d (Bullseye Bragg + Bounce-Mapped Recapture) | 79.22% | **87.00%** | 92.56% | **3.7378x** | 63,096.63 Hz |
| Hybrid 1b+1d (Nanobeam Purcell Arch + Bounce-Mapped Recapture) | 80.26% | **90.45%** | 95.21% | **4.0401x** | 68,199.45 Hz |
| Full Stack 1a+1b+1c+1d (Purcell Arch + Bullseye/Cone-Horn + 24.44 deg Bounce Recapture) | 83.06% | **92.11%** | 96.03% | **4.1901x** | 70,730.83 Hz |

---

## Part 2: Upgrade #2 - Killing the 30.56% Serrodyne Loop Loss (69.44% -> 96.84% Middle)

### 2A. Loop Geometry & Size Sweep (Cryo BTO/TFLN Waveguide, alpha = 0.030 dB/cm)
- **Winning Shape:** **Euler-Bend Racetrack (Stadium)** at **R = 80 um**, straight electrode **L_e = 2.0 mm**, achieving **0.04642 dB/pass** round-trip loss, V_pi = 9.000 V (or 6.000 V at 3.0 mm with 0.05242 dB/pass), and 0.00810 mW pulsed RF heat.

| Waveguide Shape (Best Radius) | Radius | Straight Arm | Round-Trip Loss | V_pi | Pulsed RF Heat | FoM Score |
|---|---:|---:|---:|---:|---:|---:|
| Euler-Bend Racetrack (Stadium) | 80 um | 2.0 mm | 0.04642 dB | 9.000 V | 8.10000 mW | 40.9246 |
| Plain Circular Ring | 300 um | 0.0 mm | 0.05065 dB | 51.566 V | 265.90731 mW | 19.7462 |
| Hex-Matched 6-Corner Loop | 100 um | 1.5 mm | 0.04964 dB | 12.960 V | 16.79616 mW | 36.5640 |
| Folded Spiral Delay Loop | 100 um | 3.0 mm | 0.06665 dB | 5.400 V | 2.91600 mW | 37.8256 |

### 2B. the Split-Path Parity Entry Gate & 3-Lane Rounding-First Router (200,000 Bursty Arrivals, p_burst = 0.72)
- Under bursty streams of 0s and 1s, a plain single 0/1 toggle drops 9.79% of photons (90.21% throughput).
- **Setup A (0/2 vs odds)** achieves 100.00% throughput and cuts switching **47.61%** (beating reversed **Setup B (0/1 vs evens)** at 11.97% switching reduction because 0 and 1 are the two most frequent buckets, so putting them on opposite lanes separates the two heaviest streams).
- **3-Lane Rounding-First Filler / Lowest-First Router (0, odd, even)** wins overall: **100.00%** throughput, **0.00%** drop rate, and **81.99%** switching reduction.

| Entry Gate Architecture | Throughput | Switch Rate/Photon | **Switch Reduction** | Drop Rate | Optical Hold Frac |
|---|---:|---:|---:|---:|---:|
| plain_single_01 | 90.21% | 0.1313 | **0.00%** | 9.79% | 0.00% |
| setup_a_02_vs_odds | 100.00% | 0.0688 | **47.61%** | 0.00% | 29.44% |
| setup_b_01_vs_evens | 100.00% | 0.1156 | **11.97%** | 0.00% | 10.87% |
| three_lane_rounding_filler | 100.00% | 0.0237 | **81.99%** | 0.00% | 0.00% |

### 2C. Serrodyne Levers & Multi-Loop Topologies (Worst / Middle / Best)
| Serrodyne Architecture | Worst 2-Ph | **Middle 2-Ph** | Best 2-Ph | Mid Loss (%) | Gain vs R1 |
|---|---:|---:|---:|---:|---:|
| R1 Baseline (Single 0.30 dB Loop, 5% Flyback, 0% Bypass) | 76.94% | **76.94%** | 76.94% | 23.059% | 1.1080x |
| 2a. Dual-Arm Quadrature Zero-Flyback Only | 83.06% | **84.32%** | 84.88% | 15.681% | 1.2143x |
| 2b. <0.1 dB Euler Racetrack + 0-Pass Bypass Only | 83.08% | **88.00%** | 91.47% | 11.997% | 1.2673x |
| 2c. Tight Static Pre-Narrowing (Arches + Stark + 128-ch HyperID) Only | 90.87% | **93.96%** | 95.90% | 6.038% | 1.3532x |
| Topology: Coarse+Fine Cascade (Dual Euler Loops) | 94.20% | **96.01%** | 97.15% | 3.993% | 1.3826x |
| Topology: Interconnected Vernier Coupled Rings | 93.87% | **95.84%** | 96.96% | 4.164% | 1.3802x |
| Topology: Parallel Multi-Lane Bank + Setup A (0/2 vs Odds) | 94.78% | **96.28%** | 97.18% | 3.722% | 1.3865x |
| Full Stack Winner: 2a+2b+2c + Parallel Euler Bank + 3-Lane Rounding-First Router | 95.51% | **96.84%** | 97.43% | 3.163% | 1.3946x |

---

## Part 3: Upgrade #3 - True 4 K Qubit Species, Magnetic Tuning & Dome Cross-Pulls

### 3A. Qubit Species Comparison at 4.0 K (Orbach Phonon Model + 3-Axis Clock-Transition Bias)
| Species | Wavelength | ZPL | Fiber Loss | T2 No-Clock (4 K) | **T2 3-Axis Clock (4 K)** | 4 K Score |
|---|---:|---:|---:|---:|---:|---:|
| Diamond SiV- (Unstrained R1 Baseline) | 737 nm | 70% | 4.20 dB/km | 0.000 ms | **0.000 ms** | 30.856 |
| Diamond High-Strain SiV- (Pre-Stressed Arches) | 737 nm | 72% | 4.20 dB/km | 0.018 ms | **0.018 ms** | 33.605 |
| Diamond SnV- (Tin-Vacancy) | 619 nm | 60% | 7.50 dB/km | 2.153 ms | **3.138 ms** | 55.061 |
| Silicon T-Center (CMOS Telecom O-Band) | 1326 nm | 23% | 0.34 dB/km | 0.324 ms | **0.375 ms** | 51.609 |
| Silicon G-Center (CMOS Telecom O-Band) | 1278 nm | 18% | 0.36 dB/km | 0.016 ms | **0.022 ms** | 37.663 |
| Silicon W-Center (CMOS Bright Photon Source) | 1218 nm | 40% | 0.42 dB/km | 0.000 ms | **0.000 ms** | 41.085 |
| Silicon-Carbide (SiC) VV0 / V_Si | 1131 nm | 8% | 0.65 dB/km | 1.300 ms | **10.400 ms** | 64.521 |

- **Dual-Species Hybrid Winner (score 91.450 at 4.0 K):** **Diamond SnV- Fast Compute Core** (60% ZPL, 3.138 ms clock T2 at 4.0 K, 14.8 ms middle hybrid effective coherence with pre-stressed arches) linked through **CMOS Silicon T-Center (1326 nm, 0.34 dB/km) Telecom Gateways**. (SiC VV0 is the single-species 4-20 K runner-up at 64.521 with 10.400 ms clock T2, trading off 8% ZPL.)

### 3B. Physical Optical Junction Comparison (T vs Y vs 3-Way/6-Way Star *)
| Junction Geometry | Excess Loss | Back-Reflection | Ports | Hex Manifold Fit |
|---|---:|---:|---:|---:|
| T-Junction (90-deg sharp split) | 0.85 dB | -16.0 dB | 3 | 54.0 |
| Adiabatic Y-Branch (1x2) | 0.14 dB | -38.0 dB | 3 | 81.5 |
| 3-Way 120-deg Star (*) Coupler | 0.18 dB | -35.0 dB | 4 | 94.2 |
| 6-Way Hex Star (*) MMI Coupler | 0.28 dB | -31.0 dB | 7 | 91.8 |

- **Winner:** **3-Way 120-deg Star (*) Coupler** (94.2 fit, 0.18 dB excess loss, -35.0 dB back-reflection) and **6-Way Hex Star (*) MMI** (91.8 fit), decisively outperforming sharp 90-deg T-junctions (0.85 dB loss, -16.0 dB reflection).

### 3C. Cryostat & Hex-Body Capsule Dome (150 m) Facility Cross-Pull
- Moving from 100 mK dilution ($850,000, 16.0 kW wall power, 0.0004 W cooling) to unified 4 K closed-cycle cryocoolers with Cu-foam + braided wrap ($62,000, 2.2 kW wall power, 1.5 W cooling) delivers **3,750x** more stage cooling power, **13.71x** lower unit cost, **7.27x** lower wall power, and **7.65x** smaller footprint.
- A single **150 m Hex-Body Capsule Dome** (14,614.18 m^2 hex floor, 30%/70% active/breathable ETFE/ePTFE shell, 0.22 acoustic echo risk) houses **1,200 4 K cryocooler racks** with **637.25 kW peak / 147.57 kW daily-avg** solar weave offset, **+30.002 dB** overhead LEO FSO laser margin, and **86.0 Gbps** inter-dome optical backbone.

---

## Part 4: Upgrade #4 - Multi-Barrel Tripod Para-Shotty, T-Gate Factory & Q-FADING-NOISE-1

### 4A. Monte Carlo QEC & Para-Shotty Decoder Benchmark (250,000 Rounds, d = 5, p_phys = 1e-3)
| Decoder Architecture (d = 5, 19 Data Qubits) | Barrels | **Tier-1 Hit Rate** | Tier-2 Overflow | **Avg Latency** | Fan-Out Loss | Miss Recycle |
|---|---:|---:|---:|---:|---:|---:|
| 1. R1 Single Barrel + Tier-2 (68 ns) | 1 | **99.9840%** | 0.0160% | **3.5609 ns** | 12.80 dB | 0% |
| 2. Wider First-Shot Single Mega-Barrel + Tier-2 | 1 | **99.9996%** | 0.0004% | **3.5509 ns** | 18.20 dB | 0% |
| 3. 6-Barrel (3x2) Tripod Para-Shotty + Tier-2 | 6 | **99.9999%** | 0.0001% | **3.5507 ns** | 9.45 dB | 0% |
| 4. 9-Barrel (3x3) Tripod Para-Shotty + Tier-2 | 9 | **100.0000%** | 0.0000% | **3.5506 ns** | 10.60 dB | 0% |
| 5. Miss-Reuse Tier-1.5 Optical Pass (7.10 ns) + Tier-2 | 1 | **99.9840%** | 0.0019% | **3.5523 ns** | 12.80 dB | 62% |
| 6. Hybrid Winner: 9-Barrel (3x3) Tripod + Next-Cycle Energy Recycle + 68 ns Tier-2 | 9 | **100.0000%** | 0.0000% | **3.5506 ns** | 10.60 dB | 58% |

- **Scaling to Higher Distances (250,000 MC rounds each):**
  - d = 7 (37 data qubits): R1 1-barrel = 99.9284% (3.5967 ns) -> 6-barrel (3x2) = 99.9997% (3.5508 ns) -> **9-barrel (3x3) = 100.0000% (3.5506 ns)**.
  - d = 9 (61 data qubits): R1 1-barrel = 99.8172% (3.6684 ns) -> 6-barrel (3x2) = 99.9985% (3.5516 ns) -> **9-barrel (3x3) = 99.9996% (3.5509 ns)**.
- **Verdict on Fuller Spread vs Miss-Reuse:** The **Hybrid 9-Barrel (3x3) Tripod Para-Shotty + Next-Cycle Optical Energy Recycle + 68 ns Tier-2** wins decisively: 3 tripod legs map 1-to-1 to Hex Color Code R/G/B check colors x 3 weight tiers (w=1/2/3), firing in 3.5506 ns flat with 7.60 dB lower fan-out loss per barrel than a single mega-barrel while recapturing 58% of unused miss light into the next clock cycle without adding current-round latency.

### 4B. Compact Hex 2D Color-Code 15-to-1 T-Gate Magic-State Factory (d = 5)
- **Physical Qubits:** **352** (Hex Color Code) vs 539 (Rotated Surface Code) -> **34.69%** qubit savings.
- **Distillation Cycles:** **38** vs 55 -> **30.91%** faster cycle time.
- **Spacetime Volume Savings:** **54.88%** reduction.
- **Output T-Gate Error Rate:** 3.50e-8 at baseline p = 1e-3, dropping to **5.50e-9** when paired with Q-FADING-NOISE-1 middle (p_phys = 5.397e-4).

### 4C. First Real Coherence Physics Sim of Q-FADING-NOISE-1 + Short-Burst Wave-Interference & Bounce-Back
- Filter-function spectral overlap against 4 K spin-bath + phonon noise (tau = 1 ms, strictly physical residual phase/amplitude floor, 45% non-coherence gate floor kept fixed):
  - **Worst:** T2 multiplier **2.0409x**, p_phys drops 1.000e-3 -> 7.195e-4 (-28.05%), d=5 logical error suppressed **2.683x**.
  - **Middle:** T2 multiplier **6.1285x**, p_phys drops 1.000e-3 -> 5.397e-4 (-46.03%), d=5 logical error suppressed **6.360x** (1.451e-4 -> 2.281e-5).
  - **Best:** T2 multiplier **18.9846x**, p_phys drops 1.000e-3 -> 4.790e-4 (-52.10%), d=5 logical error suppressed **9.101x**.

---

## Part 5: Step 4 All-Against-All Combine & Portfolio Cross-Pairings

- **Combine Counts:** **3,105 items** (450/450 master rows mapped, 5 Dome knobs + 5 Quantum Round 2 knobs, HSYLCTL1 active), **9,637,920 / 9,637,920 directed pairs scored** (0 skipped).
- **Hub-Fair Scorer (step4_scorer.hub_fair_scores):** top10_concentration dropped **0.3562 -> 0.1332** (max_hub: 0.6019 -> 0.2448, **0 hubs above 40%**).
- **Revived & Cycled Pairs:** **1,421,704** earlier pairs revived by Quantum Round 2 knobs; **543,919** low-ranked pairs cycled back and scored.
- **Verbatim Audit:** **7,186** messages checked (6,990 ideas/instructions, 6,977 already exact, **0** wording mismatches, 13 newly added -, 196 chat-only, mean word match 0.9663).

### Top 12 Quantum Round 2 x Full Portfolio Super-Combos
| Rank | Pair | **Two-Way Score** | Fwd | Rev | Partner Summary |
|---:|---|---:|---:|---:|---|
| 1 | Q-R2-TRIPOD-SHOTTY-1 <-> INV317 | **3.8075** | 2.0841 | 1.7234 | SEE-THROUGH + LOW-HEAT CRAFT AND ADAPTIVE SKINS (civilian side open; t29 |
| 2 | Q-R2-PARITY-ROUTER-1 <-> INV317 | **3.7922** | 1.9447 | 1.8475 | SEE-THROUGH + LOW-HEAT CRAFT AND ADAPTIVE SKINS (civilian side open; t29 |
| 3 | Q-R2-PARITY-ROUTER-1 <-> INV148 | **3.7309** | 1.8961 | 1.8349 | Card 2 path / flow throttle-check: when the tough road is at a standstil |
| 4 | Q-R2-PARITY-ROUTER-1 <-> PSTACKROT1 | **3.7309** | 1.8961 | 1.8349 | row#148 Card 2 path / flow throttle-check: when the tough road is at a s |
| 5 | Q-R2-PARITY-ROUTER-1 <-> PTHROTL1 | **3.7309** | 1.8961 | 1.8349 | row#148 Card 2 path / flow throttle-check: when the tough road is at a s |
| 6 | Q-R2-PARITY-ROUTER-1 <-> HSYSCOOL1 | **3.7110** | 1.8205 | 1.8905 | the system-wide distributed cooling network : build the cooling  |
| 7 | Q-R2-PARITY-ROUTER-1 <-> PCONRACK1 | **3.7035** | 2.0151 | 1.6883 | row#153 Container-as-rack / volumetric fill (and f |
| 8 | Q-R2-PARITY-ROUTER-1 <-> HCONRACK1 | **3.7035** | 2.0151 | 1.6883 | row#153 Container-as-rack / volumetric fill (and f |
| 9 | Q-R2-PARITY-ROUTER-1 <-> INV153 | **3.7035** | 2.0151 | 1.6883 | Container-as-rack / volumetric fill (and folded in |
| 10 | Q-R2-TRIPOD-SHOTTY-1 <-> INV275 | **3.6934** | 1.9247 | 1.7687 | SYLDRUN BAIT / DECEPTION LAYER: baits with no legitimate use placed all  |
| 11 | Q-R2-TRIPOD-SHOTTY-1 <-> INV395 | **3.6890** | 2.0000 | 1.6889 | OUTSIDE + INSIDE SHAPE TESTS (dedicated; were supposed to already be in) |
| 12 | Q-R2-TRIPOD-SHOTTY-1 <-> INV386 | **3.6855** | 1.9440 | 1.7415 | SELF-REFILLING / SELF-RESHAPING WIDE-AND-THIN LANES, using a FIXED SHAPE |

### Top 10 Quantum Round 2 x Dome Pairings
| Rank | Quantum Knob <-> Dome Knob | **Two-Way Score** | Fwd | Rev |
|---:|---|---:|---:|---:|
| 1 | Q-R2-TRIPOD-SHOTTY-1 <-> DOME-COMMS-HUB-1 | **3.1956** | 1.6510 | 1.5445 |
| 2 | Q-R2-PARITY-ROUTER-1 <-> DOME-COMMS-HUB-1 | **3.0365** | 1.4214 | 1.6152 |
| 3 | Q-R2-PARITY-ROUTER-1 <-> DOME-BREATHABLE-MEMBRANE-1 | **2.9236** | 0.9482 | 1.9754 |
| 4 | Q-R2-4K-SPECIES-MAG-1 <-> DOME-BREATHABLE-MEMBRANE-1 | **2.8496** | 1.0782 | 1.7714 |
| 5 | Q-R2-TRIPOD-SHOTTY-1 <-> DOME-JOINTS-RIBS-1 | **2.8251** | 1.7226 | 1.1025 |
| 6 | Q-R2-BOUNCE-RECAP-1 <-> DOME-COMMS-HUB-1 | **2.7957** | 1.5604 | 1.2353 |
| 7 | Q-R2-PARITY-ROUTER-1 <-> DOME-JOINTS-RIBS-1 | **2.7584** | 1.5046 | 1.2538 |
| 8 | Q-R2-TRIPOD-SHOTTY-1 <-> DOME-BREATHABLE-MEMBRANE-1 | **2.7358** | 1.1074 | 1.6285 |
| 9 | Q-R2-FADING-WAVE-1 <-> DOME-COMMS-HUB-1 | **2.7250** | 1.4673 | 1.2577 |
| 10 | Q-R2-TRIPOD-SHOTTY-1 <-> DOME-CLUSTER-1 | **2.7227** | 1.6639 | 1.0588 |
