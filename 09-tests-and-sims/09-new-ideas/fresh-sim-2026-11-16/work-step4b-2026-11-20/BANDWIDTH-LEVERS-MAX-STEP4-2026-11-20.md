# MAX STEP 4: how to add more bandwidth, does the full stack crush 2.8, and better optical methods 
20 Nov 2026, PT. Mode 600. Part of the max step-4 run (embedded in STEP4B-FULL-WRITEUP). Model values (A), worst/mid/best. PUBLIC baselines: HBM4 >2.8 TB/s per stack (Micron, a one-direction peak); Intel OCI ~5 pJ/bit, roadmap ~3 pJ/bit; Ayar TeraPHY 16 colours x 32 Gb/s; ring drift ~0.07-0.1 nm/K. Model / pointer, not proof. optional-engineering options appear only as codes S1-S5 (and combination card S6); their content is in the sealed file.

## 0. Plain answer

- **Baseline (bottom-up energy model):** worst 0.403 / mid 1.712 / best 4.997 TB/s. Mid energy 1.577 pJ/bit, of which SerDes/clocking is 1.0 (the biggest piece), laser 0.199, receiver 0.25, modulator 0.1, ring tuning 0.028. Mid is link-power-limited; best is store-feed-limited.
- **Does the full step-4 stack alone crush 2.8?** Best case: yes (9.994 TB/s, store-feed-limited). Mid: **no** (1.973 TB/s, still link-power-limited). Worst: no (0.445). Exhaustive on/off of all 7 of the knobs (128 combinations): 0 clear 2.8 in mid. So yes, the owner needs the new levers below, not just a re-run of what is on record.
- **What moves mid past 2.8:** no single lever. The smallest sets have **4 levers** (15 such sets). Every one of them needs (1) **wide-and-slow lanes with no SerDes** (P8, PUBLIC direction), (2) **lower optical-store energy per bit** (P13), (3) **more store capacity** (more banks or the layered store), plus or instead (4) one power lever (better laser efficiency, a bigger link budget, or the energy-saving combos). 2 of the sets use only generic/public levers; 13 use the parts or sealed options (details on sealed card S6).
- **The stack + public optical improvements, mid:** 5.0 TB/s (about 1.8x HBM4), now capped by the optical store's power budget, at ~0.832 pJ/bit, ~45,048 lanes and ~55.6 W link power (needs the bigger budget). Best: 19.988 TB/s. Worst: 1.274 TB/s (still under 2.8).
- **Doubling (5.6) in mid:** not reached by any combination (ceiling ~5.0 TB/s, set by how much power the optical store may use x its energy per bit). Best case doubles easily (store capacity levers alone).
- **Gate, in order:** (1) the optical store's feed rate AND its energy per bit; (2) link energy per bit, mainly SerDes/clocking; (3) the link power budget and removing that heat; (4) lane count, which brings edge space and alignment (tens of thousands of lanes in the mid winning set); (5) ring heat-tuning. TwinPath adds no bandwidth (latency only). PAM-4 does not help in this power-limited regime (more energy per bit).

## 1. Every lever alone (TB/s achieved; 2.8 = PUBLIC HBM4)

