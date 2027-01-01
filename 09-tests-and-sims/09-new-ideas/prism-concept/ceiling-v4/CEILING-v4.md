# Ceiling v4: chips, components, racks (16 Nov 2026, private)

CONFIDENTIAL — the project. Not filed or published, and not a legal opinion. Nothing was sent or paid for. The main PDF is unchanged in this phase.

the request, verbatim: *"."*

**What is the and what is added.** The inventions are kept as they are: the prism 0/1 unequal paths, bounce/flip, top latch, colour per layer, shaft-to-edge route, and latch-coordinated laser gating. Every knob below is an implementation option or an assumption, labelled in `sims/ceiling_v4.py`.

**How the numbers were made.** The models are the v3 models, run from a sandbox. Each knob was stepped and kept only if it raised TB/s by at least 2 %. The loop was rerun until no knob or knob pair gained 2 %. Pass 2 (`line_max_v4.py`) lets each line reach its own maximum while keeping C < M < P.

## 1. Ceilings: package TB/s, Private / Military / Commercial

Each cell gives package TB/s first, then the package power in brackets.

| Gen / horizon | Commercial | Military (robust) | Private | Key knobs |
|---|---|---|---|---|
| Gen-1 **buildable today** | 74 (3.1) | 87 (3.5) | 101 (3.8 kW) | 8 towers, C1 cold plate, 16/17/18 Gb/s, 32 colours, 1 row, 30 °C inlet |
| Gen-1 near-term (about 2028–30) | 789 (21.0) | 1,060 (27.8) | 1,498 (38.6 kW) | 12 around + 12 on top (P), C4 in-lid microfluidic + cavity every 2 dies, 25 Gb/s, 2 rows |
| Gen-1 ceiling | 1,841 (46.4) | 2,419 (60.5) | 3,392 (83.6 kW) | C5 cavity every die, 32 Gb/s (latch about 2.8 fF), −3 dB loss, 30 % WPE |
| Gen-2 near-term (roadmap DRAM) | 2,951 (25.4) | 3,886 (32.1) | 6,067 (49.7 kW) | 64 colours, C4, 25 Gb/s |
| Gen-2 **true ceiling** | 7,810 (55.8) | 10,138 (70.3) | **14,795 (101 kW)** | C5, 32 Gb/s, 4 rows, −4 dB loss, 30 °C inlet; Private is 154,112 bits per tower |

**Comparisons.**
- Eight HBM4E stacks give 32 TB/s. The Gen-2 ceiling is about 462× that.
- The reference rack is NVIDIA's **Vera Rubin NVL72: 1,400 TB/s at 227 kW = 6.17 TB/s per kW**. *(Corrected 16 Nov 2026, fresh-sim pass: this line used to quote the older GB200 NVL72, 576 TB/s at 132 kW = 4.36 TB/s per kW, which made every ratio below about 41 % too high. See `../../fresh-sim-2026-11-16/CORRECTIONS-LOG.md`.)*

**What limits each line.**
- Military carries the robust derating: +5 % thermal margin, coolant 5 °C hotter, 20 % spare lanes and +0.5 dB extra loss. This derating, not physics, limits Military.
- Commercial is held just under Military to keep C < M < P. Commercial could go higher on its own.
- Gen-1 is heat-bound by today's DRAM energy (2.72 pJ/b).
- At the Gen-2 ceiling, the beside towers bind at 15 % heat margin. Military also reaches the lane-pitch floor (69 µm).
- 128 colours (C+L band) and 4 edge rows gave less than 2 % more. They are dropped as not worth the risk.

**Stack height.** Height (16-high, JEDEC HBM4 maximum) adds capacity (GB), not TB/s, in this model.

**Package power is the real wall.** The ceilings need 50–100 kW per package. The next section shows how the racks carry that.

## 2. Rack power and cooling from the methods

Gen-2 ceiling, Private, step by step (`results/rack_v4.json`). Rack TB/s is counted per kW of rack power. The same steps for the other gens and horizons are in the JSON.

