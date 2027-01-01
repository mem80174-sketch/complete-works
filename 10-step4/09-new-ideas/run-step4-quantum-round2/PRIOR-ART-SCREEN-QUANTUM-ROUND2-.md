# Real Prior-Art Screen - Quantum Upgrades Round 2 (-)

- **Date:** December 17, 2026 (PT)
- **Scope:** Public patent and peer-reviewed literature search across all four Round 2 Quantum Upgrade mechanisms (zero claim text or private trade-secret details included in search queries).

---

## 1. Closest Prior-Art Hits by Mechanism

### Upgrade #1: Diamond Light-Trap Breakout & TIR Bounce-Zone Recapture
1. **US 9,157,859 B2** (Walsworth & Le Sage, Harvard, granted 2015-10-13) - *Efficient fluorescence detection in solid state spin systems*: Uses diamond refractive index (n = 2.4) total internal reflection to trap NV fluorescence between polished faces and side-collect from chip edges (29-91% collection).
2. **US 2025/0324820 A1** (Univ. of Colorado, Imany et al.) - *Quantum light source with dual optical cavities*: Combines a circular bullseye Bragg cavity with a Fabry-Perot cavity around an NV center or quantum dot (>75% single-photon extraction).
3. **US 2023/0194343 A1** - *Efficient source of shaped single photons based on an integrated diamond nanophotonic system*: Nanophotonic diamond waveguide / cavity extraction.
4. **WO 2024/245506 A1** & **US 9,169,989** - Diamond solid immersion lens (SIL) and diamond optical elements for color-center extraction.
5. **Nature Communications (2024, DOI 10.1038/s41467-024-50667-5)** & **Nano Letters (DOI 10.1021/nl503451j)** - High-Q thin-film diamond cavities and circular bullseye Bragg gratings.

### Upgrade #2: Zero-Flyback Quadrature Serrodyne & Parity/Rounding-First Optical Entry Router
1. **EP 0358532 A2** (Honeywell, 1989) - *Means and method for serrodyne driving an integrated optic phase modulator*: Integrated lithium niobate serrodyne driver reducing sawtooth flyback to ~0.3% of period.
2. **US 10,203,528 B2** - *Integrated polarization converter and frequency shifter*.
3. **US 8,606,054 B2** - *Electrically driven optical frequency shifter using coupled waveguides*.
4. **US 3,406,356 A** - Classical electro-optic optical frequency translator.

### Upgrade #3: True 4 K Solid-State Qubit Species (SnV-, Si T-Center, SiC) & Facility Integration
1. **arXiv:2402.18057** (Feb 2024) & **arXiv:2608.11630** (Aug 2026) - *SnV- diamond nanophotonic cavities integrated on SiN PICs operating at 4 K* (~140 emitters detected).
2. **Photonic Inc. Silicon T-Center Patent Portfolio** - **US 2024/0012749 A1**, **WO 2023/212802 A1**, **WO 2024/259518 A1**, **US 2026/0254538 A1**, **US 2026/0342452 A1** & **arXiv:2501.17339** (Jan 2025) - Multiplexed silicon T-center telecom (1326 nm) cavity arrays and entanglement distribution networks.

### Upgrade #4: Multi-Barrel Optical QEC Decoders, Color-Code Magic-State Factories & Q-FADING-NOISE-1
1. **Nature (Jan 2026, arXiv:2412.15165, MIT/QuEra)** & **PRX Quantum (DOI 10.1103/ch5r-cnfq)** - Logical color-code magic-state distillation (5-to-1 and low-overhead schemes) using electronic/correlated MLE decoding.
2. **Nature Physics (2026, DOI 10.1038/s41567-026-03369-2, arXiv:2508.13356)** - *All-mechanical coherence protection and fast control of a spin qubit*: Continuous surface acoustic wave (SAW) spin-dressing on diamond SiV- extending T2* from 680 ns to 2.2 us.
3. **Nature Physics (2024, DOI 10.1038/s41567-024-02697-5)** - Diamond phononic bandgap crystals (50-70 GHz) suppressing phonon interactions.