| Code | Lever | Origin | worst | mid | best | Mid past 2.8 alone? |
|---|---|---|---|---|---|---|
| P1 | more lanes: 2x tighter waveguide/fibre pitch and 2x density | PUBLIC direction | 0.403 | 1.712 | 4.997 | no |
| P3 | more colours: large-FSR rings / cascaded filters (FSR x1.6) | PUBLIC direction | 0.417 | 1.743 | 4.997 | no |
| P4 | PAM-4 modulation (2 bits per symbol; +4.8 dB sensitivity penalty, FEC energy, +3% overhead) | PUBLIC | 0.295 | 1.303 | 4.997 | no |
| P5 | polarisation multiplexing (x2 lanes per colour; +0.7 dB loss) | PUBLIC | 0.384 | 1.675 | 4.997 | no |
| P6 | comb laser / better wall-plug efficiency (x1.8) | PUBLIC direction | 0.456 | 1.817 | 4.997 | no |
| P7 | athermal / low-power-tuned rings (tuning power x0.25) | PUBLIC direction | 0.413 | 1.736 | 4.997 | no |
| P8 | wide-and-slow lanes, no SerDes, forwarded clock (only lanes <=32 Gb/s) | PUBLIC direction | 0.543 | 2.007 | 4.997 | no |
| P9 | lower-loss couplers and waveguides (-2 dB) | PUBLIC direction | 0.446 | 1.797 | 4.997 | no |
| P11 | raise the link power budget (+43%, e.g. 35 -> 50 W mid; needs the heat removed) | engineering choice | 0.576 | 2.007 | 4.997 | no |
| P12 | more optical-store banks (x2) | the store, generic lever | 0.403 | 1.712 | 8.412 | no |
| P13 | lower optical-store energy per bit (x0.5) | the store, generic lever | 0.403 | 1.712 | 4.997 | no |
| H1 | the pillar / prism vertical light-in shapes (geometry set = the pillars) | the | 0.389 | 1.686 | 4.997 | no |
| H2 | TwinPath (shortens flight time; adds no bandwidth) | the | 0.403 | 1.712 | 4.997 | no |
| H3 | HoldGate store stacked in the HBM layers (store layers x2) | the | 0.403 | 1.712 | 8.412 | no |
| H4 | the cooling family + spreader (direct holes, aimable nozzles, egg/tight enclosure, BAs/enriched c-BN): die T down | the (public materials) | 0.405 | 1.716 | 4.997 | no |
| H5 | the TS-M02 TIR-safe spacer on prism/pillar faces (-0.5 dB coupling) | the | 0.403 | 1.712 | 4.997 | no |
| H6 | the speed-boost / slow-down scheduling (effective, bursty traffic only; not peak) | the | 0.403 | 1.712 | 4.997 | no |
| H7 | the energy-saving combos freeing power for the link (+10/15/20% budget) | the | 0.443 | 1.969 | 4.997 | no |
| S1 (sealed) | sealed option S1 | OPTIONAL (sealed) | 0.403 | 1.712 | 8.412 | no |
| S2 (sealed) | sealed option S2 | OPTIONAL (sealed) | 0.519 | 2.007 | 4.997 | no |
| S3 (sealed) | sealed option S3 | OPTIONAL (sealed) | 0.403 | 1.712 | 4.997 | no |
| S4 (sealed) | sealed option S4 | OPTIONAL (sealed) | 0.407 | 1.724 | 4.997 | no |
| S5 (sealed) | sealed option S5 | OPTIONAL (sealed) | 0.428 | 1.768 | 4.997 | no |

Baseline for comparison: 0.403 / 1.712 / 4.997. In best, store levers (more banks / the layered store) double it (8.412); link levers do nothing there because the store is the cap.

## 2. Minimum lever sets that clear 2.8 in the mid case (exhaustive up to 6 levers)

| Levers | Mid TB/s (full grid) | pJ/bit | Lanes | Link W | Limiter |
|---|---|---|---|---|---|
| P6 + P8 + P12 + P13 | 2.886 | 0.936 | 1,600 | 35.0 | link power |
| P8 + P11 + P12 + P13 | 3.737 | 1.033 | 1,920 | 50.0 | link power |
| 13 more sets that use the parts / sealed options | see sealed card S6 | | | | |

## 3. The combined stack and the best method / combination

| Stack | worst | mid | best | mid limiter | mid pJ/bit | mid lanes | mid link W |
|---|---|---|---|---|---|---|---|
| the only (best subset) | 0.445 | 1.973 | 9.994 | link power | 1.574 | 5,760 | 40.2 |
| public only | 1.151 | 4.014 | 9.994 | store feed | 0.817 | 3,840 | 44.1 |
| the+public | 1.274 | 5.0 | 19.988 | store feed | 0.832 | 45,048 | 55.6 |
| the+sealed | 0.655 | 2.083 | 10.417 | store feed | 1.662 | 4,396 | 40.2 |
| all | 1.562 | 4.167 | 20.833 | store feed | 1.215 | 50,688 | 57.6 |

'public only' includes the generic store levers (more banks, lower store energy) applied to the optical store. 'all' is below 'the+public' in mid because one sealed option raises store energy and the mid store is power-limited (it only pays off where the store is bank-limited).

**PUBLIC directions (not the):** wide-and-slow parallel optical links without SerDes; comb lasers and better wall-plug efficiency; athermal or low-power rings; large-FSR rings and cascaded filters for more colours; polarisation multiplexing; PAM-4; lower-loss couplers; optical links to standard DRAM dies. **The specific parts:** HoldGate optical store and its stacking in the HBM layers, the pillar / prism vertical light-in shapes, the TS-M02 TIR-safe spacer, the cooling family and enclosure picks, the energy-saving combos and scheduling, TwinPath (latency only). Combinations of the parts with the public directions are candidate the-combinations for counsel to judge; optional-engineering options are sealed.

