# CRYSTAL-IMPROVE-: improving the crystal single unit to the max 

CONFIDENTIAL. the project, sole inventor. These are private work notes: not filed, not sent, not paid and not published. They are not a legal opinion or a full prior-art search. All figures come from first-order sims, are model-only and need bench tests. Ranges are given as worst / mid / best. Written (America/Los_Angeles). Sim: step4/sims_crystal_improve_.py → SIM-CRYSTAL-IMPROVE-.json (6/6 tests pass).

## The words (verbatim; logged to the words master after backups)


## Plain answer
**Yes, it can be improved. Four of the five walls move a lot, and one is designed out.**
1. **Power delivery, the multi-side feed through the rack pads, base converters and H-tree power:**
   - At the 1.8 kW unit (2,769 A), delivery loss drops from 383 W (21 %, two-side lateral) to 26–38 W (1.4–2.1 %). That is about 345–357 W saved per unit at the system level. It is not added to chip TF/W.
   - Backside power on the die adds perf/W ×1.031 / 1.047 / 1.063.
   - Delivery is now an actual design rather than an assumed cap. The T4 footprint carries 13,000 A sustained (8.1–8.8 kW) and about 23,400 A in bursts.
2. **Memory heat, using a coolant tunnel layer plus the hollow core and hybrid bonds:**
   - HBM sitting on the GPU with microbumps reaches 95–145 °C. That means 4× refresh and only 0.73 of normal bandwidth.
   - With the tunnel layer and hollow core it stays at about 32 °C at any GPU flux, so refresh stays at 1× and bandwidth stays full.
   - That removes up to 27 % of lost memory bandwidth and up to 36 % of extra HBM energy (4× refresh on a 12 % refresh share). It also allows HBM to sit directly on the P stack.
3. **No swap once bonded, fixed with spare units, Syldrun reroute, PICK265 and pre-tested sub-stacks:**
   - Unit yield goes from 0.76 / 0.89 / 0.98 to 0.966 / 0.993 / 0.9997 with **one spare unit** (+5.3 % silicon).
   - With two spares (+10.5 %) it reaches 0.997 / 0.9997 / 1.0.
   - Field failures are handled by Syldrun reroute plus PICK265 spare cores. No failure rate is public, so needs_bench.
4. **Package size:** a bigger crystal is the only route to much more PF:
   - 9.5-reticle: 85 / 130 / 205 PF at about 11–12 kW
   - 14-reticle (planned for 2028): 112 / 184 / 291 PF at about 15–16 kW
   - wafer-scale: 328 / 538 / 1,000 PF at about 43–47 kW
   - Each option is limited by both delivery and cooling.
5. **Light losing inside the stack:** the loss case is designed out. Every vertical hop is copper hybrid bond (0.015–0.05 pJ/b) plus HoldGate hold. Light is used only beyond the 7.5–11 mm crossover: H-tree trunks across the big crystals, and unit-to-unit links. No new chip-level figure.

**Net at the same power:** TF/W rises by +3 % / +5 % / +6 % on every tier (C +3 / +5 / +6 %, M and P the same, best case up to +6 %) and PF by +2.7 / +4.3 / +0.1 % (best is clock-capped at 2.4 GHz).
- T4-M at 1.8 kW goes from 11.7 / 19.1 / 41.6 to **12.0 / 20.0 / 41.7 PF**, which is **0.68 / 1.14 / 2.38× Rubin** (17.5 PF FP8 dense). Before, it was 0.67 / 1.09 / 2.38×.
- T4-P at 3.6 kW goes from 23.4 / 38.5 / 84.7 to **24.0 / 40.2 / 84.7 PF**, which is **1.37 / 2.30 / 4.84×**.
- The same-node per-watt lead over a Rubin-class part rises in the mid case from about 1.91× (M) / 1.93× (P) to about **2.00× / 2.02×**.

## Lever by lever

