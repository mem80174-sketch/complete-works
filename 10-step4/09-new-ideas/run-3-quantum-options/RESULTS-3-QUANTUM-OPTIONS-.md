# Head-to-Head Physics & Engineering Comparison: 3 Quantum Architectures + Para-Shotty QEC Decoder + Coiled Golden-Ratio Light Catcher + 3D Cluster-Stack Catch-Spread (- + - + -)

Date: Thursday, December 17, 2026 (America/Los_Angeles)
Builds On: quantum_sweep_sim.py
Verification Script: (exit 0, all physics and conservation assertions passing)
Confidentiality: Private work notes. Not filed, not published. Zero sealed trade-secret internals included.

---

## 1. Executive Verdict & Ranking Across All 3 Quantum Options

| Rank | Architecture Option | Best Role / Winning Dimension | Key Verified Physics Numbers |
|---|---|---|---|
| **#1 Overall Winner (Long-Term Scaling + Zero Vacuum + Best Fit for the 3D Crystal Stack)** | **Option 2: Hybrid Solid-State Crystal Qubits** (Diamond SiV/NV, SiC, Si T-centers, or Quantum Dots + 3D reflective parabolic/prism collector + 3D optical routing) | Eliminates vacuum chamber, RF ion trap, and the 1/d^4 surface-electrode heating wall while keeping deterministic matter-qubit memory (10 ms to >1 s) and boosting spin-photon inter-module entanglement by **225x**. | Flat diamond TIR limit: **3.7%** (critical angle **24.41 deg**; ~3.0% into NA=0.5 lens). With 3D mirror/prism collector (**45.0%** extraction): heralded inter-module entanglement jumps from **108.04 Hz** to **24,310.1 Hz** (**225.0x** speedup). |
| **#2 Runner-Up (Best Near-Term Gate Fidelity & Longest Qubit Memory)** | **Option 3: Hybrid 3D Open-Middle Trapped-Ion / Neutral-Atom** (Vacuum + 3D stacked-cup/half-pipe trap + backplane cryo plates + 3D mirror/prism collector) | Highest native 2-qubit gate fidelity (~99.8-99.95%) and longest memory coherence (10 s to >1 hour), now upgraded with 3D deep-mirror photon collection (**100x** entanglement speedup). | NA=0.5 lens solid angle: **6.7%** (~3.5% net coupled -> **68.91 Hz** entanglement). With 3D parabolic mirror (**35.0%** net coupled): entanglement jumps to **6,890.6 Hz** (**100.0x** speedup). Still requires UHV (~10^-11 Torr) and manages 1/d^4 surface heating (mitigated 31x at 4 K per). |
| **#3 (Strongest for 3D Routing Loss Reduction, Weakest Standalone Qubit Platform)** | **Option 1: Pure 3D All-Photonic** (Zero vacuum, zero matter qubits; 3D mirror/prism routing + multiplexed fusion gates + cryo SNSPDs) | Eliminates 2D planar waveguide crossings, slashing routing photon loss by **144.4x** per 64x64 interconnect stage, with zero vacuum chamber. | 2D SiN 64x64 mesh (16 crossings + 5 cm): **0.98 dB** loss (**79.799%** transmission). 3D prism/mirror hop (4 HR bounces + 2 AR surfaces): **0.00608 dB** loss (**99.8601%** transmission). Hard physics limits remain: bare fusion gates succeed at **50.0%** (**75.0%** boosted), and photonic memory hits 1% loss in **21.84 ns** (0.01 dB/m waveguide) or **33.52 ns** (1 cm, R=0.99999 mirror cavity; 1/e decay in **3.336 us**). |

**Bottom-Line Strategic Winner:**
- **For the strongest combined hardware architecture:** **Option 2 (Hybrid Solid-State Crystal Qubits)** wins overall because it gives project **zero vacuum, zero RF trap, zero 1/d^4 heating wall, matter-qubit memory, deterministic local gates, and a 225x inter-module entanglement jump** directly inside the 3D Crystal / clear-rack optical ecosystem.
- **For near-term high-fidelity demonstration:** **Option 3 (Hybrid 3D Trapped-Ion / Neutral-Atom)** has the most mature native 2-qubit gates today, if a vacuum chamber is acceptable.
- **For the cleanest, broadest, highest-value patent wedge (works across ALL 3 options plus superconducting machines):** the **Para-Shotty Mapped-Miss-Catch Optical QEC Decoder with Coiled Golden-Ratio Light Recirculation + 3D Cluster-Stack Cross-Unit Catch-Spread** (Sections 3-4 below).

---

## 2. Full Head-to-Head Comparison Matrix (Options 1, 2, and 3)