## 4. Physics and maths used (and checked free)

- **Bandwidth** = lanes x colours x polarisations x bit rate x thermal derate / coding overhead; HBM-like peak compared one direction at a time; the default case also carries a half-rate write stream (stricter than HBM's own peak).
- **Energy per bit** = laser (received-power need from the link budget / wall-plug efficiency / bit rate) + modulator + receiver + SerDes/clocking (+FEC for PAM-4) + ring tuning (heater mW x temperature factor / bit rate). Link power cap / energy per bit = the most bits the budget allows.
- **Link budget:** launch = receiver sensitivity (worse by 8 dB per decade of symbol rate; +4.8 dB for PAM-4) + coupling + waveguide + mux loss (+0.5 dB per doubling of colours) + crosstalk penalty + 1 dB; must stay under the laser limit.
- **WDM limit:** colours share the ring free spectral range (FSR); spacing = FSR / colours; ring linewidth must pass the symbol rate (wider at high rates); neighbour crosstalk from a Lorentzian line gives the power penalty; the link fails if crosstalk closes the eye. This is why more colours lowers mid in this model (mid by colours: 4: 1.712, 8: 1.626, 16: 1.52, 24: 1.444, 32: 1.376, 48: 1.215, 64: 0.993).
- **Rate:** mid by lane rate: 16 Gb/s: 1.477, 25 Gb/s: 1.565, 32 Gb/s: 1.604, 50 Gb/s: 1.657, 56 Gb/s: 1.667, 64 Gb/s: 1.678, 100 Gb/s: 1.705, 112 Gb/s: 1.709, 128 Gb/s: 1.712, 200 Gb/s: 1.708 (energy, not lanes, is the wall).
- **Store feed** = banks x width x access rate, capped by store power budget / store energy per bit.
- **Thermal derate:** same rule as s4b_c2c (none below 70 C).

## 5. Free tests run (no lab) vs lab-only

- **BER maths, NRZ (free sim, run):** at 10 dB SNR, analytic 7.83e-04 vs Monte Carlo (2,000,000 bits) 7.71e-04: match. PAM-4 needs ~9.54 dB more electrical SNR for the same error rate (Monte Carlo symbol error at the same SNR 0.22).
- **Shannon sanity (free, run):** NRZ: 1 bit/symbol needs 16.9 dB at BER 1e-12, capacity 5.66 bit/symbol, OK; PAM-4: 2 bit/symbol needs 26.5 dB at BER 1e-12, capacity 8.8 bit/symbol, OK. No lane exceeds the Shannon limit.
- **Alignment tolerance (free maths, run):** lateral offset for 0.5 / 1 / 3 dB coupling loss (Gaussian mode overlap): silicon spot-size converter, w0 1.5 um: 0.509 / 0.72 / 1.247 um; vertical grating / pillar, w0 5 um: 1.697 / 2.399 / 4.156 um; SMF, w0 4.6 um: 1.561 / 2.207 / 3.823 um. Larger spots (vertical / pillar) tolerate ~3x more offset than silicon edge couplers.
- **Ring heat-tuning Monte Carlo (free sim, run, 200,000 rings per case):** worst: mean 23.96 mW, 99th pct 49.57 mW, unlockable 0.057%; mid: mean 5.59 mW, 99th pct 11.35 mW, unlockable 0.000%; best: mean 1.6 mW, 99th pct 3.19 mW, unlockable 0.000%. Multiply by tens of thousands of rings: this is why tuning power and the cooling matter.
- **Heat flux of the link on a 14 mm die (free maths, run):** worst 12.8 W/cm2, mid 17.9 W/cm2, best 25.5 W/cm2 added on top of the chip's own heat.
- **Exhaustive sweeps (free sim, run):** every lever alone (23 x 4,900 configs x 3 cases); all 128 on/off combinations of the 7 knobs; minimum lever sets up to 6 levers; best-subset combined stacks.
- **Home-free (qualitative only):** glass prism splitting laser-pointer colours shows WDM in spirit; nothing quantitative.
- **Lab-only (flagged, not run):** real energy per bit of any link; ring fabrication spread and real tuning power; real coupling/alignment on an assembled stack; measured BER at speed; laser wall-plug efficiency; thermal crosstalk between rings; **the optical store's real feed rate, energy per bit and retention (the main gate)**; reliability over temperature cycles.

Self-tests: 9/9 pass.