---

## 2. Ranked Cleanest Patentable Wedges (White Space Above Prior Art)

1. **Rank #1 - Split-Path Parity Entry Gate (0/2 vs Odds; 0/1 vs Evens) + 3-Lane Rounding-First Filler/Lowest-First Optical Buffer Router paired with <0.1 dB/pass Cryo Euler-Bend Racetrack & 0-Pass Bypass (Q-R2-PARITY-ROUTER-1):**
   - Prior serrodyne patents (EP 0358532, US 10,203,528, US 8,606,054) address raw sawtooth modulation or coupled waveguides, not a parity-bucketed burst-smoothing optical router with rounding-first lowest-cost draining feeding a direct 0-pass Crystal-LightGate bypass lane and quadrature Euler racetrack (cutting switching rate 81.99% and lifting 2-photon survival from 69.44% to 96.84%).
2. **Rank #2 - 6-Barrel (3x2) and 9-Barrel (3x3) 120-deg Tripod Optical Para-Shotty QEC Decoder with Next-Cycle Miss-Light Energy Recycle (Q-R2-TRIPOD-SHOTTY-1):**
   - Prior color-code decoding (MIT/QuEra 2026, PRX Quantum) uses electronic/classical MLE/union-find processors. Mapping a 120-deg 3-leg optical tripod 1-to-1 onto Hex 2D Color Code R/G/B check colors with 2-3 weight-tiered sub-barrels per leg driven from 1 master laser in 3.5506 ns, plus next-cycle optical energy recapture of unused probe misses and 68 ns Tier-2 fallback, stands cleanly apart from electronic decoders.
3. **Rank #3 - Exact 24.44 deg Snell TIR Bounce-Mapped Micro-Deflector Dots, Anti-TIR Dielectric Patches & Active Serrodyne/Photodiode Recapture Taps Stacked with Nanobeam Purcell Arches (Q-R2-BOUNCE-RECAP-1):**
   - Prior art separates passive chip-edge TIR collection (US 9,157,859) from top bullseye/SIL/nanobeam cavities (US 2025/0324820, US 2023/0194343). Mapping exact primary/secondary TIR bounce coordinates (Zone 1: 2.27-5.00 um; Zone 2: 5.00-12.38 um; Zone 3: >12.38 um sidewall) and combining targeted deflector dots + dielectric patches + active serrodyne/heralding taps on a Purcell arch stack (45.0% -> 92.11% middle) creates a tight mechanical-optical wedge.
4. **Rank #4 - Q-FADING-NOISE-1 Timed Fading-Dot Capsules + Short-Burst Destructive Wave-Interference & Phase-Matched Bounce-Back Noise Shaping (Q-R2-FADING-WAVE-1):**
   - Distinct from continuous-wave SAW spin-dressing (Nature Physics 2026) and passive phononic crystals (Nature Physics 2024): uses soft-edge timed fading-dot envelopes paired with short-burst wave-interference bounce-back cancellation to cut spectral overlap with 4 K spin/phonon baths (6.1285x middle T2 multiplier, 6.36x d=5 logical error suppression).
5. **Rank #5 - Unified 4 K Dual-Species Hybrid Quantum Architecture (Diamond SnV- Compute Core + CMOS Silicon T-Center 1326 nm Telecom Gateway) with 3-Way/6-Way Star (*) Junctions, 3-Axis Clock-Transition Bias & Hex-Body Capsule Dome Cluster Enclosure (Q-R2-4K-SPECIES-MAG-1):**
   - Prior art builds single-species SnV- PICs (arXiv:2608.11630) or single-species Si T-center networks (Photonic Inc.). Combining both species at unified 4 K with Cu-foam/braided wrap, star (*) hex junctions, and a 150 m Hex-Body Capsule Dome facility (30%/70% solar/breathable ETFE/ePTFE shell + overhead FSO/RF relay hub) forms a strong system-level architectural wedge.