| Step | P pkg TB/s | Pkg kW | Wall kW | Rack TB/s per kW | 1 MW rack TB/s | × Vera Rubin NVL72 per kW (old GB200-based figure in brackets) |
|---|---|---|---|---|---|---|
| S0 baseline (40 °C, 15 % margin, 54 V/AC chain) | 10,813 | 74.1 | 74.1 | 109 | 109k | **17.7×** (was 25.0×) |
| S1 + 800 VDC + on-package/backside VR | 10,813 | 74.1 | 74.1 | 115 (+5.7 %) | 115k | **18.7×** (was 26.4×) |
| S2 + **predictive coolant/VR driven by latch + gating signal** (margin 15 → 10 %) | 11,502 (+6.4 %) | 79.0 | 79.0 | 115 | 115k | **18.7×** (was 26.4×) |
| S3 + **latch-coordinated laser gating** at 50 % average activity | 11,502 | 79.0 | 72.7 | 125 (+8.6 %) | 125k | **20.3×** (was 28.6×) |
| S4 + **rack comb-laser shelf over fibre** (lasers off the package) | 11,256 | **60.8 (−23 %)** | 76.1 | 117 | 117k | **19.0×** (was 26.8×) |
| S5 warm water 45 °C inlet (heat reuse) | 9,830 (−13 %) | 53.3 | 67.2 | 116 | 116k | **18.7×** (was 26.5×) |
| S6 cold 30 °C inlet (top speed) | 13,025 (+16 %) | 70.1 | 87.9 | 117 | 117k | **19.0×** (was 26.9×) |

*Correction note (16 Nov 2026, fresh-sim pass, the rule "fix my own mistakes"): the last column is now each step's rack TB/s per kW ÷ 6.17 (Vera Rubin NVL72). Second check: 125.0 ÷ 6.167 = 20.3; old 125.0 × 132 ÷ 576 = 28.6. The TB/s and kW columns are unchanged here; the RNG-fixed rerun values are in `../../fresh-sim-2026-11-16/FRESH-SIM-REPORT.md` §19 (e.g. S3 125.2 TB/s per kW = 20.3×, S6 14,057 TB/s = 19.1×). `results/rack_v4.json` still carries the old GB200 field `x_NVL72_same_rack_power`; read it as GB200-based.*

### Package power cap: TB/s with and without the comb shelf

This is the most useful lever when packages must fit rack slots. Example: about 12 kW per package means about 66 packages in a 1 MW rack.

| Gen-2 ceiling P | 6 kW | 12 kW | 25 kW |
|---|---|---|---|
| Lasers on the package | 688 | 1,573 | 3,539 |
| Rack comb shelf (lasers off the package) | 885 (+29 %) | 2,015 (+28 %) | 4,473 (+26 %) |

For Gen-2 near-term the shelf adds +44–49 %. For Gen-1 it adds 0–10 %, because Gen-1 is heat-bound, not laser-bound.

### Recommended rack recipe

1. 800 VDC to the rack, with on-package VR.
2. A shared comb-laser shelf.
3. Latch-coordinated gating.
4. Predictive control of coolant and VR from the latch/gating signal.
5. A cold 30 °C loop for the Private and top tiers, and a warm 45 °C loop with heat reuse for the tiers that are not pushed to the limit.

**Heat reuse.** Waste heat comes out at about 60–65 °C, rising to 70 °C with in-silicon microfluidics (DCD/Microsoft). Its value is in money and ESG, not TB/s.

**The trade-off.** A 1 MW rack holds only about 10–13 ceiling packages, and each has one GPU. That is much less compute per rack than NVL72's 72 GPUs. Buyers would choose between bandwidth-heavy builds (memory or inference appliances) and balanced builds (6–12 kW packages).

## 3. Novelty flags

These rest on known-art sources opened on 16 Nov 2026. **No new prior-art search was done; that waits for the final stage.**

| Method | Status |
|---|---|
| 800 VDC, 64:1 converter beside the GPU, up to 5 % efficiency (NVIDIA blogs) | **Known** |
| External laser source over fibre for co-packaged optics (OIF ELSFP IA) | **Known** |
| In-silicon microfluidics, up to 3× a cold plate (Microsoft) | **Known** |
| Interlayer cavities (IBM, in the model) | **Known** |
| Warm water at 45 °C (GB200 NVL72) and heat reuse | **Known** |
| Immersion / two-phase cooling | **Known** |
| Power oversubscription and capping | **Known** |
| **A.** The top-latch hold / path-select state used as a *look-ahead* to pre-ramp the VR and coolant valves per tower, so the margin can drop from 15 to 10 % | **Candidate (ties to the latch and gating)** |
| **B.** One rack comb shelf, gated per colour and per tower in step with latch hold (light off while the latch holds), serving many packages | **Candidate** |
| **C.** Coolant split between the around towers and the on-top towers, set by latch occupancy and laser-gating state | **Candidate** |
| **D.** Tier switching under a package power cap: active colours/lanes are scaled to the rack budget, with the latch holding data during the switch | **Candidate** |
| **E.** Military derating mode (spare lanes + hotter coolant + extra margin) selected by the same control loop | **Candidate, general only** |