| Metric | Option 1: Pure 3D All-Photonic | Option 2: Hybrid Solid-State Crystal Qubits | Option 3: Hybrid 3D Open-Middle Trapped-Ion / Atom |
|---|---|---|---|
| **Vacuum Chamber Required?** | **No** (solid crystal/glass + cryo SNSPD) | **No** (spin/dot locked inside solid crystal) | **Yes** (UHV ~10^-11 Torr required) |
| **Cryogenic Stage Temp** | 1-4 K (SNSPD detectors only; routing at 300 K or 4 K) | 1-4 K (optical ZPL linewidth + SNSPD detectors) | 4-20 K (trapped-ion 1/d^4 noise suppression) or 77-300 K UHV (neutral atoms) |
| **1/d^4 Surface-Electrode Heating Wall?** | **Eliminated** | **Eliminated** | **Present** for ions (mitigated ~31x at 4 K + 3.4x shorter 3D hops per) |
| **2-Qubit Gate Determinism** | Probabilistic fusion (**50.0%** bare, **75.0%** boosted) | Deterministic local spin-spin (~99-99.9%) + heralded optical link | Deterministic local (~99.8-99.95%) + heralded optical link |
| **Memory Coherence Time** | **21.84 ns** to 1% loss (0.01 dB/m WG); **3.336 us** (1/e in 1 cm R=0.99999 cavity) | **10 ms to >1 s** (electron + nuclear 13C/29Si spin memory) | **10 s to >1 hour** (hyperfine clock states) |
| **Physical-to-Logical Overhead** | Very High (~1,000-10,000+ photonic modes/detectors per logical qubit due to fusion multiplexing) | Moderate-Low (~100-1,000 physical qubits per logical qubit, standard surface/LDPC codes) | Lowest (~50-500 physical qubits per logical qubit due to highest gate fidelity) |
| **3D Routing Loss (vs 2D SiN 0.98 dB)** | **0.00608 dB** (**99.8601%** trans, **144.4x** lower loss than 2D crossings) | **0.00608 dB** free-space/crystal hop between modules | **0.00608 dB** free-space/crystal hop outside vacuum viewport |
| **Photon Collection Efficiency** | N/A (on-chip/crystal generation) | **3.0%** baseline -> **45.0%** with 3D parabolic/prism collector | **3.5%** baseline -> **35.0%** with 3D deep parabolic mirror |
| **Inter-Module Entanglement Rate** | High-rate photonic links (loss-limited) | **108.04 Hz** -> **24,310.1 Hz** (**225.0x** speedup) | **68.91 Hz** -> **6,890.6 Hz** (**100.0x** speedup) |
| **Best Packaging (Crystal vs Clear-Rack)** | **All-in-One Crystal** for core fusion routing (minimizes 0.1-0.3 dB chip-fiber loss); **Clear-Rack** for modular banks | **Both excel:** All-in-One Crystal for monolithic emitter+collector+routing; Clear-Rack for multi-unit clusters | **Clear-Rack Modular** preferred around the UHV chamber (serviceability & viewport access) |

---

## 3. Para-Shotty Mapped-Miss-Catch QEC Decoder + Coiled Golden-Ratio / Chaos-Curve Buffer

### 3A. Tiered Pre-Fired Optical Intercept (Machine-Gun + Artillery)
- **Zero-prediction physics:** No quantum error is predicted before measurement. Instead, pre-staged parallel optical template volleys intercept incoming syndrome bursts at light speed on arrival.
- **Tier 1 (Machine-Gun / Para-Shotty) resolution rate** on a 25-qubit local syndrome patch (resolving weight 0, 1, and 2 local errors in 1 optical intercept cycle):
  - At physical error rate p = 0.001: **99.9998%** of all rounds (and **99.991%** of non-empty error rounds) resolve in Tier 1; only **0.0002%** escalate to Tier 2 (Artillery global MWPM/UF solver), cutting global decoder bandwidth by **442,014.9x**.
  - At physical error rate p = 0.003: **99.9941%** of all rounds (and **99.918%** of non-empty error rounds) resolve in Tier 1; only **0.0059%** escalate to Tier 2, cutting global decoder bandwidth by **16,919.8x**.
- **Exact Tier 1 Latency Budget:**
  - 10 cm 3D crystal optical time-of-flight (n = 1.5): **0.500 ns**
  - #9 HoldGate optical latch/switch: **2.00 ns**
  - SNSPD / fast trigger: **2.50 ns**
  - Local routing: **1.50 ns**
  - **Total Tier 1 Latency: 6.50 ns** per syndrome round.
- **Backlog Margin (zero backlog accumulation):**
  - vs Superconducting surface code (1,000 ns cycle): **153.8x** faster than qubit cycle.
  - vs Solid-State Spin (10,000 ns cycle): **1,538.4x** faster than qubit cycle.
  - vs Trapped-Ion (100,000 ns cycle): **15,383.8x** faster than qubit cycle.