### L1 Power delivery (multi-side via rack pads, converters in base, H-tree power, backside power, higher-voltage input)
| Delivery mode at 1.8 kW (2,769 A at 0.65 V) | PDN R | Loss W | % of 1.8 kW | Basis |
|---|---|---|---|---|
| Lateral, 2-side (today's common) | 50 µΩ | 383 | 21.3 % | Vicor 2019 (lateral 50 µΩ); TDK (lateral >20 % of TDP) |
| The multi-side, 4 sides via the rack pads | 25 µΩ (ASSUMED: half of 2-side) | 192 | 10.7 % | model |
| Lateral-vertical mix | 12.5 µΩ | 96 | 5.3 % | Vicor (~4× lower than lateral) |
| Vertical converters in the base (the converters under the stack) | 5 µΩ | 38 | 2.1 % | Vicor 2019 (vertical 5 µΩ); Infineon (−70 %) |
| Base + 4-side pads + H-tree power grid | 3.3 µΩ (ASSUMED ÷1.5) | 26 | 1.4 % | model |

- **Higher-voltage input:** a 48 V feed brings 37.5 A to the unit; an 800 V facility feed brings 2.25 A. The heavy current then exists only in the last millimetres, inside the base converters (48 V→1 V is public: TDK, OCP 48 V rack). Converter efficiency is not credited (needs_bench).
- **Backside power on the die (PowerVia-class):** the public figure is >30 % less voltage droop and +6 % frequency. With droop margins of 5 / 7.5 / 10 % (ASSUMED, sealed OI-19), the voltage won back gives **perf/W ×1.031 / 1.047 / 1.063**. This is the only L1 gain counted in TF/W.
- **Designed delivery caps** use Vicor GCM-class modules (33 × 30 mm, 1,000 A continuous / 1,800 A peak), placed under the base and around the hex perimeter at the rack-pad sides:

| Tier P | Footprint mm² | Base modules | Side (pad) modules | Amps | Cap W (V 0.68/0.65/0.62) |
|---|---|---|---|---|---|
| T1 edge | 418 | 0 | 2 | 2,000 | 600 (product cap) |
| T2 workstation | 1,924 | 1 | 4 | 5,000 | 2,000 (product cap) |
| T3 datacentre | 3,848 | 3 | 6 | 9,000 | 6,120 / 5,850 / 5,580 |
| T4 hyperscale | 5,773 | 5 | 8 | 13,000 | 8,840 / 8,450 / 8,060 |

**Honest finding:** the earlier "P run harder" caps (8 kW for T3, 12–25 kW for T4) were assumed, not designed. With a real public-module design on the same footprint, sustained P-hard is:

| P run harder | Before (assumed caps) PF | After, sustained (designed caps) PF | W | TF/W | After, burst (1,800 A peak) PF |
|---|---|---|---|---|---|
| T1 | 4.0 / 6.5 / 10.5 | 4.1 / 6.7 / 10.7 | ~600 | 6.9 / 11.2 / 18.1 | same (product cap) |
| T2 | 12.9 / 22.1 / 42.3 | 13.8 / 23.7 / 43.5 | ~2,000 | 6.9 / 11.8 / 21.8 | same (product cap) |
| T3 | 45.9 / 68.8 / 110.6 | 41.9 / 62.8 / 99.3 | 6,094 / 5,776 / 5,538 | 6.9 / 10.9 / 17.9 | 46.6 / 79.8 / 112.9 |
| T4 | 68.8 / 127.0 / 169.4 | 61.1 / 93.2 / 146.8 | 8,824 / 8,441 / 8,006 | 6.9 / 11.0 / 18.3 | 69.9 / 117.5 / 169.4 |

- Sustained P-hard PF goes down for T3 and T4 because the old caps had no delivery design behind them. Per watt, though, it goes **up** a lot: T4 mid reaches 11.0 TF/W, against about 6.5 for the old 19.5 kW point. Bursts reach the old peaks again.
- More sustained PF on the T4 needs either larger-current modules (none are public) or a bigger crystal (L4).

### L2 Memory heat (HBM cooling layer: tunnels, hollow core, the gel)
Inputs and assumptions:
- Model: HBM temperature = 30 °C coolant + flux × 12 interfaces × R.
- Interface R: microbump 4.2, hybrid bond 1.2 mm²K/W.
- HBM4 base about 35 W on an 11 × 11 mm footprint (ASSUMED).
- Refresh trip points are 85 / 95 °C (early) and 95 / 105 °C (later).

| GPU flux passing up | Case | ΔT °C | HBM °C | Refresh | Bandwidth | Refresh energy |
|---|---|---|---|---|---|---|
| 1 W/mm² | HBM on GPU, microbumps, no tunnel | 65.0 | 95.0 | 4× | 0.73 | 4× |
| 1 W/mm² | HBM on GPU, hybrid bond, no tunnel | 18.6 | 48.6 | 1× | 1.00 | 1× |
| 1 W/mm² | **Tunnel layer between + hybrid bond + hollow core** | 2.1 | 32.1 | 1× | 1.00 | 1× |
| 2 W/mm² | HBM on GPU, microbumps, no tunnel | 115.4 | 145.4 | over limit | 0.73 or shutdown | 4× |
| 2 W/mm² | HBM on GPU, hybrid bond, no tunnel | 33.0 | 63.0 | 1× | 1.00 | 1× |
| 2 W/mm² | **Tunnel layer between + hybrid bond + hollow core** | 2.1 | 32.1 | 1× | 1.00 | 1× |

- The tunnel layer separates the GPU's heat path from the memory. That makes the memory temperature independent of how hard the GPU runs, which is what lets P run harder with HBM on top of it.
- The public reference point is a 12-Hi HBM simulated at about 107 °C (JSTS 2025, NCF 0.2 W/mK).
- **The gel cube** remains a burst buffer (4.6–46 s of +180 W, from the crystal run). It is not a steady cooling path.
- Bandwidth and refresh-energy effects are reported here and **not** added to peak PF, because peak PF is a compute figure.

### L3 No swap once bonded (Syldrun spare-core reroute, PICK265, pre-tested sub-stacks)
| Spare units on 19 | Unit yield (per-bond 0.9855 / 0.9937 / 0.9987) | Extra silicon |
|---|---|---|
| 0 (crystal run) | 0.758 / 0.885 / 0.976 | 0 % |
| **1** | **0.966 / 0.993 / 0.9997** | +5.3 % |
| 2 | 0.997 / 0.9997 / 1.000 | +10.5 % |

- Pre-tested sub-stacks are what make this binomial model valid. A failure is mapped out at test, and **Syldrun reroute** (HSYLCTL1 standing knob) sends work to the spare.
- In the field, **PICK265** spare cores take over failed cores in place. No public field-failure rate exists for this stack, so no uptime figure is claimed (needs_bench).
- A monolithic bond of about 107 dies stays rejected (0.21 / 0.50 / 0.87).

### L4 Package size limit (the options)
| Crystal size | Footprint mm² | Delivery cap (designed) | PF | W | TF/W | Status (public) |
|---|---|---|---|---|---|---|
| Current T4-P | 5,773 | 8.1–8.8 kW | 61 / 93 / 147 | 8.0–8.8 k | 6.9 / 11.0 / 18.3 | — |
| 9.5-reticle CoWoS-L | 8,151 | 11.2–12.2 kW | 85 / 130 / 205 | 11.0–12.2 k | 6.9 / 11.2 / 18.6 | TSMC, 2027 |
| 14-reticle | 12,012 | 14.9–16.3 kW | 112 / 184 / 291 | 14.7–16.2 k | 6.9 / 11.8 / 19.8 | planned 2028 (secondary source) |
| Wafer-scale (Cerebras-class) | 46,225 | 43–48 kW | 328 / 538 / 1,000 | 43–47 k | 6.9 / 11.8 / 23.1 | shipped (Cerebras); TSMC SoW-X 2027 |
| Panel (CoPoS 310 × 310 mm) | — | — | not computed | — | — | pilot 2027, volume 2H28–2029; warpage risk |
| The superunit: many crystals via RACKLINK / H-tree superlink (#265 / #266 / #286) | N × unit | N × unit | N × unit PF, minus link losses | — | per unit | the; light only between crystals |

- The superunit is the route that needs no new package: many crystals joined by the RACKLINK / H-tree superlink. Units link by light beyond the crossover length, and the rack pads plus wrap  form the shared base and skin.

### L5 Light losing inside the stack
- The loss case is designed out. Copper hybrid bonds (0.015–0.05 pJ/b) carry every vertical hop, with HoldGate hold. Light carries the H-tree trunks across the big crystals and the unit-to-unit links (beyond 7.5–11 mm).
- ** notes, context only:** W2, the light path removes the store-and-feed (K4 / PN-8A); W7, diodes on any wire still needed. Both are kept, with no figure, and diode-joining is needs_bench.

### Other levers in the words
- **Gel-buffer burst turbo:** +10 % power for 4.6–46 s. T4-M goes 12.7 / 21.0 / 41.7 PF (best is already at the 2.4 GHz cap).
- **Syldrun scheduling / HSYLCTL1:** the standing knob, also used for spare reroute (L3).
- **Self-feed:** facility level only, not credited to the chip.
- **Non-stick feeds and the H-tree manifold** (crystal run): pump power −10 to −30 % and a −75 % coolant path, carried forward with no double count.

## Per-tier TF/W and PF, same power (before = IMPROVE / crystal; after = , backside power reinvested in clock)
| Size | Tier | W | TF/W before | TF/W after | PF before | PF after | Clock after GHz |
|---|---|---|---|---|---|---|---|
| T1 | C | 130 | 6.29 / 9.87 / 20.61 | 6.48 / 10.33 / 21.74 | 0.82 / 1.28 / 2.68 | 0.84 / 1.34 / 2.69 | 0.75 / 1.19 / 2.4 |
| T1 | M | 130 | 6.48 / 10.63 / 23.14 | 6.68 / 11.13 / 24.22 | 0.84 / 1.38 / 3.01 | 0.86 / 1.44 / 3.03 | 0.68 / 1.14 / 2.4 |
| T1 | P | 260 | 6.48 / 10.71 / 23.52 | 6.68 / 11.21 / 24.81 | 1.69 / 2.78 / 6.12 | 1.71 / 2.91 / 6.13 | 0.67 / 1.14 / 2.4 |
| T2 | C | 600 | 6.29 / 9.87 / 20.61 | 6.48 / 10.33 / 21.91 | 3.78 / 5.92 / 12.36 | 3.86 / 6.18 / 12.37 | 0.75 / 1.2 / 2.4 |
| T2 | M | 600 | 6.48 / 10.63 / 23.14 | 6.68 / 11.13 / 24.41 | 3.89 / 6.38 / 13.88 | 4.00 / 6.67 / 13.92 | 0.69 / 1.15 / 2.4 |
| T2 | P | 1,200 | 6.48 / 10.71 / 23.52 | 6.68 / 11.21 / 25.00 | 7.78 / 12.85 / 28.23 | 8.00 / 13.41 / 28.23 | 0.68 / 1.14 / 2.4 |
| T3 | C | 1,200 | 6.29 / 9.87 / 20.61 | 6.48 / 10.33 / 21.91 | 7.55 / 11.85 / 24.73 | 7.73 / 12.37 / 24.73 | 0.75 / 1.2 / 2.4 |
| T3 | M | 1,200 | 6.48 / 10.63 / 23.14 | 6.68 / 11.13 / 24.60 | 7.78 / 12.76 / 27.77 | 7.99 / 13.32 / 27.80 | 0.69 / 1.15 / 2.4 |
| T3 | P | 2,400 | 6.48 / 10.71 / 23.52 | 6.68 / 11.21 / 25.00 | 15.56 / 25.70 / 56.46 | 16.00 / 26.82 / 56.47 | 0.68 / 1.14 / 2.4 |
| T4 | C | 1,800 | 6.29 / 9.87 / 20.61 | 6.48 / 10.33 / 21.91 | 11.33 / 17.77 / 29.88 | 11.58 / 18.55 / 29.88 | 0.93 / 1.49 / 2.4 |
| T4 | M | 1,800 | 6.48 / 10.63 / 23.14 | 6.68 / 11.13 / 24.60 | 11.67 / 19.14 / 41.65 | 11.98 / 19.97 / 41.68 | 0.69 / 1.15 / 2.4 |
| T4 | P | 3,600 | 6.48 / 10.71 / 23.52 | 6.68 / 11.21 / 25.00 | 23.35 / 38.55 / 84.69 | 24.00 / 40.23 / 84.70 | 0.68 / 1.14 / 2.4 |

The step 0 GPU-v5 and every lower tier (C < M < P) are kept. In the best case the clock is capped at 2.4 GHz, so the gain shows up as lower power (more TF/W) rather than more PF.

## Raw total vs Rubin (17.5 PF FP8 dense, official; power ~1.8 kW reported, not official)
| Point | Before PF (× Rubin) | After PF (× Rubin) |
|---|---|---|
| T4-M at 1.8 kW | 11.7 / 19.1 / 41.6 (0.67 / 1.09 / 2.38) | **12.0 / 20.0 / 41.7 (0.68 / 1.14 / 2.38)** |
| T4-P at 3.6 kW | 23.4 / 38.5 / 84.7 (1.33 / 2.20 / 4.84) | **24.0 / 40.2 / 84.7 (1.37 / 2.30 / 4.84)** |
| T4-M burst (gel, +10 %, seconds) | — | 12.7 / 21.0 / 41.7 (0.72 / 1.20 / 2.38) |
| T4 P-hard, sustained | 68.8 / 127 / 169 at assumed 11–20 kW (3.9 / 7.3 / 9.7) | 61.1 / 93.2 / 146.8 at designed 8.0–8.8 kW (3.5 / 5.3 / 8.4) |
| T4 P-hard, burst (1,800 A peak) | — | 69.9 / 117.5 / 169.4 (4.0 / 6.7 / 9.7) |
| 14-reticle crystal (2028) | — | 112 / 184 / 291 at ~15–16 kW (6.4 / 10.5 / 16.6) |
| Wafer-scale crystal | — | 328 / 538 / 1,000 at ~43–47 kW (18.7 / 30.8 / 57.2) |

The worst case still loses to Rubin at the same power, because it assumes B200-node efficiency. The fair comparison remains per watt: about 2.0× a Rubin-class part at the same node in the mid case (up from about 1.9×).

## Walls remaining
1. **Sustained delivery above about 8.8 kW on the T4 footprint.** It needs modules above 1,000 A per 990 mm² (none public) or a bigger crystal. Converter efficiency at 48 V or higher is not credited (needs_bench).
2. **Backside power needs a backside-power process node** (PowerVia / A16-class). On a front-side node, the ×1.03–1.06 is lost.
3. **Package size:** 14-reticle is planned only (secondary source). The panel has warpage risk. Wafer-scale brings yield, cost and 43–47 kW of facility power.
4. **Memory capacity and bandwidth per watt** are not modelled here. The tunnel layer fixes the heat only.
5. **Field reliability with no swap.** Spares and Syldrun cover it in the model, but there is no public failure rate (needs_bench).
6. **Light inside the stack is a physics limit** and is designed around rather than beaten. W2 / W7 have no figure yet.
7. **Everything is model-only.** Bench tests are needed for the tunnel-layer HBM temperature, multi-side PDN resistance and gel burst duration.

## Build chain (step 0 kept)
Step 0: GPU-v5 partial → IMPROVE- → CRYSTAL- → **this pass**. The order: backside power plus base converters, then rack-pad side feeds and the H-tree power grid, then the HBM tunnel layer on the P stack, then 1–2 spare units with Syldrun / PICK265, then a 9.5- or 14-reticle crystal or the multi-crystal superunit.

## Sealed
My assumptions and added implementations are listed as OI-19 to OI-24 in sealed/OPTIONAL-IMPLEMENTATIONS--SEALED.md. Sensitive tracks are unchanged and kept out of all filings.

## Sources (public; no claim text used in any search)
Intel PowerVia, VLSI Symposium 2023 (>30 % droop, 6 % frequency, >90 % cell utilization). Vicor, AI Hardware Summit 2019 (PDN 5 / 50 / 400 µΩ; GCM 33 × 30 × 4.1 mm, 1,000 A / 1,800 A peak; lateral-vertical ~4×). Infineon vertical power delivery (2,000 A: lateral ~180 W vs vertical ~50 W). TDK vertical power (lateral >20 % of TDP, vertical <7 %; 48 V→1 V; OCP 48 V rack). OCP 30 °C coolant paper (HBM 85/95 → 95/105 °C trip points; SoC Tj 105 °C). UCLA HBM refresh study (2× refresh: bandwidth 0.91, latency 1.24; 4×: 0.73 / 1.71; refresh 12 % of HBM energy). Samsung HBM4, JEDEC Mobile & Computing Forum 2024 (~35 W logic base; 105 °C). Electronics 2025 review (hybrid bond 1.2 vs microbump 4.2 mm²K/W). JSTS 2025 (12-Hi HBM about 107 °C; NCF 0.2 W/mK). TSMC (9.5-reticle CoWoS 2027; SoW-X 2027; CoPoS pilot 2027); 14-reticle 2028 from secondary reporting. Cerebras WSE-3 (46,225 mm²). NVIDIA Rubin (17.5 PF FP8 dense). The registered sims: IMPROVE-, CRYSTAL-, shapes, water cube.
