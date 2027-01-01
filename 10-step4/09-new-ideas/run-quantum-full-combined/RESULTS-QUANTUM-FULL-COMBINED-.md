# Full Combined Quantum Physics & Engineering Simulation Report (-)

- **Script:** \(exited 0; all physics assertions passing)
- **Baseline Reference:** Consistent with \\`RESULTS-3-QUANTUM-OPTIONS-.md\`
- **Date:** December 17, 2026 (PT)

---

## Executive Summary & Ranking Shift Verdict

Integrating all six staged subsystems (optical-shapes combination, Target #1 Crystal-LightGate + HyperID/GEM, Target #2 Hexagonal 2D Color Code + Pauli-Frame Tracking, Target #3 Spectral Matching + Active ACDC Serrodyne Loop, Target #4 Cryo-Stable Couplers + OIS/Gyro + Clean-Room Fabrication, and Multi-Aperture Thermal Wrap / Foam Damping / Hybrid Twist-Wrap) **reinforces the baseline hierarchy rather than inverting it**, while unlocking denser channel packing and stacked 3D tiers:

1. **Quantum Architecture Ranking (No Inversion - Option 2 Lead Widens):**
   - **#1 Overall Winner:** **Option 2 - Hybrid Solid-State Crystal Qubits** (Diamond SiV/SnV + BTO Crystal-LightGate + Hexagonal 2D Color Code + Active Serrodyne Spectral Matching + Multi-Aperture Diamond Cooling). Zero vacuum chamber; 1-pass low-loss serrodyne matching lifts Hong-Ou-Mandel (HOM) visibility from **0.1777%** to **97.8832%** (**550.80x** boost), delivering **16,880.66 Hz** matched inter-module entanglement rate (from the 24,310.1 Hz 3D-collector baseline after 0.3 dB loop + 5% flyback loss) with **3.5506 ns** Tier-1 optical syndrome steering and **37 physical qubits** at distance \`d = 5\`.
   - **#2 Runner-Up:** **Option 3 - Hybrid 3D Open-Middle Trapped-Ion / Neutral-Atom** (UHV + Hex Inner Frame + OIS/Microlens). Strongest native gate fidelity and identical atomic wavelengths, but remains bounded by the UHV chamber and **~15,000 ns** (15 us) fluorescence readout.
   - **#3 Standalone / #1 Interconnect Backbone:** **Option 1 - Pure 3D All-Photonic**. Gains dramatically from 0.05 ns BTO Crystal-LightGate switching and 2.25x-4.00x denser aspheric packing, yet probabilistic fusion overhead (~3,700 modes at \`d = 5\`) keeps it #3 as a standalone computer and #1 as the optical interconnect layer inside Option 2.
2. **Outer Shell Ranking (Updated with Capsule Variants):** **Hexagonal Prism (#1, score 96.250)** remains #1 for inner optical cores, with the **Hex-Body Capsule Hybrid (6 Flat Walls + Domed Ends, #2, score 93.617)** jumping straight to #2 over Truncated Octahedron (80.500), Rhombic Dodecahedron (78.550), Cube (76.750), Diamond-Cut Faceted Shell (71.650), **Pure Capsule / Stadium (#7, score 63.723; 2D fill 97.1868%, 3D domed fill 85.8655% - strongest outer pressure/rack vessel)**, and Cylinder (59.788).
3. **Emitter Layout Ranking (No Shift per Tier, New 3D Tier Unlocked):** **3-Way 120-deg Tripod (N = 3)** remains #1 per tier (full 3D rank, zero head-on pairs, native 3-dot match to the Hexagonal 2D Color Code). Adding the ball/biconcave fan-out unlocks **Stacked 3-Way Tripod Tiers (2-tier N = 6, 3-tier N = 9)** driven from a single master laser feed.
4. **Exit-Aperture Sweet Spot (Nuanced Shift):**
   - For **short-focal-length high-NA exit microlenses** (\`f = 0.75 mm\`, \`F/1.5-F/3.0\`, e.g., re-collimating cone-funnel exits or chip-to-chip focusing), aspheric/parabolic facets eliminate spherical aberration blowup (**1.61x** at 300 um, **4.11x** at 400 um, **9.78x** at 500 um), allowing **150-200 um** exit apertures at 737 nm for **2.25x-4.00x** higher packing density.
   - For **long free-space throws** (\`L = 50 mm\`, \`F/100-F/200\`), diffraction dominates and spherical aberration is negligible (\`< 0.001%\`), so **250-500 um** remains the lowest-divergence collimated handoff sweet spot.

---

## 1. Module 1 - Optical-Shapes Combination (/)

### 1A. Input Fan-Out Stage (Master Laser w_in = 0.5 mm, 100 mW -> 3.0 mm Manifold)

| Input Fan-Out Optic | EFL (mm) | BFL (mm) | Spread Half-Angle (deg) | Standoff to Fill 3 mm Manifold (mm) | Peak Intensity (W/cm^2) | Internal Focus Crossing? |
|---|---|---|---|---|---|---|
| Sapphire Ball Lens (\`R = 1.0 mm, n = 1.762\`) | 1.156168 | 0.156168 | 23.386702 | **3.624672** | 21,634,308.94 | Yes (\`w_f = 0.5425 um\`) |
| Fused Silica Ball Lens (\`R = 1.0 mm, n = 1.4545\`) | 1.600110 | 0.600110 | 17.352903 | 5.400440 | High (tight focus) | Yes |
| **Biconcave Diverger (\`f = -2.5 mm\`)** | -2.500000 | n/a | 11.309932 | **5.000000** | **25.464791** | **No (zero crossing)** |

**Engineering Trade-Off:** The sapphire ball lens achieves the shortest compact standoff (**3.6247 mm** vs 5.0000 mm) and widest spread (**23.3867 deg**), making it optimal for low-to-moderate power CW master feeds (< 100 mW) in ultra-compact packages. However, its tight internal focus (\`0.5425 um\` waist) raises peak intensity by **849,577x** (to \`2.16e7 W/cm^2\` even at 100 mW). For high-peak-power pulsed master lasers where dielectric/air breakdown or thermal lensing matters, the **biconcave diverger** is strictly safer because it expands immediately with zero focus crossing.

### 1B. Exit Tight-Beam Stage: High-NA Microlens (\`f = 0.75 mm\`, 737 nm) vs 50 mm Throw

#### High-NA Short-Focal-Length Exit Microlens (\`f = 0.75 mm\`, 737 nm, Fused Silica)
| Aperture D (um) | F-Number | Aspheric/Parabolic Spot Diam (um) | Spherical Convex Spot Diam (um) | Spherical Aberration Blowup (x) |
|---|---|---|---|---|
| 100 | F/7.50 | 10.054 | 10.055 | 1.00x |
| 150 | F/5.00 | 6.703 | 6.723 | 1.00x |
| 200 | F/3.75 | 5.027 | 5.180 | 1.03x |
| 250 | F/3.00 | 4.022 | 4.706 | 1.17x |
| 300 | F/2.50 | 3.351 | 5.392 | **1.61x** |
| 400 | F/1.88 | 2.514 | 10.322 | **4.11x** |
| 500 | F/1.50 | 2.011 | 19.656 | **9.78x** |

#### Long-Throw Exit Optics (\`L = 50 mm\`, 737 nm & 1550 nm) + Axicon (\`alpha = 1.0 deg\`)
| Wavelength | D (um) | Aspheric Focus Diam at 50 mm (um) | Collimated Diam at 50 mm (um) | Axicon Bessel Core Diam (um) | Axicon Non-Diffracting DOF (mm) | Axicon Core Power Fraction (%) |
|---|---|---|---|---|---|---|
| 737 nm | 150 | 446.846 | 459.02 | 71.12 | 9.45 | 31.84% |
| 737 nm | 200 | 335.135 | 363.20 | 71.12 | 12.61 | 26.38% |
| 737 nm | 250 | 268.108 | 320.17 | 71.12 | 15.76 | 22.51% |
| 737 nm | 300 | 223.423 | 306.62 | 71.12 | 18.91 | 19.64% |
| 737 nm | 500 | 134.054 | 374.79 | 71.12 | 31.52 | 13.00% |
| 1550 nm | 300 | 469.886 | 514.68 | 153.11 | 19.36 | ~20% |
| 1550 nm | 500 | 281.932 | 449.43 | 153.11 | 32.26 | ~13% |

**Honest Verdict on Exit Shapes:**
- **Aspheric/parabolic facets** win decisively for maximum power-in-the-bucket focusing and high-NA cone-funnel re-collimation (preventing 1.61x-9.78x spherical aberration blur at \`F/1.5-F/2.5\`).
- **Axicon (Bessel) facets** deliver a **71.12 um** non-diffracting needle core over **15.76-31.52 mm** depth of focus at 737 nm (ideal for long-DOF alignment beacons or ion/atom addressing), **but** concentric Bessel rings carry **68-87%** of total power outside the central core, so axicons should NOT replace aspheric facets for maximum single-photon collection efficiency.

### 1C. Outer Shell & Emitter Layout Re-Ranking
- **Outer Shell Composite Score (0-100, updated):** 1. **Hexagonal Prism (96.250)**, 2. **Hex-Body Capsule Hybrid - 6 Flat Walls + Domed Ends (93.617)**, 3. Truncated Octahedron (80.500), 4. Rhombic Dodecahedron (78.550), 5. Cube (76.750), 6. Diamond-Cut Faceted Shell (71.650), 7. **Pure Capsule / Stadium - 3D Domed L/D=2 (63.723; 2D fill 97.1868%, 3D fill 85.8655%; best outer pressure/rack vessel)**, 8. Cylinder (59.788, UHV Option 3 outer vessel only).
- **Emitter Layout:** **3-Way 120-deg Tripod (N = 3)** remains #1 per tier; **Stacked 3-Way Tripod Tiers (N = 6, 9)** are unlocked as the cleanest 3D scaling tier using single-feed ball/biconcave fan-out.

---

## 2. Module 2 - Target #1: Crystal-LightGate + HyperID + GEM 

Comparison of shared entry-tip splitter/switch technologies operating at **1 MHz** QEC syndrome switching rate inside a **4 K** stage (typical 4 K cryocooler budget: **1,000 mW**; diamond 4 K thermal conductivity \`k = 150 W/(m*K)\` vs fused silica \`k = 0.10 W/(m*K)\`, a **1,500x** advantage):

| Switch Technology | Switching Energy (pJ) | Switch Time (ns) | Insertion Loss (dB) | 64 Switches at 1 MHz (mW) | 256 Switches at 1 MHz (mW) | 1,024 Switches at 1 MHz (mW) | Local dT (256 sw, Diamond, K) | Local dT (256 sw, Silica, K) | 4 K Viable? |
|---|---|---|---|---|---|---|---|---|---|
| **Cryo Pockels BTO-on-Diamond (200 pm/V baseline)** | 0.16875 | 0.05 | 0.35 | 0.010800 | 0.043200 | **0.172801** | **2.880e-4 K** | 0.432 K | **Yes** |
| **Strained BTO-on-Diamond (1000 pm/V upside)** | **0.02700** | 0.05 | 0.35 | 0.001728 | 0.006912 | **0.027649** | **4.608e-5 K** | 0.069 K | **Yes** |
| **Cryo Pockels TFLN-on-Diamond (30.8 pm/V)** | 0.73500 | **0.03** | **0.25** | 0.047040 | 0.188160 | **0.752641** | **1.254e-3 K** | 1.882 K | **Yes** |
| Superconducting-Assisted Tip (NbN/Cryotron) | 0.05000 | 1.50 | 0.60 | 0.003200 | 0.012800 | 0.051200 | 8.533e-5 K | 0.128 K | Yes |
| Legacy Thermo-Optic Gel / Heater Tip | 12.50000 | 20,000 | 1.20 | 960.800 | 3,843.200 | 15,372.800 | 25.62 K | 38,432 K | **No (Fails)** |

**Architecture Verdict:**
- **Cryo Pockels BTO-on-Diamond** (or **TFLN-on-Diamond** for lowest 0.25 dB insertion loss) completely replaces thermo-optic gel: even **1,024 switches** at 1 MHz dissipate only **0.028-0.753 mW** (< 0.08% of a 1 W 4 K cryocooler budget) with **< 1.3 mK** local heating on diamond (whereas fused silica heats up 1,500x more to 0.43-1.88 K!).
- **HyperID vs GEM Role Split:** **HyperID** runs inside the 4 K core (~**0.25 mW** deterministic optical routing tag lookup); **GEM** runs on the 50 K / 300 K warm outer stage (**0.0 mW** added to 4 K) as the timing, thermal, and power-budget governor.

---

## 3. Module 3 - Target #2: Hexagonal 2D Color Code + Optical Syndrome Steering + Pauli-Frame Tracking (-)

### 3A. Qubit Savings: Hexagonal (6,6,6) 2D Color Code vs Rotated Surface Code
| Code Distance \`d\` | Color Code Data | Color Code Ancilla | Color Code Total | Surface Code Data | Surface Code Ancilla | Surface Code Total | Data Qubit Savings (%) | Total Qubit Savings (%) |
|---|---|---|---|---|---|---|---|---|
| 3 | 7 | 6 | **13** | 9 | 8 | 17 | 22.22% | **23.53%** |
| **5** | **19** | **18** | **37** | 25 | 24 | 49 | **24.00%** | **24.49%** |
| 7 | 37 | 36 | **73** | 49 | 48 | 97 | 24.49% | **24.74%** |
| 9 | 61 | 60 | **121** | 81 | 80 | 161 | 24.69% | **24.84%** |

Beyond saving **23.53%-24.84%** physical qubits, the Hexagonal 2D Color Code supports **transversal Clifford gates** (H, S, CNOT) and maps every single interior data-qubit error onto a **3-color plaquette triangle** that aligns 1-to-1 with the **3-way 120-deg tripod** optical readout.

### 3B. Tier-1 Optical Steering & Pauli-Frame Tracking (\`d = 5\`, \`p_phys = 1e-3\`)
- **Crystal-LightGate Tier-1 HIT/MISS Resolution:** 0-error pass = **98.1170%**, 1-error 3-dot HIT = **1.8661%**, combined Tier-1 resolved = **99.9831%**, zero-HIT Tier-2 overflow = **0.0169%**.
- **Tier-1 End-to-End Latency:** **3.5506 ns** (0.8006 ns 10 cm diamond TOF + 0.05 ns BTO switch + 1.50 ns SNSPD trigger + 1.20 ns HyperID lookup).
- **Pauli-Frame Tracking vs Physical Correction Pulse (100 Clifford rounds, flush every 20 rounds for non-Clifford T-gates):**
  - Correction latency: **150 ns** (Pauli-frame) vs **3,000 ns** (physical pulse) - **20x** reduction.
  - Added gate-error probability: **0.4990%** (Pauli-frame) vs **9.5208%** (physical pulse) - **19.1x** reduction.
  - 4 K correction pulse heat load: **20x** reduction.

---

## 4. Module 4 - Target #3: Solid-State Emitter Spectral Matching + Active ACDC Serrodyne Loop (-)

### 4A. Exact Wavelength-to-Frequency Conversion & HOM Indistinguishability
- Target wavelength \`737.003 nm\` (\`f_0 = 406.772371 THz\`):
  - Emitter A \`737.001 nm\` is **+1.103858 GHz** above target.
  - Emitter B \`737.005 nm\` is **-1.103852 GHz** below target.
  - Total separation = **2.207711 GHz** (vs diamond SiV- transform-limited linewidth \`Gamma/2pi = 93.6206 MHz\` for \`tau_rad = 1.7 ns\`).
- **Hong-Ou-Mandel (HOM) Visibility:**
  - Unmatched (\`Delta_f = 2.2077 GHz\`): **V_HOM = 0.001777 (0.1777%)** - photons are completely distinguishable; remote entanglement fails.
  - Matched to **10 MHz** residual via serrodyne loop: **V_HOM = 0.978832 (97.8832%)** - a **550.80x** visibility boost!
- **RF Sawtooth Drive Power (Cryo BTO \`V_pi = 1.5 V\`, \`V_pp = 3.0 V\` into 50 Ohm):** **15.00 mW** CW continuous, or **0.150 mW** at 1% pulsed photon-gate duty cycle.

### 4B. Honest Multi-Pass Serrodyne Loop Sweep (5% Flyback Loss = 90.25% Survival/Pass)
| Passes \`N\` | \`f_mod\` Needed for 1.104 GHz (GHz) | Max Shift at 1.5 GHz Drive (GHz) | Flyback Survival (%) | 2-Photon Ent. Eff. (0.3 dB/pass) | Rate Gain vs Unmatched (0.3 dB/pass) | 2-Photon Ent. Eff. (0.8 dB/pass) | 2-Photon Ent. Eff. (1.5 dB/pass) |
|---|---|---|---|---|---|---|---|
| **1** | 1.1039 | 1.5 | 90.25% | **69.44%** | **390.7x** | **55.16%** | **39.96%** |
| **2** | 0.5519 | 3.0 | 81.45% | **49.26%** | **277.2x** | 31.08% | 16.31% |
| **3** | 0.3680 | 4.5 | 73.51% | **34.95%** | **196.6x** | 17.51% | 6.66% |
| **4** | 0.2760 | 6.0 | 66.34% | 24.79% | 139.5x | 9.87% | 2.72% |
| 6 | 0.1840 | 9.0 | 54.04% | 12.48% | 70.2x | 3.13% | 0.45% |
| 8 | 0.1380 | 12.0 | 44.01% | 6.28% | 35.3x | 1.00% | 0.08% |
| 10 | 0.1104 | 15.0 | 35.85% | 3.16% | 17.8x | 0.32% | 0.01% |

**Honest Bottleneck & Pre-Narrowing Pipeline:**
Multi-pass loop loss compounds quadratically in two-photon entanglement (\`eta^2\`). At 0.8 dB/pass, going beyond **3-4 passes** drops two-photon efficiency below 10%; at 1.5 dB/pass, only **1-2 passes** are practical. Therefore, the serrodyne loop must sit at the **end** of the 4-stage pipeline:
1. Raw SiV- inhomogeneous spread: **~15.0 GHz**
2. Templated pre-stressed diamond arches + CVD stress-filling passivation: **~5.0 GHz**
3. Micro-strain piezo/electrostatic (+ DC Stark trim for strained/asymmetric emitters; note unstrained inversion-symmetric SiV has small quadratic Stark ~100 MHz): **~1.5 GHz**
4. HyperID 64-channel color-bin pairing: **~0.45 GHz** median pair detuning -> **1-2 passes** of the ACDC serrodyne loop close the final gap to **< 10 MHz** at **49.26%-69.44%** two-photon efficiency!

---

## 5. Module 5 - Target #4: Cryo-Stable Hex-Wall Couplers + OIS/Gyro + Clean-Room Fabrication 

### 5A. Head-to-Head Cryogenic Coupler Alignment & Loss (300 K -> 4 K + 1-2 Hz Pulse-Tube Vibration)
Baseline verification: 10 um lateral shift on bare single-mode (\`w0 = 2.5 um\`) = **69.4871 dB**; expanded-beam microlens (\`w_exp = 31.3 um\`) = **0.4433 dB** (exact match to ref-item).
Active OIS / cryo-piezo tip-tilt + gyro feedback (30 dB loop gain at 1-2 Hz) suppresses pulse-tube vibration from **2.800 um rms / 0.150 mrad** down to **0.0885 um rms / 0.00474 mrad**.

| Coupler Family | Static Shift \`dx\` (um) | Bare SM Static Loss (dB) | Expanded-Beam Static Loss (dB) | Exp-Beam + 1-2 Hz Vib (dB) | Exp-Beam + OIS/Gyro (dB) | Binding Risk | Serviceability |
|---|---|---|---|---|---|---|---|
| Bare Butt-Coupling (Mismatched CTE) | 10.00 | 69.4871 | 0.4464 | 0.4829 | 0.4464 | None | Low |
| **Hybrid 3-Pad Tapered-Cone Collar** | **0.35** | 0.0851 | **0.0006** | 0.0371 | **0.0007** | **None (kinematic + baffle)** | High |
| Tapered-Cone Edge (Full 360-deg) | 0.40 | 0.1112 | 0.0008 | 0.0373 | 0.0009 | Moderate-High (binding) | Medium |
| **Kinematic V-Groove + Fixed Sapphire Balls** | **0.50** | 0.1737 | **0.0013** | 0.0378 | **0.0013** | **None (exact 6-DOF)** | High |
| **Stacked-Cup Nesting Collar (Z-Stack)** | 0.80 | 0.4447 | **0.0031** | 0.0396 | **0.0032** | Low | High |
| Half-Pipe Self-Guiding Cradle | 1.80 | 2.2514 | 0.0155 | 0.0520 | 0.0155 | None | Very High |
| Snap-Lock Flexure Coupler | 2.50 | 4.3430 | 0.0302 | 0.0667 | 0.0302 | Low | Very High |
| Racklink Rail-and-Key Modular | 3.00 | 6.2539 | 0.0430 | 0.0795 | 0.0430 | None | **Highest (cluster swap)** |

**Key Takeaway:** Pairing **expanded-beam flat microlens windows** with **OIS/gyro stabilization** makes EVERY ONE of the mechanical coupler families viable below **0.045 dB**! Best pairing by role:
- **Precision X-Y hex-to-hex locks:** **Hybrid 3-Pad Tapered-Cone Collar** (0.0007 dB, self-tightening + stray-light baffle + zero binding) or **Kinematic V-Groove + Sapphire Balls** (0.0013 dB).
- **Vertical Z-tier stacking:** **Stacked-Cup Nesting Collar** (0.0032 dB).
- **Hot-swappable modular cluster maintenance:** **Racklink** (0.0430 dB) or **Snap-Lock / Half-Pipe** (0.0155-0.0302 dB).

### 5B. Clean-Room Fabrication Comparison (100-Channel 500 um Crystal Hex Block)
| Fabrication Route | Time per 100-Ch Block (s) | Throughput Speedup (x) | Surface Roughness Ra (nm) | Corning US 9,758,876 Claim 1 Status |
|---|---|---|---|---|
| Solid Sacrificial Cover Plate (Baseline) | 2,800 | 1.00x | 45.0 | Direct overlap (drills through solid cover) |
| **Pre-Perforated Sacrificial Stencil (project)** | **1,250** | **2.24x** | 28.0 | **Distinct** (pre-formed pilot holes; zero laser drilling of cover) |
| **Wafer-Stack & Direct Fusion-Bond** | **180** | **15.56x** | **1.5** | **Zero** (no sacrificial cover plate) |
| Grayscale / Molding / Bulk Internal fs-Etch | 420 | 6.67x | 5.0 | **Zero** (no sacrificial cover plate) |

---

## 6. Module 6 - Multi-Aperture Windows, CTE Cold Clamps, Shock-Foam & Hybrid Twist-Wrap (-)

### 6A. Multi-Opening Handoff Walls (Hex Face: 5.7735 mm x 5.0 mm = 28.8675 mm^2, \`w_exp = 31.3 um\`)
| Window Configuration | Open Area (mm^2) | Cold-Clamp Web Area (mm^2) | Solid Web (%) | Thermal Conductance Gain (x) | Wall Stiffness Gain (x) | Parallel Channels | Clipping Loss (dB) |
|---|---|---|---|---|---|---|---|
| 1 Large Cutout (3.5 x 3.5 mm) | 12.2500 | 16.6175 | 57.56% | 1.000x | 1.000x | 1 | 0.0 |
| 2 Micro-Windows (250 um diam) | 0.0982 | 28.7693 | **99.66%** | **1.731x** | **2.692x** | 2 | \`6.08e-14\` |
| 4 Micro-Windows (250 um diam) | 0.1963 | 28.6712 | **99.32%** | **1.725x** | **2.682x** | 4 | \`6.08e-14\` |
| 6 Micro-Windows (250 um diam) | 0.2945 | 28.5730 | **98.98%** | **1.719x** | **2.672x** | 6 | \`6.08e-14\` |
| 8 Micro-Windows (250 um diam) | 0.3927 | 28.4748 | **98.64%** | **1.714x** | **2.662x** | 8 | \`6.08e-14\` |
| **12 Micro-Windows (250 um diam)** | 0.5890 | 28.2785 | **97.96%** | **1.702x** | **2.642x** | **12** | \`6.08e-14\` |

**Verdict:** the intuition is 100% validated mathematically: replacing one large cutout with **2, 4, 6, 8, or 12 micro-windows** (250 um = 4.0x beam diameter) gives **zero optical clipping** (\`6.08e-14 dB\`), boosts conductive web area by **1.70x-1.73x**, increases wall stiffness by **2.64x-2.69x**, and multiplies parallel optical bandwidth up to **12x**.

### 6B. CTE-Matched Cold Clamps (300 K -> 4 K Stress on Diamond Hex Core)
| Clamp Material | 300 K -> 4 K Contraction (%) | Mismatch vs Diamond (%) | Induced Stress (MPa) | Optically Safe (< 40 MPa)? |
|---|---|---|---|---|
| Rigid Al-6061 Wrap | 0.415% | 0.400% | **276.000** | **No (cracks/warps optics)** |
| Rigid OFHC Copper Wrap | 0.326% | 0.311% | **363.870** | **No (severe birefringence)** |
| Invar-36 Clamp | 0.040% | 0.025% | 35.250 | Marginal-Yes |
| **SiC / HyperID Matched-CTE Clamp** | 0.018% | 0.003% | **12.300** | **Yes** |
| **Synthetic Diamond Matched Clamp** | 0.015% | 0.000% | **0.000** | **Yes** |
| **Compliant Soft Indium Pad** | 0.700% | 0.685% | **4.500** (yield-capped) | **Yes** |
| **Braided OFHC Copper Strap** | 0.326% | 0.311% | **1.819** | **Yes** |

### 6C. Foaming / Porous Cooling Damping (at 1.7 Hz Pulse-Tube Resonance) & Hybrid Twist-Wrap
- **Vibration Transmissibility at 1.7 Hz:**
  - Rigid Metal Mount: \`T = 1.0012\` (**0%** isolation).
  - **Open-Cell OFHC Copper Foam (4 K, 70% porosity, \`f_n = 0.65 Hz\`, \`zeta = 0.25\`):** \`T = 0.2751\` (**72.49%** amplitude reduction while conducting heat).
  - **Warm/Intermediate Foaming Cooling Isolator (\`f_n = 0.50 Hz\`, \`zeta = 0.35\`):** \`T = 0.2385\` (**76.15%** amplitude reduction).
- **Hybrid Twist-Wrap Cooling (10 mJ Laser Burst):**
  - Low-Mass Fast Braid Only: \`tau = 0.625 s\` (fast cooldown), spike = **200.00 mK**.
  - Heavy Solid Heatsink Only: \`tau = 3.750 s\` (6x slower cooldown), spike = **22.22 mK**.
  - **Twisted/Braided Hybrid Cooling Wrap:** \`tau = 1.375 s\` (**2.73x faster cooldown** than heavy heatsink) AND spike = **45.45 mK** (**4.40x better burst damping** than fast braid alone).