### 3B. Mapped-Miss-Catch Direct Optical Recirculation (Playing Catch)
For a parallel volley of M = 64 optical template pulses per patch (1 HIT, 63 MISS = **98.438%** miss fraction):
- **Naive 4 K Beam-Dump Baseline:** 100% of missed optical power turns into 4 K heat (where every 1 W at 4 K costs 300-1,000 W of room-temperature cryocooler wall power).
- **O-E-O Electrical Conversion & Re-Lasing Baseline:** Photodiode (70% QE) x driver/laser wall-plug (25%) = only **17.23%** round-trip energy recovery (**82.77%** still dumped as heat).
- **the Direct Optical Recirculation Sweep (per-pass loop loss alpha_dB):**

| Loop Loss per Pass (dB) | Pass Transmission (%) | Recirculated Energy (%) | Laser Pump Power Reduction | 4 K Cold-Stage Heat Saved (%) | Engineering Verdict |
|---|---|---|---|---|---|
| **0.15 dB** (3D crystal / ULL SiN) | **96.61%** | **95.10%** | **20.39x** | **95.10%** | Target sweet spot (huge cryogenic & power win) |
| **0.30 dB** (tight integrated loop) | **93.33%** | **91.87%** | **12.30x** | **91.87%** | Strong practical operating point |
| **0.50 dB** (multi-coupler loop) | **89.13%** | **87.73%** | **8.15x** | **87.73%** | Practical upper threshold for >8x gain |
| **1.00 dB** (lossy switch path) | **79.43%** | **78.19%** | **4.59x** | **78.19%** | Moderate benefit; optimize couplers |
| **1.50 dB** (high-loss path) | **70.79%** | **69.69%** | **3.30x** | **69.69%** | Diminishing returns; route miss out to 300 K |

**Key Engineering Rule:** Keep per-pass optical recirculation loss **below 0.50 dB** (ideally 0.15-0.30 dB), and route any residual unrecycled beam dump out of the 4 K stage to a 300 K receiver.

