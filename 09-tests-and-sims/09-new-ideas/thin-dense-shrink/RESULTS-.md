# Thin, dense, shrink — HBM, GPU and all; new mats 

As of | America/Los_Angeles. 100% the project. Content only; nothing filed, sent or paid. No drawings, no claims.

the (, verbatim): ""
It builds on bond counter and regeneration line.

## 1. What became the
- **Category knobs, all the and tagged:**
  - HTHINDENSE1: thinning, shrinking and densifying parts with the bond counter.
  - HSHRINKCHIP1: shrink and optimize HBM, GPU cores and "all of it".
  - HNEWMAT2: "maybe make new mats".
- **The existing pieces pulled in first as knobs:**
  - #7 Prism optical HBM; #11 base/interposer; #265 SUPERUNIT; #266 RACKLINK.
  - #72 hex racks; #154 capsules/immersion; #274 graded spreaders; #279 unified cell.
  - Picks #170–#173: hex footprint, interleaved cooling channels, stepped stack, P-only thinned capsule.
  - HBIDICOOL1, HIMMERS1, HSTRETCH1, HVCORE1 and HSYLCTL1.
- The thinning and making recipes and the reserved materials stay trade secret, named only (rows #296–#299, #306–#314).
- **Strongest combine partners**, all the: #154 capsules/immersion, HBIDICOOL1/HIMMERS1 cooling, #7 Prism HBM, Syldrun, #266 RACKLINK, #279 unified cell, and picks #170/#172.

## 2. HBM and GPU shrink findings (worst / mid / best; honest)
**Thinner dies in the same JEDEC 775 µm height:** 11 / 19 / 33 dies per stack, or about [44, 76, 198] GB.
- Worst case is today (about 11–16 dies).
- Best case needs 20 µm dies and about 1 µm hybrid bonds, which is at the edge of handling and warpage limits.

**Heat is the real limit, not thickness.** Top-die °C (worst, mid, best):

| Stack | No channels | With the interleaved channels (#171) |
|---|---|---|
| 16-high | [102.4, 65.4, 51.3] | [102.4, 56.9, 46.8] |
| 24-high | [156.8, 82.3, 58.0] | [156.8, 64.5, 48.6] |
| 32-high | [231.6, 105.3, 66.9] | [231.6, 74.9, 51.1] |

- **WORST-CASE FLAG:** with underfill bonds and no channels, every height goes over 95 °C (16-high about 102 °C, 24-high about 157 °C).
- 32-high fails even at mid without channels (about 105 °C), but passes with the channels (about 75 °C).
- Thinning alone does not remove heat. The channels and immersion/bidirectional cooling do.

**Yield:** 24-high with no healing and no spare die yields about 0.697. That is the **worst-case flag**.
- The bond counter plus 1–2 spare dies (#264) lift it to 0.989 / 1.0.
- Healing at copper hybrid bonds is still research, so the worst case assumes no healing.

**GPU:**
- Spare cores lift an 800 mm² die from 0.45–0.67 yield (every core must work) to 0.852–0.923.
- Field self-repair keeps 97–99.4% of units in spec.
- A smaller voltage guardband (aging counters plus self-repair) saves about 1.8 / 7.1 / 10.6% power.
- Stacking 2–4 thinned logic layers gives 0.9 / 1.9 / 3.9 times the compute per footprint, capped by cooling (about 1 W/mm² on a cold plate, 2–4 W/mm² with the channels or immersion).
- **Hard limit:** transistors do not shrink below lithography and atomic limits; the silicon lattice is 0.543 nm. The gains come from thinner layers, stacking, spares, guardband and cooling, not smaller atoms.

**Thinned-part strength:** fracture safety factor 2.39 / 4.79 / 10.7 fracture safety factor of a thinned Si die (K_IC 0.9 MPa*m^0.5). The worst case is grinding/dicing edge damage with no healing.

**Densifying:** thermal conductivity rises only 1.05–1.13 times and strength 1.1–1.6 times. Closing pores (10% down to 2–7%) is a modest gain, capped at full density.

## 3. New materials (open candidate families; readiness 1–9, worst/mid/best)
- self-healing low-k / polyimide vitrimer dielectric (between HBM dies, BEOL) — readiness (2, 4, 5)
- dynamic-covalent underfill / NCF film — readiness (3, 4, 6)
- nanotwinned Cu hybrid bonds (low-temp re-bond) — readiness (4, 6, 7)
- Ga-alloy liquid-metal micro-interconnect (open alloys; the reserved paste = TS, named only) — readiness (2, 4, 5)
- densified graded AlN/Cu spreader skins (the #274) — readiness (4, 5, 7)
- hBN / graphene thin heat spreaders — readiness (3, 5, 6)
- the BAs, diamond-replacement and reserved semiconductor/superconductor mats (#306-#314) — readiness ('TS', 'TS', 'TS')

## 4. Tiers (C least, P best)
- **C:** thinner dies (about 30–40 µm), self-healing underfill (#262), spare cores (#265), base cooling. Up to about 16-high.
- **M:** hybrid bonds (#263), 1 spare die per stack (#264), the interleaved channels (#171), guardband cut. 20–24 high; 2-layer logic.
- **P:** about 20 µm dies, 24–32 high with 2 spares, the channels plus immersion/bidirectional cooling, 2–4 logic layers (#268), densified skins (#266), and the Prism optical HBM (EXP-15).

## 5. New sealed open choices (the to pick): #262–#268
- #262 self-healing dielectric/underfill.
- #263 nanotwinned-copper re-bonding hybrid bonds.
- #264 spare dies per stack.
- #265 GPU spare cores plus aging counters.
- #266 densified graded spreader skins.
- #267 open liquid-metal self-reflow micro-interconnect.
- #268 backside-thinned logic layers.

## 6. Exploration paths (open, not filed)
- EXP-10 atomic-scale self-repair inside transistors and wires (reverse electromigration/aging by controlled pulses) — readiness (1, 2, 4)
- EXP-11 dynamic-bond molecular electronics (logic/memory in re-forming bonds) — readiness (1, 2, 3)
- EXP-12 self-healing 2D-material interconnects (graphene/hBN that re-knit) — readiness (1, 3, 4)
- EXP-13 Syldrun-timed in-place densification (local heat/light pulses close pores in service) — readiness (1, 3, 4)
- EXP-14 30+ high memory stacks with in-stack microfluidic channels (the #171) and spare dies — readiness (2, 3, 5)
- EXP-15 the Prism optical HBM (#7) fused with thinned dense stacks — readiness (1, 2, 4)

## 7. Sealed (names only)
S-CHIP-M: export-controlled / military advanced-computing aspects, plus pointers to the trade-secret thinning recipes and reserved mats.

## 8. Sims (all registered in the shared library)
- **hbm_thin_stack_**: 11 / 19 / 33 DRAM dies per stack in 775 um — PASS with flags: [11, 19, 33] dies -> [44, 76, 198] GB per stack (today HBM4 16-high, ~64 GB). Best (20 um dies, ~1 um hybrid bonds) is at the edge of handling/warpage limits; worst = today.
- **hbm_stack_yield_**: 0.697 / 0.989 / 1.0 24-high stack yield (with healing and spare dies) — FLAG at worst: a 24-high stack with no healing and no spare yields ~0.7; healing + 1-2 spare dies lift it to [0.989, 1.0]. No-spare yields by height (w/m/b): {16: [0.786, 0.902, 0.965], 24: [0.697, 0.857, 0.949], 32: [0.618, 0.814, 0.932]}.
- **hbm_stack_thermal_**: 156.8 / 64.5 / 48.6 24-high top-die C (worst no channels / mid,best with the channels) — FAIL at worst: without channels and with underfill bonds, ['16-high', '24-high', '32-high'] exceed 95 C at worst; with the interleaved channels (#171) + hybrid bonds mid/best stay at [64.5, 48.6] C. Thinner dies alone do not remove the heat.
- **gpu_spare_core_yield_**: 0.852 / 0.894 / 0.923 800 mm2 die yield with 12 spare cores — PASS: spares lift yield from [0.449, 0.571, 0.67] (all cores must work) to [0.852, 0.894, 0.923]; regeneration keeps [0.97, 0.985, 0.994] of units in spec over life (vs 0.97).
- **gpu_guardband_**: 0.018 / 0.071 / 0.106 GPU dynamic power saved — PASS as a pointer: ~[1.8, 7.1, 10.6]% power saved at the same clock (or more clock at the same power).
- **gpu_3d_shrink_**: 0.9 / 1.9 / 3.88 compute per footprint area vs one layer — PASS with a cooling cap: x[0.9, 1.9, 3.88]; without the cooling the 2-4 layer gains are heat-capped. Transistors themselves do not shrink below lithography / atomic limits (Si lattice 0.543 nm).
- **densify_material_**: 1.048 / 1.098 / 1.132 thermal conductivity multiple after densifying — PASS: k x[1.048, 1.098, 1.132], strength x[1.127, 1.35, 1.616]. Gains are modest (porosity 10% -> 2-7%); full density is the cap.
- **thin_part_margin_**: 2.39 / 4.79 / 10.7 fracture safety factor of a thinned Si die (K_IC 0.9 MPa*m^0.5) — PASS as a pointer: SF [2.39, 4.79, 10.7]; worst (no healing, 2 um edge flaw) is the dicing/grinding damage case.
- **new_mats_**: 2 / 4 / 7 readiness of the open candidate families (1-9) — PASS as a list: open families only; the trade-secret mats are pointers, named only.
- **exploration_paths_**: 1 / 3 / 5 readiness level range (1-9) — EXPLORATION ONLY: open, not filed, no performance numbers claimed.

- **Registry and tests:** 413 sims, 0 errors; 53 tests OK (T41 added).
- **needs_sim = 0:** all 226 picks, every open choice (#201–#217, #251–#268), EXP-1..15, every new knob and the sealed key are served.

## 9. Combine
- 1,835 items; 3,365,390 two-way pairs; all scored, 0 skipped.
- 33,660 low-ranked pairs cycled back in.
- 327/327 rows; 2,530 messages checked; coverage 1.0; the same 40 old flags, 0 new.
- **top10_concentration 0.636** is flagged (>0.40). The sample is small (11 new items), and the hubs are INV317 and INV321, the known tag-rich rows.

## 10. Filing placement (content only; no claims; filed packets untouched)
- **HBM stacks** (hex footprint, interleaved channels, stepped stack, thinned-die P tier, spare dies #264, thermal grid): **PPA-19 family**. Filed PPA-19 already describes hex-footprint stacked memory with cooling channels. New thinning and healing detail goes into a later filing with a new date.
- **Rack board / interposer / superunit / RACKLINK and the chip-to-rack paths** (#11, #265, #266): **PPA-16 family** (rack board piece 200 in superunit 202).
- **GPU spare-core regeneration, guardband and logic stacks:** the same compute content, as a new provisional or a continuation of the PPA-16/19 line (counsel picks).
- **Self-healing and densified materials:** materials content, with the trade-secret recipes kept out of filings.
- **Exploration paths:** not for filing until picked.

## 11. Still open
- The picks on #262–#268 and EXP-10..15.
- Real thermal resistance per layer and power data (the 1-D model is first-order).
- Whether bond-level healing works at copper-copper hybrid bonds (research).
- Warpage and handling of dies under 20 µm.
- Export-control review of S-CHIP-M.
- Counsel to confirm PPA-16 vs PPA-19 vs a new provisional for the GPU part.
- The top-10 hub flag.


## ERRATA  
Earlier "open / not picked / the to accept" wording in this file is superseded: per and the choice boxes, #201-#217, #251-#268 are PICKED = the with every option kept; EXP paths kept (-: EXP-8, EXP-10, EXP-11 are the genuinely new exploration paths; EXP-7, EXP-12..15 restate the existing work; EXP-9 is the question). See 09-new-ideas/full-run-/RESULTS-.md.
