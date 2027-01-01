# C3: Max improvements pass and best versions — 19 Nov 2026 (private)

Everything was rerun or reused only where a change touches it: verified cells from the last full run were reused (418 of 426); the 8 touched cells (the original-six cell that regressed, the linked-holders cells) were rerun; the cold stage was rerun with the C2 placement answer as a sixth knob; the combined stacks come from the combine run. Both lanes, worst / middle / best, exhaustive ground truth. The designs only; optional ideas go to the sealed file only. Nuclear stays separate (9 cells, not here).

## 1. What changed in this pass

| Item | Before | After | Why |
|---|---|---|---|
| Linked holders (2-3 holders, extra holdgate/latch), Lane A gain worst / mid / best | -10.3% / +0.4% / -0.4% | +107.4% / +36.1% / +4.0% | F-L1: the old pair-only baseline came from an older model without the common-mode term; it is now scored in the same model as the new designs, so the comparison is like for like (the worst-case gain rests on the assumed common-mode shares [A]) |
| Coldest stage best version | previous best (no placement knob) | +9.9% / +7.5% / +7.0% | C2 S3-2a: placement B (tower in the cold liquid of the freezer-style chain) is the best of the three placements; Lane A at the exhaustive best in all three cases after a warm start from the saved best (a single cold start was within 0.1%) [stand-in factors A] |
| Original six, PPA-5 SSO 700 km best case (D3) | Lane B 1.524 vs its own first pass 1.680 | Lane B no longer below its first pass in any of 426 cells | Lane B warm-started with its own earlier bests; threshold not loosened |

## 2. Best version per invention (Lane A; gains vs each item's own baseline, worst / middle / best)

