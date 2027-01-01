# IMPROVE: "to the max" pass on the GPU block design 

CONFIDENTIAL. the project, sole inventor. Private work notes. Not filed, not sent, not paid, not published. Not a legal opinion. First-order sims, model-only, needs bench. Ranges are worst / mid / best. Generated (America/Los_Angeles).

**The words (verbatim, logged after a backup):** (Dec 1, 2026, between 1:00 and): "Can it be improved?";: .

## 1. Per-lever gains
| # | Lever (the source) | Result (worst / mid / best) | Verdict |
|---|---|---|---|
| 1 | Number packing + catch-net format ("Love my own";  "") | FP4 + catch-net never matches FP8 accuracy (median error 13.6 % vs FP8 2.5 %). **FP6 + catch-net matches FP8 on 26 / 25 / 28 % of blocks → 1.147 / 1.133 / 1.146x FP8-accuracy throughput** on hardware that runs FP6 at 2x the FP8 rate (public: MI355X). The catch-net cuts lost tiny values: FP6 5.0 → 1.4 % (narrow case), FP4 28.0 → 19.0 %. | PASS, small. It does **not** raise the FP8 peak. FP4 2x stays the public inference rate. |
| 2 | Reinvest saved watts into more units at lower clock (GPU-v5 rule; #1045 "Always reroute idles and extra energy appropriately") | **1.146 / 1.214 / 1.284x perf/W** at 1.15 / 1.24 / 1.32x units, 0.68 / 0.65 / 0.62 V, 1.77 / 1.66 / 1.55 GHz | PASS, biggest single lever. It costs silicon area. |
| 3 | TwinPath/HoldGate light routes on short hops inside the stack (#0316, #0329;  "hold-until-change reads") | Light on short vertical hops is **5.4 / 7.7 / 12.7x worse per bit** than hybrid bonds (public 0.015–0.05 vs the 0.19–0.27 pJ/b). Electrical HoldGate hold-until-change: **0.4 / 1.6 / 3.4 % power** | Light: FAIL inside the stack (kept beyond the 7.5–11 mm crossover only). HoldGate idea: PASS, small. |
| 4 | Altermagnet CrSb idle-hold + event recorder on all tiers  | Average power **0.25 / 3.60 / 14.25 %** saved (average perf/W 1.003 / 1.037 / 1.166x). Recorder field robustness 10 / 167 / 2000x vs FM. Peak unchanged | PASS for average and security; no peak gain. |
| 5 | Better interlayer cooling so P runs harder (#171 channels, two-phase, HIMMERS1, fins;  "cooling channels and the reuse things") | P can run 4 / 6 / 8 layers at up to 2.4 GHz within two-face limits (2 / 4 / 8 W/mm²) and GPU-v5 package caps. See section 3 | PASS. Running harder costs per-watt efficiency (6.1–14 TF/W). |
| + | Spare cores + aging counters (PICK265, the pick) | 0.0 / 1.4 / 4.2 % power (only the part GPU-v5 did not already take) | PASS, small |
| + | Colder coolant / freezer-enhanced / refreeze (#1164 ""; #1178) | 2.5 / 5.0 / 7.5 % power from lower leakage (ASSUMED 10–30 % static cut) | PASS (assumption-bound) |
| + | Waste-heat self-feed ("") | 0.94 / 2.94 / 5.83 % of waste heat back as electricity (registered) | Facility-level only; no chip or peak gain; under 100 % |
| + | Pulsing (#0415/#0417 "if we pulse the laser") | Already counted: HoldGate laser-off while latched (GPU-v5) | no double count |
| + | Polarization stacking  | More channels per waveguide (registered). Adds link bandwidth, not FLOPS | kept for links |
| + | Diode joining ("less energy loss") | Power-delivery loss cut. No public figure opened, so **no number given** | needs_bench |

## 2. Per tier, before → after (FP8 dense; same package power as)
| Size | Tier | Power W | TF/W before | **TF/W after** | Peak PF before | **Peak PF after** | FP8-accuracy-equivalent PF after (lever 1) | Units after | Clock GHz after | Footprint mm² |
|---|---|---|---|---|---|---|---|---|---|---|
| T1 edge | C | 130 | 5.33 / 7.49 / 13.75 | **6.29 / 9.87 / 20.61** | 0.69 / 0.97 / 1.79 | **0.82 / 1.28 / 2.68** | 0.94 / 1.45 / 3.07 | 137 | 0.73 / 1.14 / 2.39 | 734 |
| T1 edge | M | 130 | 5.49 / 8.07 / 15.44 | **6.48 / 10.63 / 23.14** | 0.71 / 1.05 / 2.01 | **0.84 / 1.38 / 3.01** | 0.97 / 1.57 / 3.45 | 77 | 0.67 / 1.10 / 2.38 | 413 |
| T1 edge | P | 260 | 5.49 / 8.13 / 15.70 | **6.48 / 10.71 / 23.52** | 1.43 / 2.11 / 4.08 | **1.69 / 2.78 / 6.12** | 1.93 / 3.15 / 7.01 | 156 | 0.66 / 1.09 / 2.39 | 418 |
| T2 workstation | C | 600 | 5.33 / 7.49 / 13.75 | **6.29 / 9.87 / 20.61** | 3.20 / 4.50 / 8.25 | **3.78 / 5.92 / 12.36** | 4.33 / 6.71 / 14.17 | 629 | 0.73 / 1.15 / 2.40 | 3371 |
| T2 workstation | M | 600 | 5.49 / 8.07 / 15.44 | **6.48 / 10.63 / 23.14** | 3.30 / 4.84 / 9.26 | **3.89 / 6.38 / 13.88** | 4.46 / 7.23 / 15.91 | 354 | 0.67 / 1.10 / 2.39 | 1897 |
| T2 workstation | P | 1200 | 5.49 / 8.13 / 15.70 | **6.48 / 10.71 / 23.52** | 6.59 / 9.75 / 18.83 | **7.78 / 12.85 / 28.23** | 8.93 / 14.56 / 32.35 | 718 | 0.66 / 1.09 / 2.40 | 1924 |
| T3 datacentre | C | 1200 | 5.33 / 7.49 / 13.75 | **6.29 / 9.87 / 20.61** | 6.40 / 8.99 / 16.50 | **7.55 / 11.85 / 24.73** | 8.66 / 13.42 / 28.34 | 1258 | 0.73 / 1.15 / 2.40 | 6743 |
| T3 datacentre | M | 1200 | 5.49 / 8.07 / 15.44 | **6.48 / 10.63 / 23.14** | 6.59 / 9.69 / 18.53 | **7.78 / 12.76 / 27.77** | 8.93 / 14.46 / 31.82 | 707 | 0.67 / 1.10 / 2.40 | 3790 |
| T3 datacentre | P | 2400 | 5.49 / 8.13 / 15.70 | **6.48 / 10.71 / 23.52** | 13.19 / 19.51 / 37.67 | **15.56 / 25.70 / 56.46** | 17.85 / 29.11 / 64.70 | 1436 | 0.66 / 1.09 / 2.40 | 3848 |
| T4 hyperscale | C | 1800 | 5.33 / 7.49 / 13.75 | **6.29 / 9.87 / 20.61** | 9.60 / 13.49 / 24.75 | **11.33 / 17.77 / 29.88** | 12.99 / 20.13 / 34.25 | 1520 | 0.91 / 1.43 / 2.40 | 8147 (at the 9.5-reticle cap: best case clock-limited) |
| T4 hyperscale | M | 1800 | 5.49 / 8.07 / 15.44 | **6.48 / 10.63 / 23.14** | 9.89 / 14.53 / 27.79 | **11.67 / 19.14 / 41.65** | 13.39 / 21.68 / 47.73 | 1060 | 0.67 / 1.10 / 2.40 | 5682 |
| T4 hyperscale | P | 3600 | 5.49 / 8.13 / 15.70 | **6.48 / 10.71 / 23.52** | 19.78 / 29.26 / 56.50 | **23.35 / 38.55 / 84.69** | 26.78 / 43.67 / 97.05 | 2154 | 0.66 / 1.09 / 2.40 | 5773 |

All levers are multiplied together: package/GPU-v5 × HoldGate × guardband × cold × wide-and-slow. The units are fixed in silicon. Lever 4 (average power) and the facility self-feed are reported separately, not added to peak.

### Per watt vs the best public GPUs (FP8 dense TF/W)
| Part | TF/W |
|---|---|
| MI355X | 3.59 |
| B200 HGX | 4.5 |
| Rubin | ≥5.56 (bound from NVL72 227 kW/72); ~9.72 if ~1.8 kW (reported, not official) |
| The C before → after | 5.33 / 7.49 / 13.75 → **6.29 / 9.87 / 20.61** |
| The M before → after | 5.49 / 8.07 / 15.44 → **6.48 / 10.63 / 23.14** |
| The P before → after | 5.49 / 8.13 / 15.70 → **6.48 / 10.71 / 23.52** |

Same node, same power vs a Rubin-class base: **M 1.44 / 1.91 / 2.38x** and **P 1.44 / 1.93 / 2.42x** (before: 1.22 / 1.45 / 1.59x).

## 3. P run harder (lever 5): two-face cooling + #171 channels, more layers, up to 2.4 GHz
| Size | Layers (w/m/b) | Units | Clock GHz | **Peak FP8 PF** | Power W | W/mm² | TF/W |
|---|---|---|---|---|---|---|---|
| T1 edge | 4/6/8 | 156/234/312 | 1.55 / 1.70 / 2.05 | **4.0 / 6.5 / 10.5** | 590/592/594 | 1.41 / 1.42 / 1.42 | 6.71 / 11.02 / 17.65 |
| T2 workstation | 4/6/8 | 718/1077/1436 | 1.10 / 1.25 / 1.80 | **12.9 / 22.1 / 42.3** | 1928/1951/1992 | 1.00 / 1.01 / 1.04 | 6.71 / 11.31 / 21.26 |
| T3 datacentre | 4/6/8 | 1436/2154/2872 | 1.90 / 1.95 / 2.35 | **44.7 / 68.8 / 110.6** | 7331/7516/7875 | 1.91 / 1.95 / 2.05 | 6.10 / 9.16 / 14.04 |
| T4 hyperscale | 4/6/8 | 2154/3231/4308 | 1.90 / 2.40 / 2.40 | **67.1 / 127.0 / 169.4** | 10996/19535/12538 | 1.90 / 3.38 / 2.17 | 6.10 / 6.50 / 13.51 |

Package caps: GPU-v5 T1 0.6 kW, T2 2 kW, T3 8 kW, T4 12 / 25 / 25 kW. Stack yield at 8 layers with known-good dies is about 0.89–0.99 (stack_yield form). Power delivery at 8–25 kW is the wall GPU-v5 already flagged, so it needs a bench.

## 4. Does it now beat Rubin in raw total? (Rubin FP8 dense 17.5 PF, official)
- **At Rubin-class power (~1.8 kW, T4):** C 11.3 / 17.8 / 29.9 PF, M 11.7 / 19.1 / 41.6 PF. **Mid case: yes, just** (M about 1.09x, C about 1.02x). **Worst: no** (about 0.65x). **Best: yes** (1.7–2.4x).
- **T4-P (3.6 kW, two-face cooled):** 23.4 / 38.5 / 84.7 PF. **Beats Rubin in every case (1.3–4.8x)**, but at about 2x the power.
- **P run harder (T4, 11–20 kW):** 67 / 127 / 169 PF, which is 3.8–9.7x Rubin, at 6–11x a ~1.8 kW Rubin's power. That is a bigger box, not a better chip per watt.
- **T3 at 1.2 kW:** M 7.8 / 12.8 / 27.8 PF. That is below Rubin in the mid case, because it uses less power.
- **The fair comparison stays per watt.** After this pass the M/P tiers reach about 1.9x a Rubin-class part at the same node and power (mid), up from about 1.45x.

## 5. Limits (honest)
- The worst case assumes B200-node efficiency (4.5 TF/W base). The best case assumes Rubin draws ~1.8 kW (reported, not official). The real answer moves with Rubin's official power.
- Lever 1 cannot buy FP8-level accuracy at 4 bits. Only FP6 + catch-net does, on about a quarter of blocks, with typical-spread tensors (ASSUMED log10 spread 0.5–1.0).
- Lever 2 costs about 1.15–1.32x more silicon. T4-C hits the 9.5-reticle package cap (2027 class).
- Light inside the stack loses to hybrid bonds. TwinPath stays on long routes only.
- The DVFS constants, leakage cut, HoldGate unchanged-word share and leftover shares are ASSUMED ranges (sealed OI-9..OI-12). No cycle-level sim was run. Every figure is model-only and needs bench.
- No over-unity anywhere. Recapture is facility-level and under 100 %.

## 6. Tiers kept (C<M<P; every lower version stays a buyer option)
Step 0 GPU-v5 partial (around a vendor GPU) → C 2.5D own GPU → M hybrid → P 4-layer stack → P-hard (6–8 layers, up to 2.4 GHz, 8–25 kW) → P-max wafer-scale. Each lever is a selectable option per tier: the format pack, wide-and-slow, HoldGate hold, CrSb idle and recorder, cooling grade, guardband, and cold. Sensitive/military variants stay named only in `sealed/SENSITIVE-TRACKS--SEALED.md`.

## Sources
Public: OCP MX v1.0 (FP4 E2M1 / FP6 E2M3 grids, E8M0 block scale); AMD MI355X (MXFP6 = MXFP4 = 10 PF, 2x FP8; 3.59 TF/W); NVIDIA HGX B200 (4.5 PF / 1000 W); NVIDIA Rubin (17.5 PF FP8 dense, NVL72 227 kW); Nature Electronics 2024 UCIe-3D (0.015–0.05 pJ/b); TSMC CoWoS-L 9.5-reticle; the Sakurai-Newton alpha-power law (form). The registered sims: GPU-v5 loop, / format, self-feed, capsule cooling, guardband/stack yield, CrSb.

Code: `step4/sims_improve_.py` → `step4/SIM-IMPROVE-.json`; 11/11 tests pass. Nothing was filed, sent, paid or published. Filed packets were not touched.