All candidates need the end-stage search. They are suggested as dependent claims and a new group F, "Rack power/cooling control from latch/gating signals".

## 4. Tier recommendation (for money and clean claim ranges)

**Industry practice.** NVIDIA sells into 4 segments:
- edge (Jetson Thor, 40–130 W);
- desk/workstation (DGX Spark, RTX PRO 6000);
- datacentre (HGX B300);
- rack-scale hyperscale (GB300 NVL72).

HBM is sold as 4 stack heights (4/8/12/16-high, JEDEC). Sources: developer.nvidia.com/embedded/jetson-modules, nvidia.com data-center products, jedec.org HBM4 release.

**Recommendation.** Use **4 tiers per line, for each of the 3 lines and both generations: 24 SKUs.** This keeps the existing 24-model family structure. Military gets its 4 tiers in a separate application, described only in general terms.

| Tier | Commercial | Military (robust) | Private (best) | Contents |
|---|---|---|---|---|
| T1 Edge / embedded | 1–2 towers, Value build | Tactical/rugged: wide temperature, conformal sealing, +20 % spare lanes | Edge top bin | Cold plate or air, on-package laser, 16 Gb/s |
| T2 Workstation | 4 towers, C1 | Vehicle/airborne | Workstation top bin | C1/C2, 32 colours |
| T3 Datacentre | 8–12 around, C2/C3, 6–12 kW | Ship/ground station | 12 around, comb shelf | 64 colours, comb shelf, 800 VDC |
| T4 Hyperscale / ceiling | 12 + on-top, C4, 25 kW+ | Strategic datacentre | 12 + 12 on top, C5, 30 °C, up to the ceiling | Full rack recipe (section 2) |

**Rules for the tiers.**
- **C < M < P inside every tier and generation.**
- T4 Private = the ceiling row in section 1.
- Inside a tier, bins are made with fused active lanes (one die, several prices). This is cheap SKU multiplication.

**Claims.** Claim the ranges, not the SKUs: 1,024 to about 155,000 bits per tower; 1–24+ towers; 16–32 Gb/s; 32–128 colours; 0–every-die cavities. The tiers then sit inside the claims.

**Revenue.** Licence by field of use, one licence per segment: T1–T2 to edge/PC makers, T3–T4 to GPU vendors and hyperscalers, and Military separately.

## 5. Name ideas (these do not affect the claims)

A trademark search and an LLC/brand check are needed before using any of these. "Prism" is avoided.

| For | Name ideas |
|---|---|
| **Family** | **LIGHTSHAFT** (from the shaft-to-edge route) — top pick; ShaftLight; Lumastack; Photonwell |
| Path selector | TwinPath selector / DualPath bit splitter |
| Top latch | HoldGate latch |
| Colour per layer | ColorLayer / ChromaLayer addressing |
| Cooling layer | CoolCavity layer |
| Around / on top | Ring (around) and Crown (on top) placements. "Halo" was avoided because the Microsoft trademark is a conflict risk. |
| Laser shelf | CombShelf |
| Rack control | LatchSense power and cooling control |

In the patent text, keep the descriptive terms ("optical path selector", "latching photodetector array", and so on).

## 6. Risks and assumptions (read before quoting numbers)

**Cooling and DRAM:**
- The C4 and C5 cooling values are assumptions. They sit inside Microsoft's "up to 3×" claim and the IBM interlayer anchor.
- Near-term DRAM energy is 2.0 pJ/b, an assumption.

**Latch, lasers and colours:**
- 32 Gb/s needs a latch of about 2.8 fF or a TIA. This is unproven.
- The comb shelf's +1.5 dB loss and 30 % WPE are assumptions.
- 64 colours pass only with locked combs (v3 xt64 sim).

**Packages and racks:**
- 50–100 kW packages are far beyond today's roughly 1–2 kW GPU packages. The practical ceiling is the package power cap table in section 2.
- The predictive margin cut (15 → 10 %) must be shown on a bench.
- Rack overhead (85 % of power reaching packages) and chain efficiency (0.88 → 0.93) are assumptions.

**Model scope:**
- These are tower-model results, not full system simulations.