| # | Invention | cells | Lane A gain | Lane B gain | cells with a gain | maturity |
|---|---|---|---|---|---|---|
| 1 | M6 baseplate | 3 | +938.4% / +1067.1% / +1156.3% | +938.4% / +1067.1% / +1156.3% | 100% | M1 modelled only (model values, no draft |
| 2 | M7 superconductor link | 3 | +694.6% / +635.5% / +595.9% | +686.9% / +635.5% / +595.9% | 100% | M1 modelled only (model values, no draft |
| 3 | M1 loop coolant | 2 | n/a / +466.6% / +462.3% | n/a / +466.6% / +462.3% | 100% | M2 modelled + application text on file |
| 4 | M3 cover / insulation | 3 | +278.3% / +279.9% / +280.8% | +278.3% / +279.9% / +280.8% | 100% | M2 modelled + application text on file |
| 5 | M5 structural metal | 3 | +228.0% / +243.4% / +252.5% | +228.0% / +243.4% / +252.5% | 100% | M2 modelled + application text on file |
| 6 | M2 heat store | 3 | +244.7% / +235.3% / +234.4% | +244.7% / +230.6% / +225.4% | 100% | M2 modelled + application text on file |
| 7 | PPA-2 fibre-ice module | 3 | +115.7% / +115.7% / +115.7% | +115.7% / +115.1% / +115.7% | 100% | M2 modelled + application text on file |
| 8 | Qubits / quantum support (readout, cold stage) | 3 | +113.9% / +76.3% / +53.3% | +3133.6% / +3894.5% / +4859.5% | 100% | M2 modelled + application text on file |
| 9 | PPA-3 lightweight hull | 3 | +79.0% / +79.0% / +79.0% | +79.0% / +79.0% / +79.0% | 100% | M2 modelled + application text on file |
| 10 | PPA-1 service/care vehicle | 3 | +98.5% / +69.3% / +53.2% | +98.5% / +69.3% / +53.2% | 100% | M2 modelled + application text on file |
| 11 | M4 radiator surface | 3 | +69.6% / +59.8% / +56.1% | +69.6% / +59.8% / +56.1% | 100% | M2 modelled + application text on file |
| 12 | PPA-6 fab park | 3 | +72.9% / +56.1% / +48.1% | +72.9% / +56.1% / +48.1% | 100% | M2 modelled + application text on file |
| 13 | Linked holders (2-3 holders, extra holdgate/latch) | 3 | +107.4% / +36.1% / +4.0% | +78.7% / +18.3% / -10.5% | 100% | M2 modelled + application text on file |
| 14 | PPA-4 power + compute campus | 3 | +45.8% / +24.6% / +24.0% | +45.9% / +24.7% / +24.1% | 100% | M2 modelled + application text on file |
| 15 | Light selectors + single-photon source (ten selectors) | 3 | +29.2% / +29.1% / +29.3% | +29.2% / +29.1% / +29.3% | 100% | M2 modelled + application text on file |
| 16 | PPA-5 orbital compute | 3 | +22.4% / +22.8% / +23.1% | +22.4% / +22.8% / +23.1% | 100% | M2 modelled + application text on file |
| 17 | Brain structure (3 subs + central store, shadows, observers) | 9 | +10.5% / +20.3% / +36.7% | -69.0% / -38.6% / -11.6% | 100% | M2 modelled + application text on file |
| 18 | Thermal stack: TIM compound | 3 | +7.6% / +11.8% / +16.5% | +11.5% / +22.8% / +37.6% | 100% | M1 modelled only (model values, no draft |
| 19 | Cross-chip sharing and compensation | 12 | +6.9% / +3.2% / +1.8% | +7.6% / +3.5% / +2.0% | 100% | M1 modelled only (model values, no draft |
| 20 | OM chip line (feed, lane routing) | 24 | +0.9% / +1.4% / +1.7% | +15.3% / +17.3% / +18.7% | 88% | M2 modelled + application text on file |
| 21 | Thermal stack: freezer-style cooling vs the setups | 45 | +0.0% / +0.0% / +0.0% | -1.8% / -1.5% / -0.5% | 0% | M2 modelled + application text on file |

Gains are in each item's own unit (for the materials M1 to M7 this is mass or a ratio, so the very large percentages are not comparable with other rows). Scorecard values are the percent gains from `SYLDRUN-SCORECARD-2026-11-19.csv`. Rows at +0.0% are verified by the exhaustive scan: no setting of the options beats the setup there, so the honest result is 'no gain available from the options'; they were not dropped.

## 3. Best-version settings (Lane A best, from the checked run)

### Coldest stage (with C2 placement)

- worst: radius, supports, insulation layers, film nm, scaled-sim factor, placement = 16, foil-aerogel stack, 0, 0, 2, B in the cold liquid; score 95.11 (previous best 86.50); Lane B 99.9% of the best
- mid: radius, supports, insulation layers, film nm, scaled-sim factor, placement = 16, foil-aerogel stack, 0, 0, 2, B in the cold liquid; score 115.23 (previous best 107.17); Lane B 99.7% of the best
- best: radius, supports, insulation layers, film nm, scaled-sim factor, placement = 12, foil-aerogel stack, 0, 0, 3, B in the cold liquid; score 126.82 (previous best 118.48); Lane B 100.0% of the best

### Quantum memory, linked holders, photon source (settings as found)

- qmem worst: 0, combo, 3, 1, 3, 250
- qmem mid: 0, combo, 3, 1, 3, 250
- qmem best: 0, combo, 2, 1, 3, 250
- link2 worst: 2, mixed, all, 1.0, 1
- link2 mid: 2, mixed, all, 1.0, 1
- link2 best: 2, mixed, all, 0.5, 2
- photon2 worst: pnr, 0.05, 16, 1.0, 0, 0, volleys
- photon2 mid: pnr, 0.05, 16, 1.0, 0, 0, volleys
- photon2 best: pnr, 0.2, 16, 1.0, 0, 0, volleys

### Materials M1 to M7 (middle case)

- M1-coolant: kformate, 20, 2.0, 1
- M2-heatstore: [REDACTED media B], 40, 0.05, 4
- M3-cover: aerographite, 200
- M4-surface: radfilm, 70, 0
- M5-structural: cfrp
- M6-baseplate: diamond, 5
- M7-superconductor-link: fesc, 40, 0.8
- PPA-1: 700, NaIon, pir, 200, zeolite
- PPA-2: nanocellulose, 10, aerographite, 300, ammonia
- PPA-3: al, 2, foamglass, 100, 0.4
- PPA-4: 55, 1.0, 70, 5, 2
- PPA-5: 65, radfilm, 0.28, 120, 2, 0
- PPA-6: 6, 0.95, 300, 1.0, 7, 0

### Original six (best place per item, middle case)

- PPA-1 (Mobile service of disabled or fleet vehicles), best place temperate: 11, 3, 0.02
- PPA-2 (Bases built from the modules), best place arctic: 46, 8, 0.0
- PPA-3 (Floating bases), best place temperate: 60, 11, 0.0
- PPA-4 (A co-located power island and modular compute campus), best place cold: 22, 6, 0.02
- PPA-5 (Orbital, solar-powered computing that takes load off gr), best place LEO 500 km: 4, None, 0.05
- PPA-6 (Semiconductor fabrication plants), best place cold: 23, 6, 0.0

## 4. Best packages (the pieces together)

- **AI full-stack package, m up to 8 (free):** mem=Gen-2|ceiling/P, omtune=saved, m=8, tim=saved, fz=10, route=tuned. Gain (J, geometric mean of six workloads) +194% / +219% / +260%. Syldrun-found, needs the pick/tweak.
- **AI full-stack package, m up to 2:** mem=Gen-2|ceiling/P, omtune=saved, m=2, tim=saved, route=tuned. Gain (J, geometric mean of six workloads) +64% / +69% / +74%. Syldrun-found, needs the pick/tweak.
- **AI full-stack package, iso-bandwidth (m=1):** omtune=saved, m=1, route=saved. Gain (J, geometric mean of six workloads) +9% / +5% / +4%. Syldrun-found, needs the pick/tweak.
- **Software package:** the Syldrun brains with the timer rule of for every lease and temporary cloud (C2 SWe), mesh count chosen per case (C2 AP4).
- **Cold-stack package:** coldest stage in the cold liquid (C2 S3-2a), with the freezer-style loop enhanced with the parts .

## 4B. Card answers (to)
The best versions of the diamond-replacement making (three paths) and of the lock stack (balanced, max-hold, light, plus the full description and the  staging-in-temp-shadow-clouds comparison) are in `C6-CARD-ANSWERS-2026-11-19.md`; they are Syldrun-found and need the pick or tweak. AI use is marked on all the inventions.

## 5. Low-gain areas and what was done

| Area | Result | Action |
|---|---|---|
| Thermal stack: freezer-style cooling vs the setups | +0.0% / +0.0% / +0.0% | +0.0%: none of the freezer-style options beats the setups (exhaustive); kept as reported (no gain invented) |
| OM chip line (feed, lane routing) | +0.9% / +1.4% / +1.7% | small: Gen-1 near no gain; gains are in the lines that save wall power; kept as reported (no gain invented) |
| Brain structure (3 subs + central store, shadows, observers) | +10.5% / +20.3% / +36.7% | worst case small; middle and best positive; kept as reported (no gain invented) |
| Cross-chip sharing and compensation | +6.9% / +3.2% / +1.8% | 2 to 7%, fair baseline; kept as reported (no gain invented) |

Combined with the rest the low-gain pieces are also low in the combined stacks (section 5 of the combine report). Nothing was loosened to make them look better.
