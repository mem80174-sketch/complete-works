# — Battery / fuel-cell / fuel DENSIFICATION run (the seed) + everything since PPA-18 + all filed + secrets

Owner: the project (sole inventor). Everything here is the and source-tagged. optional ideas appear only as sealed numbered choices (sealed/SEALED-.md).
**Nothing was filed, paid, sent, ordered or contacted.** This is a free screen, not a paid FTO or a legal opinion.

- Run: Fri Nov 27, 2026, ~10:47–.
- Checksums: start 54/54 + 132/132; end, see scratch/verify-end-.log.
- **Combine:** 2,074 items; 4,299,402 pairs scored both ways; 0 skipped; 327/327 rows; 185 knobs from onward (32 new this run).
- **needs_sim 0.** Tests 129/129 pass (5 new). Registry 525 sims (6 new).
- The message audit covers the words logged through; is being logged by the parent.

## The seed (verbatim in NEXT-RUN-SEED-.md) and this run's scope 
- **Seed:** compress or shrink or make denser batteries, their fuel cells, and fuel/energy, using the path stuff from the devices family or other things on record, for more power, more fuel/energy, lighter weight and saved space.
- **Scope :** "."

## What went in as knobs
1. **Seed:** HBATDENSE1, HFCELLDENSE1, HFUELDENSE1, HPATHSTORE1.
2. **Everything since PPA-18 (64/206,175):** all SEED-A/SEED-B, and knobs (153, carried in), plus HSINCEPPA18ALL1.
3. **All 18 filed provisionals as knobs:** HFILED204907 … HFILED206175, HFILEDALL1, plus HFILED269 (#269 battery pack, PPA-17 claims 68–74).
4. **Secrets / sealed, named only:** SEAL-SECRETSALL, SEAL-TS-GPU-FMT, SEAL-TS-TOWER-PROC, SEAL-TS-TRAP-MAT, SEAL-MIL-GPU-, SEAL-MIL-QUBIT-, SEAL-NUC-FUEL. Also the 93 private trade-secret pointers already in the combine.

## Densification numbers (worst / mid / best; public baselines; assumptions marked A)

| Measure | Baseline (public, named) | Worst | Mid | Best | Needs a bench test / teardown |
|---|---|---|---|---|---|
| Pack Wh/kg, mainstream cells (system-credited) | CATL Qilin CTP3.0, 255 Wh/kg at 72 % volume use | 255 | 292.5 | 339.5 | Volume use 78/85 % (A); cell mass fraction tracks volume (A); structure credit 0/5/10 % (A) |
| Pack volume for the same energy | Qilin = 1.00 | 1.00 | 0.923 (−7.7 %) | 0.847 (−15.3 %) | Volume use (A); ceiling 88 % = BYD US 12,230,820 B2 claim range |
| Mass of a 100 kWh pack (reference size only) | 392 kg | 392 | 342 (−50 kg) | 295 (−98 kg) | As above |
| High-end cells (Amprius SiCore 450 Wh/kg, 1,000 Wh/L) in the pack | cell values | 324 Wh/kg / 720 Wh/L | 372 / 785 | 431 / 863 | Same assumptions; 1C-rate cells only |
| Pocket buffer → energy-design cells (net Wh/kg ×) | Amprius 390 (10C) vs 450 (1C); lithium-ion capacitor 13–17 Wh/kg (Musashi/JSR) | **0.984 (a loss)** | 1.079 | 1.124 | Pulse energy share 0.5/0.2/0.1 % (A); buffer losses not measured |
| Feed-path loss gain (the path family) | — | 0 % | +0.6 % | +1.5 % | Pack feed loss 2–3 % (A); cut 0/30/50 % (A) |
| H2 per litre of box space (700 bar tubes in the chamber/path spaces) | Mirai 2nd gen: 3 tanks, 141 L, 5.6 kg (39.7 g/L internal), 6.0 wt % | 31.2 g/L | 33.8 | 36.0 (+15.5 % vs square-packed tubes) | End-cap/fitting mass 10/5/2 % (A) → 5.45 / 5.71 / 5.88 wt %; tank walls excluded, so this is an upper bound |
| PEM fuel-cell stack power density | Toyota 2nd gen 5.4 kW/L (excl. end plates; 4.4 incl.), 1.11 mm cell pitch | 5.4 kW/L | 5.99 | 6.66 | Pitch 1.11/1.0/0.9 mm (A); per-area power held constant (A); membrane and flow-field durability |
| Other fuels (for choice only) | LOHC 6.2 wt %, 57 g/L (Hydrogenious); hydrides 1.1–1.85 wt % (DOE) | — | — | — | LOHC release heat not quantified here |

**Honest bounds:**
- No new chemistry and no over-unity. A store gives back at most what went in, minus losses.
- The seed does not close the earlier gaps: leftover energy door 1.875 vs 2.8; path cap 1.167; store-feed 1.198 (generous 1.258).
- The best case for mainstream cells (~340 Wh/kg system-credited) is still below today's best cells (450–500 Wh/kg). Packing and structure are where the pieces help; chemistry sets the ceiling.

**What the freed room could carry (reference 100 kWh pack):**
- Mid case: 50 kg and 7.7 % of the volume back. Best case: ~98 kg and 15 %.
- That room can go to more cells (more range/runtime, same box) or to payload. On spiders, craft and rack units it is either more runtime or a smaller housing; both stay selectable.

## Tiers (C least → P best; all selectable)
- **C:** mainstream cells, packing only (the chamber-wall seating + shared cooling walls). 255–292 Wh/kg.
- **M:** C plus pocket buffer with energy-design cells (short pulses only), the path-family feed, and hex small-tube H2 in the chamber spaces. ~292–330 Wh/kg; +8 % H2 per box.
- **P:** high-end silicon-anode cells in the pack, full structure credit, thinned fuel-cell stack. Up to ~431 Wh/kg / 863 Wh/L; up to 6.66 kW/L stack. All assumptions need a bench test.

## How the path-family pieces performed as the storage/feed path
- **Physics:** small. The feed-loss cut adds 0 / 0.6 / 1.5 % delivered energy. The path family helps by placing the store next to the load (HSTOADJ1) and by sharing walls and cooling, not by adding energy.
- **Combine (hub_fair two-way scores, percentile among each battery knob's partners):**
  - **HPATHFD1 is a consistent top partner:** 64th percentile for HBATDENSE1, 86th–99th for the other battery knobs (HFCELLDENSE1 93rd, HPATHSTORE1 99th, HFILED269 86th, HFUELDENSE1 91st).
  - **Cooling pieces are strong:** HBIDICOOL1 and HIMMERS1 score 60th–99.7th.
  - **HTHINDENSE1 is strong for packs:** 85th (HBATDENSE1) and 96th (HPATHSTORE1).
  - **The other path pieces** (HPATHMED1, HPATHDRV1, HANGLE1, HSOLIDWG1, HCAMPATH1, HWPBEAM1) sit mid-pack: 37th–72nd.
  - **Store pieces** (HSTOADJ1, HMINISTO1, HSTORE1) score 81st for fuel cells and 31st–63rd for the others.
  - HFILED205065 scored 0 for some knobs. That is a text-overlap artifact of its short knob text, not a physics result.
  - Full table: step4/BATT-PATH-PAIRS-.json.
- **Since-PPA-18 items that help batteries:** HoldGate-style predictive charge/release (HHGPREDICT1, 61st–84th percentile) and superunit pack consolidation. The qubit items do not help batteries.

## Per-item headline (details and links in PRIOR-ART-CLAIM-SCREEN-.md)

| Item | Call | Closest named art |
|---|---|---|
| Seed S1: denser pack via cells in the chamber / rack walls with shared coolant walls | **ANTICIPATED as CTP/CTB/structural packs. The cable/rack-chamber placement = COMBINATION ONLY** | CATL CN114497826A; BYD US 12,230,820 B2, US 12,300,832 B2; Tesla US 11,962,030 B2, US 12,456,777 B2; energy-storing cable US 2024/0055873 A1; LG cable battery US 2026/0229609 A1 |
| S2: pocket buffer lets energy-design cells replace power-design cells | **COMBINATION ONLY** (buffering is old; the cell-swap rationale is a design choice) | US 6,836,097 B2; US 10,333,319 B2; US 9,722,445 |
| S3: hex-packed small H2 tubes in the chamber / path spaces | **ANTICIPATED as conformable multi-tube tanks. Placement in the filed chambered paths (PPA-16) = COMBINATION ONLY** | US 5,577,630 A; US 10,690,288; US 2007/0075085 A1; SH2APED (EU H2020) |
| S4: thinner, denser fuel-cell stack | **ANTICIPATED** (thin cells and plates are Toyota's public path) | Toyota Mirai 2nd gen; US 7,892,695; US 11,631,880 (assignees to confirm) |
| S5: path-family feed to the store | **COMBINATION ONLY**, already filed matter (64/205,061) | — |
| S6: HoldGate-style predictive charge/release (since PPA-18) | **COMBINATION ONLY** | US 11,204,766; US 11,275,644 B2 (predictive power) |
| Filed #269 claim 69 (honeycomb pack in chamber walls + pocket buffer + per-chemistry controller) | Filed. **At risk of an obviousness combination.** counsel to review for the non-provisional. | US 2025/0379283 A1; US 12,097,681; US 2018/0198154 A1 + US 6,836,097 B2 |
| Filed #269 claim 70 (colour lane per cell → dispersive element → one detector row) | **Looks ANTICIPATED** | PARC US 9,677,916 (one FBG per cell, own wavelength band, AWG/dispersive demux); US 9,203,122; US 10,446,886 B2; US 12,416,514 B2 |
| Filed #269 claim 71 (shares the processor core's dispersive element and detector row) | **Narrow; may HOLD as a combination** | Not found combined with a processor core |
| Claims 72–74 (thermal hold from recaptured heat; flow cells in honeycomb; BAs/AlN spreader) | **OPEN.** Not screened deeply this run | — |
| Structural "massless" battery option | Known; low density (Chalmers 24 → 30 Wh/kg) | Chalmers, Adv. Mater. 2024, doi 10.1002/adma.202409725 |

**HOLDS as its own filing: none this run.** Everything new is improvement or supporting matter for the filed #269 and PPA-16 / 64/205,061 texts, or combination-only.

## Selectable modes kept (both sides of every either/or)
- Cell route: mainstream / high-end.
- Buffer: on / off; lithium-ion capacitor / EDLC.
- Pack: in chamber walls / separate; structural / non-structural.
- Fuel: 700 bar tubes / LOHC / hydride; square / hex packing.
- Fuel-cell pitch: 1.11 / 1.0 / 0.9 mm.
- Feed: wire / the path family.
- Flow-battery variant: on / off.

## Open
- **Bench tests:** volume use and mass fraction in a real chamber-wall pack; structure credit; buffer losses and pulse share; feed-loss cut; tube end-cap mass; thinner fuel-cell pitch durability; LOHC release heat.
- **counsel:** claim 70 vs US 9,677,916 (narrow it in the non-provisional, or lean on claim 71); claim 69 obviousness; whether S1–S6 go in as supporting matter.
- Claims 72–74 deep screen (next run).
