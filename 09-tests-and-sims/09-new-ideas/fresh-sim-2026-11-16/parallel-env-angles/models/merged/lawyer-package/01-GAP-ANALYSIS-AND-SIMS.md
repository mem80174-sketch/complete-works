# 01 — Gap analysis + simulations (lawyer package, PRIVATE)
*Draft for attorney review — not legal advice. Engineering estimates from simple models; every input marked ASSUMPTION is a placeholder until measured. . Items labelled "implementation option" are review/project-tooling additions, not the conception.*

the request (verbatim): " 😌 💛"

Script: `sims/lawyer_sims.py` → `sims/lawyer_sims_results.json`, chart `sims/figL-sims.png`. It reuses `verification/` (link, timing, crosstalk) and `prism_lineup.json`.

## 1. Section 112 checklist (what a US filing must show)
| Requirement | Status | What we have | Gap to close before / at filing |
|---|---|---|---|
| **Enablement** (a skilled person can make and use it across the claimed scope) | MOSTLY COVERED | Link budgets, timing, crosstalk, thermal ladders, 18 lineup embodiments, materials, gating model, and now the sims below | (a) Receiverless top latch needs a capacitance spec (≤5 fF at −10 dBm, or a TIA option). (b) Show at least two prism builds (passive SiN, TFLN EO). (c) For on-top placement with hotspots, give the cooling-layer resistance needed (§E). |
| **Written description** (shows possession of the full claimed range) | PARTIAL | Bits 3,584–17,408 computed. 2,048 and 3,000 (project 7:48 PM) are in the text. | Put a table of example points across the range (FIG. 7 plus 2,048 and 3,000) into the spec. Describe each dependent feature at least once in words *and* in a figure. |
| **Best mode** (pre-AIA duty still applies to the disclosure; failing to disclose it can't invalidate post-AIA, but counsel will want it in) | COVERED | Private Best rows (C3, 12+12) and S3/C1–C3 stacks | State the current preferred build in words: O-band ~1311 nm, AWG-class colour filters, fold-equalised paths, intercept die ≤6 mm²K/W for on-top. |
| **Alternative embodiments** (support for broad and continuation claims) | GOOD | §23.15–23.19 + EMBODIMENTS list (05) | Add short paragraphs for each one in 05 so continuations have support. |
| **Definiteness** | RISK | "more-frequent value", "shorter path" | Define them in the spec: count per window W (e.g. 8–64 bits) or a static/learned assignment; "shorter" = at least X % less optical path or delay (e.g. ≥5 %). |

## 2. Simulation results (key numbers)
### A. Optical link budget / BER — all 18 lineup models PASS
Worst-lane required launch (p95) is 6.9–10.7 dBm against the 17 dBm/lane limit. That leaves **6.3–6.8 dB headroom** (Commercial/Private) and **~10 dB** (Military, +20 % spare lanes). The design point is BER 1e-12 pre-FEC (Q_MEM in verification/simulate.py). The headroom is laser launch power that is still unused, so it is a margin, not a measured BER.
### B. Colour-channel crosstalk (existing Monte Carlo, verification)
32 λ at 200 GHz with AWG-class locked filters: penalty median 0.81 dB, p95 2.48 dB → OK. **First-order ring filters FAIL** (up to 70 % closed eyes) → the claims/spec should name AWG/flat-top or higher-order filters for the per-layer colour embodiment.
### C. Latency / deskew
Optical transit through a 775 µm stack is about 5.2 ps (n≈2). The unequal 0/1 path skew is 19.4 ps p99.9, i.e. 0.31–0.35 UI at 16–18 Gb/s. **It fits inside one bit, so the top latch can deskew on the next clock.** This is the enablement link between "shorter path for the common bit" and "latch deskew". Fold-equalised option: p99.9 9.9 ps.
### D. Receiverless top latch (KEY RISK)
Assumes a responsivity of 0.8 A/W (ASSUMPTION) and a 0.4 V swing in half a UI at 18 Gb/s (27.8 ps). At −10 dBm the latch node must be **≤5 fF** (25 ps). 10 fF needs ≥−5 dBm, and 40 fF needs 0 dBm or a TIA. A sub-fF photodetector/latch has been shown in research (Miller, "Attojoule optoelectronics…", JLT 2017; https://dabm.stanford.edu/wp-content/uploads/2021/06/IA259.pdf). The claims should therefore say "detector coupled to a latch, *optionally through an amplifier*" so the claims are not tied to receiverless.
### E. On-top hotspot (2-D finite-difference cross-section; conservative, little lateral spreading)
| GPU hotspot under tower (1 mm strip) | Cooling die 13 mm²K/W | 6 mm²K/W | 3 mm²K/W |
|---|---|---|---|
| 0.75 W/mm² (average) | GPU +20 K / DRAM +22 K ✅ | ✅ | ✅ |
| 5 W/mm² | +44 / +33 ✅ | ✅ | ✅ |
| 10 W/mm² | +72 / +48 ❌ | +53 / +31 ✅ | ✅ |
| 14.6 W/mm² (TSMC demo level) | +97 / +62 ❌ | GPU +73 ❌ / DRAM +40 ✅ | +57 / +26 ✅ |
| 20 W/mm² | ❌ | ❌ | GPU +76 ❌ / DRAM +33 ✅ |
Limits: GPU rise ≤65 K and DRAM rise ≤45 K above coolant (ASSUMPTION, from prism_materials DT_GPU). **Finding:** on-top towers over real hotspots need a hotspot-targeted cooling layer of about 3 mm²K/W, or the towers must sit over low-flux areas (SRAM/IO). Both should be dependent claims and embodiments ("cooling-layer resistance varies laterally with processor power map").
### F. Mechanical (CTE, stress, warpage)
| Item | Bond cool-down (ΔT 225 K) | Operating (ΔT 45 K) |
|---|---|---|
| x-cut TFLN film on Si (a-axis 14.4 ppm/K) | ~600 MPa ❌ | ~120 MPa |
| TFLN c-axis | ~250 MPa | ~50 MPa |
| SiN film | ~51 MPa ✅ | ~10 MPa |
| Cu TSV radial (Lamé approx.) | ~165 MPa | ~33 MPa |
Stoney warp: a thin 35 µm DRAM die carrying 0.6 µm TFLN would bow **~200 µm** after a 250 °C bond. Once the film is bonded into the rigid 775 µm stack it is ~0.4 µm. **Rules:** put TFLN only on thick base/interlayer optical dies or on carriers, use room-temperature surface-activated bonding (Si/LN bonds fracture above ~150 °C per the McMaster study), and use passive SiN prisms in thin layers. Dependent claim: "electro-optic layer located on a base or interposer die thicker than the memory dies".
### G. Reliability
- **Cu–Cu hybrid-bond electromigration.** Published MTTF is ~7,900 h at 1e5 A/cm², 130 °C (ECTC 2024, doi 10.1109/ectc51529.2024.00107). Black's equation with Ea 0.9 eV (ASSUMPTION) gives an acceleration factor of ~26 to 85 °C, i.e. **~23 years at ≤1e5 A/cm²** → design rule J ≤ 1e5 A/cm².
- **Power delivery through the cooling layer.** Towers draw 180–490 A at 1.1 V. That needs 4.6k–12.5k 10 µm TSVs through pin fins (supply + return), or 18k–50k 5 µm TSVs. Both take **5–14 % of the 141 mm² footprint** → feasible; Gen-1 Best P (490 A) is the hardest case.
- **Thermal cycling.** The Norris–Landzberg acceleration factor is ~7.7 (JESD22-A104 −40/125 vs field 40/85), but it uses solder exponents. **No public Cu–Cu exponent was found, so this is a placeholder that needs test data.**
### H. Yield vs height (known-good die, Y = Ydie^N·Ybond^N)
| Height | 99 %/99 % | 99.5 %/99.5 % | 99.9 %/99.9 % |
|---|---|---|---|
| 8 | 85 % | 92 % | 98 % |
| 12 | 79 % | 89 % | 98 % |
| 16 | 73 % | 85 % | 97 % |
| 20 | 67 % | 82 % | 96 % |
Implementation option: spare layers / spare colours (Military already +20 % lanes) recover yield. This supports a dependent claim on "spare optical channels remapped at test".
### I. Coolant in the optical path
- **Water absorption** (Hale & Querry 1973, https://omlc.org/spectra/water/data/hale73.txt): a 150 µm gap costs 0.08 dB at 1311 nm but **0.70 dB at 1550 nm** → stay in the O-band if light crosses water.
- **Fresnel loss** per Si/water face is 0.99 dB without AR coating (SiN/water 0.19 dB, glass/water 0.01 dB).
- **Best mode:** a sealed Si/glass optical pillar through the cavity (FIG. 4, 408), so the light never enters the fluid (0 dB).
- Fluids: 3M ended PFAS (Novec/Fluorinert) manufacturing at the end of 2025 → use water-glycol, dielectric esters or mineral oil.
### J. Gating timing
A 32-bit window is 1.8–2.0 ns at 16–18 Gb/s. An SOA gate edge of ~1 ns (ASSUMPTION) takes 50–56 % of the window, so the gate must open ≥1 window early and the top latch holds while dark (FIG. 5). Comb wake-up of ~5 µs ≈ 80–90 k bits → gate the whole comb only for idle periods ≥100 µs. Existing gating model: −49–51 % package power at 10 % activity, −24–25 % at 50 % (Gen-2). **Risk:** SOA gain-recovery transients are not modelled.

## 3. Test plan to convert estimates into evidence (implementation options, in priority order)
1. Bench prism split: free-space or SiN prism, measure the 0/1 path delay difference and the deskew with an FPGA latch (cheapest proof of concept, about $5–20k of parts, ESTIMATE).
2. Latch capacitance: get photodetector + latch test structures from a photonics MPW (AIM Photonics / imec / Tower PH18). Target ≤5 fF.
3. Four-layer stack thermal test vehicle with heaters: check the C2 13 mm²K/W claim and the 3 mm²K/W hotspot die.
4. Daisy-chain hybrid-bond EM/thermal-cycling coupons (JEDEC JESD22-A104, JEP154-style).
5. Gating: SOA gate on a comb line, measure the edge and gain recovery vs window.