### 3C. Coiled Interlocking Golden-Ratio Loops + Chaos-Curve / Egg-Shell Cavity (,  , #432)
We simulated 4 interlocking recirculation loops fed from a single entry point over 500 base periods with a 0.04 * T0 combiner arrival window:
- **Standard Integer-Ratio Loops [1, 2, 3, 4] * L0:** **1,041** total arrivals -> **790 pair collisions** (**75.89%** collision rate) and **208 triple+ simultaneous pile-ups** at the HoldGate combiner (periodic LCM resonance).
- **the Golden-Ratio Loops [1, phi, phi^2, phi^3] (normalized to identical mean length):** **1,056** total arrivals -> **60 pair collisions** (**5.68%** collision rate, **13.4x lower**) and **12 triple+ pile-ups** (**17.3x fewer pile-ups**).
- **Honest Physics Verdict on Asymmetric / Chaotic Whispering-Gallery Cavities (Egg/Limacon / #432 Chaos-Curve):**
  - A circular whispering-gallery ring (Q = 10^7 at 1550 nm) holds light for **8.229 ns** but radiates isotropically (hard to extract in one direction).
  - An asymmetric/chaotic limacon or egg-shell cavity (Q = 2.3e4, directional emission <40 deg) solves directional beam extraction cleanly, **but** its photon lifetime drops to **0.0189 ns (18.9 ps)** due to chaotic refractive escape.
  - **Optimal Hybrid Design:** Use **coiled interlocking golden-ratio guided-wave loops** for the low-loss recirculation storage buffer (high confinement + 17.3x fewer multi-pulse timing collisions), and use an **asymmetric/chaotic microcavity** only as a fast directional output-coupling port when launching a pulse into free-space 3D crystal optics.

---

## 4. 3D Cluster-Stack Cross-Unit Catch-Spread 

Connecting each all-in-one unit's hot/miss catch-spread directly into the adjacent unit's far side produces two measurable engineering benefits plus one hard physical hop limit:

### 4A. Optical-Power Reuse Hop Limit (Unamplified Cascade Depth)
- **Monolithic Crystal-to-Crystal AR Butt-Coupling (0.15 dB/hop):** **20 hops** before hitting -3 dB (50% power), **40 hops** to -6 dB (25% power).
- **Modular Clear-Rack Pluggable Optical Connector (0.50 dB/hop):** **6 hops** to -3 dB, **12 hops** to -6 dB.
- **Standard Fiber-Coupled Connector (1.00 dB/hop):** **3 hops** to -3 dB, **6 hops** to -6 dB.
- **Design Rule:** Crystal-to-crystal free-space stacks support **16-20 units** in an unamplified cross-unit catch-spread chain; modular rack connectors require an optical refresh/amplifier stage every **4-6 units**.

### 4B. Thermal Load Balancing During a 3x Local Error-Burst Storm (Unit 0 = 30 mW, Neighbors = 10 mW, 0.15 dB/hop)

| Cluster Stack Size (N Units) | Isolated Unit Peak Heat (mW) | Cluster-Stack Peak Heat (mW) | Cluster Mean Heat (mW) | Peak Hotspot Reduction (%) |
|---|---|---|---|---|
| **1 (Isolated)** | 30.000 | 30.000 | 30.000 | **0.00%** |
| **2 Units** | 30.000 | 20.173 | 20.000 | **32.76%** |
| **4 Units** | 30.000 | 15.262 | 15.000 | **49.13%** |
| **8 Units** | 30.000 | 12.812 | 12.500 | **57.29%** |
| **16 Units** | 30.000 | 11.599 | 11.250 | **61.34%** |

**Verdict:** Cross-unit catch-spread is physically sound and reduces local burst hotspots by **49.13% (4-unit stack)** to **61.34% (16-unit stack)** while keeping total cluster energy strictly conserved. Optional small-amount **GEM** / **HyperID** roles fit cleanly as deterministic unit-identity tagging and optical-lane routing metadata across cluster hops.

---

## 5. Angled / Oblique-Incidence Para-Shotty Launch (+) - NEW

project : angled shottys if needed, . Model 4 uses exact Fresnel equations (air n = 1.0 to the medium) and a stated geometry: beam 1/e^2 radius 0.5 mm, source-to-surface standoff 50 mm, so the source aperture half-angle is 0.57294 deg and any incidence above 0.28647 deg already steers the specular reflection outside the source aperture.

### 5A. Back-reflection into the emitter
- Straight-on (0 deg): the specular reflection retraces the launch path, and 100% of it overlaps the source mode. Uncoated normal-incidence reflectance: fused silica **3.300377%** (return loss 14.814 dB), YAG **8.382208%** (10.766 dB), diamond **17.196883%** (7.646 dB). That is exactly the feedback that normally forces a bulky isolator (typical 0.5-1.0 dB insertion loss per pass, plus magnets that are awkward at 4 K).
- Oblique: the reflected ray leaves at 2 x incidence angle from the source axis. At 10 deg incidence the lateral offset at the 50 mm source plane is **18.1985 mm**, and the Gaussian source-mode overlap is **10^-575.329** - effectively zero for any practical purpose, for BOTH polarizations. At 15 / 20 / 30 deg the overlap falls to 10^-1447.648 / 10^-3057.816 / 10^-13028.834. At 45 deg and at Brewster the reflected beam leaves sideways or backward (separation >= 90 deg) and never returns toward the source plane at all.
- Verdict: geometric walk-off, not the Brewster null, is what removes back-reflection into the emitter. It works for s and p polarization alike, so a modest 10-20 deg launch already removes the need for an isolator.

### 5B. Brewster angle for p-polarized pulses

| Medium | n | Brewster angle (deg) | R normal (%) | R_p at 10 deg (%) | R_p at 20 deg (%) | R_p at 30 deg (%) | R_p at 45 deg (%) | R_p at Brewster (%) | R_s at Brewster (%) | Brewster tolerance (deg) for R_p <= 0.1 x R_normal |
|---|---|---|---|---|---|---|---|---|---|---|
| Fused silica (1550 nm) | 1.444 | **55.2966** | 3.300377 | 3.16079733 | 2.73918296 | 2.03734265 | 0.62092805 | **0** | 12.371428 | +/- 5.20 |
| YAG crystal | 1.815 | **61.1468** | 8.382208 | 8.10007233 | 7.2458318 | 5.80891076 | 2.70287627 | **0** | 28.543174 | +/- 5.56 |
| Diamond | 2.417 | **67.5234** | 17.196883 | 16.76170088 | 15.43666106 | 13.17314381 | 7.97795586 | **0** | 50.081594 | +/- 5.51 |

- At Brewster, p-polarized light has zero interface reflection, so p transmission is 100% through an uncoated surface; but s reflection RISES to 12.371428% (silica), 28.543174% (YAG), 50.081594% (diamond). Brewster therefore only helps if the volley polarization is held strictly p, and it costs a large footprint.

### 5C. HIT vs MISS spatial separation
- The reflected (MISS) beam separates from the source axis by 2 x incidence: **20 deg at 10 deg incidence, 30 deg at 15, 40 deg at 20, 60 deg at 30, 90 deg at 45**. So missed pulses fly off to a side catcher instead of bouncing back down the launch line, which is exactly the mapped-miss-catch geometry. The HIT (transmitted / matched) path continues forward to the correction trigger.

### 5D. Honest tradeoffs of oblique launch
- Elliptical footprint (1/cos incidence): 10 deg **1.01543**, 15 deg **1.03528**, 20 deg **1.06418**, 30 deg **1.1547**, 45 deg **1.41421**; Brewster silica **1.75646**, YAG **2.07225**, diamond **2.61571**.
- Irradiance cosine factor: 0.98481 (10 deg), 0.93969 (20 deg), 0.86603 (30 deg), 0.70711 (45 deg).
- Off-axis astigmatism of a thin spherical lens, f = 25 mm, focal split f (1/cos - cos): 10 deg **0.76547 mm**, 20 deg **3.11213 mm**, 30 deg **7.21688 mm**, 45 deg **17.67767 mm**.
- Polarization sensitivity: R_s and R_p diverge with angle, so mixed-polarization volleys see different miss-path power; keep the volley linearly polarized or use AR coatings on the miss path.
- Alignment: reflected direction moves 2x the launch-angle error, so mount tolerance is tighter than straight-on; but the Brewster null itself is broad (+/- 5.2 to 5.56 deg before R_p reaches 10% of normal reflectance).

### 5E. Corrective optics that make angled launch clean (lens)
- **Wedge prism** (fused silica): thin-prism deviation (n - 1) x wedge angle = **2.22 deg** (5 deg wedge), **4.44 deg** (10 deg), **6.66 deg** (15 deg). Lets the emitter stay mechanically straight while the beam leaves oblique; two counter-rotating wedges (Risley pair) give adjustable angle.
- **Off-axis parabolic (OAP) mirror**: focuses or collimates an oblique beam with no chromatic aberration and no central obscuration, so it suits broadband or multi-wavelength volleys.
- **Cylindrical / toric lens**: adds different power in the tangential and sagittal planes, cancelling the 0.76547-3.11213 mm astigmatic split at 10-20 deg and restoring a round spot on the template plane.
- **Brewster-cut facet**: cuts the entry face so a p-polarized beam meets it at the Brewster angle, giving zero p reflection without tilting the beam axis inside the crystal.
- **Recommended launch:** 10-20 deg oblique with p-polarized volley, wedge or OAP steering, and a toric corrector. This keeps footprint elongation at or below 1.06418 and astigmatism at or below 3.11213 mm (f = 25 mm) while removing source back-coupling. Use Brewster only where p-polarization is guaranteed and the larger elliptical footprint is acceptable.

---

## 6. Emitter Count and 3D Geometry Sweep (Para solo, 3 stack, tripod, etc.) - NEW

Model 5 places emitter heads on the unit and measures 3D localization with the information matrix J = sum_k (I - u_k u_k^T), where u_k is each beam axis (a beam constrains the two directions transverse to it, not depth along it). Power assumes 10 mW optical volley per emitter head.

| Configuration | N | J eigenvalues | 3D rank (of 3) | Worst-axis info (lambda_min) | Isotropy (min/max) | Head-on emitter pairs | Nearest approach to head-on (deg) | Beam crossings at center | Power (mW) | Worst-axis info per watt |
|---|---|---|---|---|---|---|---|---|---|---|
| Solo angled | 1 | 0, 1, 1 | 2 (depth ambiguity) | 0 | 0 | 0 | n/a | 0 | 10 | 0 |
| Dual opposed 180 deg | 2 | 0, 2, 2 | 2 (depth ambiguity) | 0 | 0 | **1** | 0 | 1 | 20 | 0 |
| Dual stereo 90 deg | 2 | 1, 1, 2 | 3 | 1 | 0.5 | 0 | 90 | 1 | 20 | 50 |
| 3-stack vertical, parallel | 3 | 0, 3, 3 | 2 (depth ambiguity) | 0 | 0 | 0 | 180 (parallel) | 3 | 30 | 0 |
| **3-way 120 deg tripod** | 3 | 1.5, 1.5, 3 | **3** | **1.5** | 0.5 | **0** | **60** | **3** | **30** | 50 |
| Quad 90 deg planar | 4 | 2, 2, 4 | 3 | 2 | 0.5 | **2** | 0 | 6 | 40 | 50 |
| Tetrahedral | 4 | 2.666667, 2.666667, 2.666667 | 3 | 2.666667 | **1.0** | 0 | 70.5288 | 6 | 40 | 66.6667 |
| Hex ring 60 deg | 6 | 3, 3, 6 | 3 | 3 | 0.5 | **3** | 0 | 15 | 60 | 50 |
| Cube corners | 8 | 5.333333, 5.333333, 5.333333 | 3 | 5.333333 | 1.0 | **4** | 0 | 28 | 80 | 66.6667 |

Honest readings:
- **Solo, dual opposed 180 deg, and a parallel 3-stack all have lambda_min = 0**: they cannot localize along the shared beam axis, so they leave a depth blind direction. A vertical stack of parallel beams adds brightness and redundancy but NOT a new viewing direction.
- **Every even planar ring (2 opposed, 4 quad, 6 hex) and the 8 cube corners contain head-on pairs**, so a through-going or missed beam can fire straight into the opposite emitter head.
- **The 3-way 120 deg tripod is the smallest layout with full 3D rank and zero head-on pairs.** Its nearest emitter-to-opposite-direction gap is 60 deg, so the far side of each emitter lands on the opposite flat face, which is exactly where a catcher goes.
- **Tetrahedral (N = 4) is the most isotropic** (isotropy 1.0 vs 0.5 for the planar tripod) and has no head-on pairs, but costs 40 mW vs 30 mW, doubles crossings (6 vs 3), and needs emitters on faces that a hex prism does not have in a symmetric 3D arrangement.
- Beyond N = 4 the worst-axis info per watt stays flat (50 per watt for planar rings, 66.6667 for tetrahedral/cubic symmetry) while crossings climb to 15 and 28 and head-on pairs appear: diminishing returns.
- **Winner for emitter count and geometry: N = 3, 3-way 120 deg tripod**, with tetrahedral N = 4 as the upgrade if a 3D outer shell is used and isotropy matters more than power and crossings.

---

## 7. Outer Shell Shape for Single Unit + 3D Cluster-Stack Tiling  - NEW

| Outer shape | Flat coupling faces | Opposite flat face for each face? | Hosts 3-way 120 deg tripod emitters with catchers opposite? | Head-on emitter risk | X-Y tiling fill fraction | True 3D space-filling | Fab complexity |
|---|---|---|---|---|---|---|---|
| **Hexagonal prism** | 6 sides at 60 deg | Yes (180 deg opposite) | **Yes**: 3 alternating faces at 120 deg = emitters, 3 opposite faces = catchers / flush cross-unit catch-spread ports | None with tripod | **1.0** (honeycomb) + vertical Z stacking | No (prism extrusion) | Low-moderate |
| Cube | 4 sides at 90 deg | Yes | No (90 deg spacing cannot hold a symmetric 120 deg tripod) | Yes if emitters face opposing faces unless offset | 1.0 | Yes | Low |
| Cylinder | 0 flat sides | No | No, needs added flats | None inherent | **0.9068996821171089** (curved gaps) | No | Low; best pressure shape for UHV Option 3 |
| Triangular prism | 3 sides at 120 deg | No (opposite a face is a 60 deg edge) | Emitters yes, but catchers land on sharp 60 deg corners | None | 1.0 | No | Low |
| Truncated octahedron (Kelvin cell) | 14 total (8 hex + 6 square) | Yes | Yes, multiple directions | None inherent | n/a | **Yes** | High |
| Rhombic dodecahedron | 12 total | Yes | Yes, multiple directions | None inherent | n/a | **Yes** | High |

- Hex face width = flat-to-flat width / sqrt(3) = **0.5773502691896258** x flat-to-flat.
- **Recommended outer shape: hexagonal prism** for Options 1 and 2 and for X-Y cluster tiling, because it pairs the winning 3-way tripod with opposite flat catcher faces, tiles flush at fill fraction 1.0, stacks vertically, and matches the #152-#154 hex-comb. For true isotropic 3D cross-unit handoff in all directions, the truncated octahedron or rhombic dodecahedron is the long-term upgrade at higher fabrication complexity. For Option 3 (UHV) the vacuum vessel stays cylindrical, with a hex-comb inner frame or flat coupling windows.

---

## 8. Monolithic Cone-Funnel / Diamond-Faceted Micro-Channel Prism Manifold (+) - NEW

Concept: 1 master laser, or 3 master feeds on the 3 alternating tripod walls of the hex prism, enters a monolithic prism / reverse-prism block through angled, reflective-coated micro-channels whose inlets are tapered cone funnels (conical or diamond-cut pyramidal funnels meeting edge-to-edge). The funnels split the input into the Para-Shotty multi-beam spread; opposite-wall catchers reuse misses as before.

### 8A. Fill factor: flat drilled holes vs edge-to-edge funnel mouths (100 um holes on 300 um pitch)
- Flat 100 um holes, square lattice: fill **0.08726646259971647** (8.7266% of the wall catches light; 91.2734% hits dead wall).
- Flat 100 um holes, hex lattice: fill **0.10076663134634545** (10.0767%).
- Edge-to-edge pyramidal / hex-mouth funnels, loss only from the shared rim wall:

| Shared rim wall (um) | Funnel mouth fill | Gain vs flat square-lattice holes (x) |
|---|---|---|
| 2 | 0.986711111111111 | 11.306876453066138 |
| 5 | 0.9669444444444444 | 11.080367138057753 |
| 10 | 0.9344444444444444 | 10.707944571222718 |
| 20 | 0.8711111111111112 | 9.982198030723676 |

(Gain factors = funnel fill / 0.08726646259971647, computed from the script values.)

### 8B. Etendue limit: concentrating area widens divergence
Invariant n d sin(theta). With a near-collimated 0.5 deg input half-angle:

| Taper ratio mouth/exit | Minimum output half-angle (deg) | Divergence growth (x) |
|---|---|---|
| 1.5 | 0.750012 | 1.500024 |
| 2.0 | 1.000038 | 2.000076 |
| 3.0 | 1.500152 | 3.000305 |
| 4.0 | 2.000381 | 4.000762 |
| 5.0 | 2.500762 | 5.001524 |

Honest reading: a funnel cannot make a beamlet both smaller and better collimated. A 2:1 to 3:1 taper keeps the output half-angle at 1.000038-1.500152 deg for a 0.5 deg input, which a micro-collimating exit facet or microlens can re-collimate. Ratios of 4:1 and above push divergence past 2 deg and need stronger re-collimation.

### 8C. Reflective funnel wall loss (throughput = R^N for N wall hits)

| Wall reflectivity R | 1 hit | 2 hits | 3 hits | Loss after 3 hits (%) |
|---|---|---|---|---|
| 0.990 | 0.99 | 0.9801 | 0.970299 | 2.9700999999999977 |
| 0.995 | 0.995 | 0.990025 | 0.985074875 | 1.4925124999999984 |
| 0.999 | 0.999 | 0.998001 | 0.997002999 | 0.2997000999999999 |

### 8D. Diffraction vs aperture diameter at 50 mm

| Wavelength (nm) | D (um) | Airy half-angle (deg) | Gaussian half-angle (deg) | Rayleigh range (mm) | Airy disk diameter at 50 mm (um) | Gaussian 1/e^2 diameter at 50 mm (um) | Spread ratio at 50 mm |
|---|---|---|---|---|---|---|---|
| 1550 | 5 | 21.669263811847735 | 11.307444094484897 | 0.012667712312862069 | 39732.70637298191 | 19735.21357678063 | 3947.042715356126 |
| 1550 | 20 | 5.417315952961934 | 2.826861023621224 | 0.2026833970057931 | 9483.27607857735 | 4933.843772361632 | 246.6921886180816 |
| 1550 | 50 | 2.166926381184773 | 1.1307444094484898 | 1.2667712312862067 | 3783.8042298731098 | 1974.154578347771 | 39.483091566955416 |
| 1550 | 100 | 1.0834631905923866 | 0.5653722047242449 | 5.067084925144827 | 1891.2254319438005 | 991.81478855826 | 9.9181478855826 |
| 1550 | 250 | 0.4333852762369547 | 0.22614888188969792 | 31.669280782155173 | 756.4144259108845 | 467.21670771544393 | 1.8688668308617757 |
| 1550 | 500 | 0.21669263811847736 | 0.11307444094484896 | 126.67712312862069 | 378.20180320790917 | 537.5387083663041 | 1.0750774167326083 |
| 737 | 5 | 10.303385438278568 | 5.376507288797011 | 0.026641728744825247 | 18179.18391794845 | 9383.776776784493 | 1876.7553553568985 |
| 737 | 20 | 2.575846359569642 | 1.3441268221992528 | 0.42626765991720394 | 4498.731251464988 | 2346.029113157485 | 117.30145565787424 |
| 737 | 50 | 1.0303385438278567 | 0.5376507288797011 | 2.664172874482525 | 1798.473868329722 | 939.7086867562731 | 18.79417373512546 |
| 737 | 100 | 0.5151692719139284 | 0.26882536443985056 | 10.6566914979301 | 899.1642311901339 | 479.72711408810306 | 4.797271140881031 |
| 737 | 250 | 0.20606770876557134 | 0.10753014577594024 | 66.60432186206312 | 359.6575507540425 | 312.6053368684034 | 1.2504213474736137 |
| 737 | 500 | 0.10303385438278567 | 0.05376507288797012 | 266.41728744825247 | 179.82819384350307 | 508.7293230782476 | 1.0174586461564952 |

Sweet spot: exit apertures of **250-500 um** keep beamlets tight over 50 mm (spread ratio 1.8688668308617757 and 1.0750774167326083 at 1550 nm; 1.2504213474736137 and 1.0174586461564952 at 737 nm). At 100 um and below the beamlet spreads 4.8-3947x and washes out. Note the Gaussian 1/e^2 diameter at D = 500 um (537.5387083663041 um) is set by the large starting waist, while its Airy disk is smaller; both say 500 um stays collimated. Because the EXIT diameter sets diffraction, a funnel that tapers a 300 um mouth 2:1 down to 150 um pays in divergence; prefer exits >= 250 um, or re-collimate at the exit.

### 8E. Cryo heat and hardware: 64 internal diodes vs 1 or 3 external master lasers
Assumptions: 64 beamlets at 1 mW optical each (64 mW total); funnel fill with 5 um rim (0.9669444444444444); 2 wall hits; exit coupling 0.98; light landing on rim walls assumed reflected back out rather than absorbed.

| Design | Wall-plug / wall R | Heat at 4 K (mW) | Feedthroughs | Heat reduction vs 64 diodes at eta 0.20 (x) | vs eta 0.35 (x) |
|---|---|---|---|---|---|
| 64 internal laser diodes | eta 0.20 | 256.0 | 64 electrical | 1 | - |
| 64 internal laser diodes | eta 0.35 | 118.85714285714288 | 64 electrical | - | 1 |
| External master + passive funnel manifold | R 0.990 | 2.7220811694597056 | 1 or 3 optical | 94.04568933218562 | 43.66407004708619 |
| External master + passive funnel manifold | R 0.995 | 2.0312588818441024 | 1 or 3 optical | 126.03021815101548 | 58.514029855828625 |
| External master + passive funnel manifold | R 0.999 | 1.486053187494026 | 1 or 3 optical | 172.26839668619138 | 79.98175560430316 |

Manifold throughput: 0.928748205 (R 0.990), 0.9381531901388889 (R 0.995), 0.94571129205 (R 0.999). Master input needed: 68.90995821628533, 68.21913592866973, 67.67393023431966 mW. Using 3 tripod feeds instead of 1 does not change the absorbed heat in this model, but splits power across 3 walls and gives per-wall redundancy.

---

## 9. Sacrificial Prism + Multi-Wavelength Dispersive Laser Micromachining  - NEW

### 9A. Chromatic dispersion through prisms (real Sellmeier equations)
Index checks: fused silica 1.4584027179559167 at 589.3 nm; SF11 1.7847141030246312 at 587.6 nm; diamond 2.4172592240651416 at 589.3 nm. All wavelengths share one incidence angle, the minimum-deviation incidence for 532 nm.

| Material | Apex (deg) | Common incidence (deg) | n 355 | n 405 | n 532 | n 800 | n 1064 | Total spread 355-1064 nm (deg) |
|---|---|---|---|---|---|---|---|---|
| Fused silica | 60 | 46.916009920038476 | 1.4760718803801622 | 1.4695810210223692 | 1.4607063448921334 | 1.4533172548587419 | 1.4496309898590634 | **2.2248613239971604** |
| SF11 | 60 | 63.819578974158034 | 1.886715623562793 | 1.8421320391100127 | 1.7948183751774518 | 1.7646199182364841 | 1.7538956289907561 | **22.423155602365135** |
| Diamond | 30 | 38.8952875747407 | 2.489319941360385 | 2.461896390723999 | 2.4260156235820585 | 2.4000608021041216 | 2.3914125320460036 | **3.7606400324190687** |

Adjacent angular separations (deg):

| Material | 355->405 | 405->532 | 532->800 | 800->1064 |
|---|---|---|---|---|
| Fused silica | 0.5536599169857368 | 0.7489132725118139 | 0.6167841220016825 | 0.30550401249792714 |
| SF11 | 10.504304745408916 | 7.005812707413995 | 3.6934369229494592 | 1.219601226592765 |
| Diamond (30 deg apex) | 1.0731174573876743 | 1.3801367564435267 | 0.9826941698134348 | 0.3246916487744329 |

Honest notes:
- A 60 deg diamond prism cannot pass the symmetric ray: maximum apex for minimum-deviation transmission is **47.371013293028284 deg** for diamond (fused silica 85.29309900386743, SF11 64.01382612579887), so diamond is modeled with a 30 deg apex.
- SF11 gives by far the largest angular spread (22.423155602365135 deg), useful for widely separated channel angles, but SF11 absorbs strongly at 355 nm, so UV use of SF11 is doubtful; fused silica or diamond suit UV.
- Deviation at common incidence, SF11 at 355 nm: 85.14927540113898 deg.

### 9B. Diffraction-limited focal spot vs wavelength

| Wavelength (nm) | Gaussian waist radius w0, NA 0.5 (um) | Airy diameter, NA 0.5 (um) | Gaussian waist radius w0, NA 0.8 (um) | Airy diameter, NA 0.8 (um) |
|---|---|---|---|---|
| 355 | 0.45200003838098274 | 0.8662 | 0.2825000239881142 | 0.5413749999999999 |
| 405 | 0.5156620156177409 | 0.9882000000000001 | 0.32228875976108806 | 0.617625 |
| 532 | 0.6773634377991066 | 1.2980800000000001 | 0.42335214862444165 | 0.8113 |
| 800 | 1.0185916357881302 | 1.952 | 0.6366197723675814 | 1.22 |
| 1064 | 1.3547268755982131 | 2.5961600000000002 | 0.8467042972488833 | 1.6226 |

Ultrafast note: with femtosecond pulses, nonlinear multi-photon absorption confines modification to the high-intensity core of the focus, so FLICE (femtosecond laser irradiation followed by chemical etching) can write internal features smaller than the linear spot; the final channel size also depends on etch selectivity and time. Ablation drilling of the channels themselves stays near the linear spot sizes above.

### 9C. Sacrificial cap taper-shrinking: Delta_D = 2 t_sac tan(theta_taper)

| Ablation wall taper (deg) | t_sac 100 um | t_sac 250 um | t_sac 500 um | t_sac 1000 um |
|---|---|---|---|---|
| 5 | 17.497732705184802 | 43.744331762962005 | 87.48866352592401 | 174.97732705184802 |
| 10 | 35.265396141692996 | 88.1634903542325 | 176.326980708465 | 352.65396141693 |
| 15 | 53.58983848622454 | 133.97459621556135 | 267.9491924311227 | 535.8983848622454 |

(Values are entrance-bore diameter reduction in um after the sacrificial layer is removed.) Removing the sacrificial prism takes away the wide entrance crater and the surface spatter / heat-affected zone, leaving the narrower, straighter part of each channel at the working prism surface. The formula assumes a straight conical taper through the sacrificial layer; real ablation tapers can curve, so treat these as geometric estimates.
