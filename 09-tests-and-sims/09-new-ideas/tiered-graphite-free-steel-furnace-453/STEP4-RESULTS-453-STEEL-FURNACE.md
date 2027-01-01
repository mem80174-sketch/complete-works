# STEP 4 RESULTS - #453 Tiered Graphite-Free Steel Recovery Furnace & Steel-Plant Stack/Slag/Dust Refinery

Private. Prepared Wed Dec 23, 2026 (PT) for the project. Nothing filed, sent, paid or published.
Source messages: - (Dec 23, 2026), Step 4 requested in: .

![Cutaway](tiered_steel_furnace_diagram.png)

## 1. Plain summary
- The physics works on paper as an energy-conserving system: the theoretical floor to melt cold steel is about **381.2 kWh/t**, and every case uses more than that.
- Pre-heating the steel to ~1,180 C in the upper tiers means the bottom induction bath only has to supply about **157 kWh/t** of heat, so **electricity** drops to **264.0 / 220.1 / 243.4 kWh/t** versus **520 / 450 / 400 kWh/t** for a conventional EAF.
- Honest catch: the rising exhaust only delivers about **60.8 / 72.6 / 83.3 kWh/t** to the upper tiers, but they need about **271.0 / 263.6 / 259.6 kWh/t**. So the upper tiers need auxiliary heat, and total fuel is **314.5 / 279.0 / 220.4 kWh/t**. Total primary energy is **580.7 / 503.6 / 471.0 kWh/t**, which is similar to, not far below, an EAF's total. The gain is cheaper fuel instead of electricity, no graphite, steady power, and recovered metals.
- Money (gross, before capital and refining costs): **$25.13 / 61.0 / 122.47 per tonne** (worst / mid / best), about **$12.56 / 45.75 / 122.47 million/yr** for a 500k / 750k / 1M t/yr mill.

## 2. Energy balance (per tonne liquid steel, worst / mid / best)

| Item | Worst | Mid | Best |
|---|---|---|---|
| Theoretical floor, cold steel 25 -> 1600 C (kWh/t) | 381.2 | 381.2 | 381.2 |
| Heat to bring steel 25 -> 1180 C in upper tiers (kWh/t) | 224.6 | 224.6 | 224.6 |
| Heat 1180 -> 1600 C incl. fusion, bottom bath (kWh/t) | 156.7 | 156.7 | 156.7 |
| Upper tiers heat needed (kWh/t) | 271.0 | 263.6 | 259.6 |
| Rising heat delivered to upper tiers (kWh/t) | 60.8 | 72.6 | 83.3 |
| Auxiliary heat needed by upper tiers (kWh/t) | 210.2 | 191.0 | 176.3 |
| Bottom induction electricity (kWh/t) | 265.1 | 223.5 | 200.6 |
| Total electricity, net of ORC recovery (kWh/t) | 264.0 | 220.1 | 243.4 |
| Total fuel (kWh/t) | 314.5 | 279.0 | 220.4 |
| Total primary energy (kWh/t) | 580.7 | 503.6 | 471.0 |
| Conventional EAF electricity (kWh/t) | 520.0 | 450.0 | 400.0 |
| Electricity reduction vs EAF (%) | 49.2 | 51.1 | 39.1 |
| Exhaust left after upper tiers (kWh/t) | 105.7 | 92.3 | 81.4 |
| ORC power from leftover exhaust (kWh/t) | 2.11 | 4.43 | 7.16 |
| Absorption cooling from leftover exhaust (kWh_th/t) | 15.86 | 25.83 | 35.82 |
| Top slag heater | oxy-fuel | oxy-fuel | plasma |
| Conservation check | PASS | PASS | PASS |

Mass balance closes in every case (charge + flux + oxygen into oxides = steel + copper + aluminum + slag + dust + other losses).

## 3. Economics (per tonne liquid steel, worst / mid / best)

| Item | Worst | Mid | Best |
|---|---|---|---|
| Graphite electrodes avoided ($/t) | 5.6 | 10.2 | 23.2 |
| Copper recovered (kg/t) | 0.68 | 2.18 | 4.57 |
| Copper value ($/t) | 6.14 | 26.28 | 55.2 |
| Aluminum recovered (kg/t) | 0.45 | 2.14 | 5.48 |
| Aluminum value ($/t) | 0.68 | 4.29 | 13.16 |
| Zinc recovered from dust (kg/t) | 1.44 | 3.29 | 6.14 |
| Zinc value, gross ($/t) | 3.46 | 9.22 | 19.64 |
| Dust toll/disposal avoided ($/t) | 1.44 | 2.89 | 4.4 |
| Upgraded carbonated slag value ($/t) | 0.5 | 1.8 | 4.55 |
| Slag CO2 stored (kg/t steel) | 5.0 | 12.0 | 19.5 |
| Energy cost saving vs EAF ($/t) | 7.31 | 6.33 | 2.32 |
| Total benefit ($/t) | 25.13 | 61.0 | 122.47 |
| Conservative total, zinc left with toll processor ($/t) | 21.67 | 51.79 | 102.83 |
| Mill size (t/yr) | 500000 | 750000 | 1000000 |
| Total benefit ($M/yr) | 12.56 | 45.75 | 122.47 |
| Graphite avoided (t/yr) | 700.0 | 1275.0 | 2900.0 |

Notes: copper price basis $5.48/lb spot on 23 Dec 2026 (worst case uses a scrap discount). Graphite basis ~1.7 kg/t EAF average (GrafTech 2025), range 1.4-2.9 kg/t. Copper recovery 30/60/85% because liquid copper clings to steel. Capital cost, refractory wear, inert-gas cost and separation equipment are not deducted; these are gross benefits.

## 4. Grid peak / flicker (like-for-like throughput)

| Item | Worst | Mid | Best |
|---|---|---|---|
| Throughput compared (t/h) | 100 | 120 | 150 |
| Continuous induction steady draw (MW) | 26.6 | 26.9 | 37.6 |
| Continuous peak, unbuffered (MW) | 29.3 | 29.6 | 41.3 |
| Conventional EAF average (MW) | 52.0 | 54.0 | 60.0 |
| Conventional EAF peak (MW) | 83.2 | 81.0 | 84.0 |
| Peak reduction vs EAF peak, buffered (%) | 67.1 | 65.7 | 53.9 |

Continuous induction removes the bore-in arc short-circuits that cause EAF flicker. Peak-to-average falls from about 1.4-1.6 (EAF) to about 1.10 unbuffered / 1.03 with the #383 battery + capacitor buffer.

## 5. Physics flags (honest)
- Liquid copper wets and clings to solid steel (capillary action); literature reports removal limited by adherence, so copper recovery is modeled at 30/60/85%, not 100%. Rocking, slow spin, gas blow-off and vibration are assist levers whose real gain is needs_test.
- Zinc: metallic zinc melts at 420 C but boils at 907 C; galvanized coatings mostly oxidize. Tier 1 at 450-500 C will mainly drive off organics/coatings and melt lead/tin; zinc leaves mostly as vapor/oxide in the off-gas and is caught in the baghouse, i.e. zinc recovery is via dust, not a tier-1 drip.
- Slag melts ~1,300-1,450 C (tuned flux ~1,250-1,300 C), i.e. before or around steel, and floats (slag ~3.0 vs steel ~7.0 g/cm3).
- Induction heats conductive metal well but heats non-conductive slag poorly; a non-graphite top heater (oxy-fuel / plasma / susceptor crown) is required for slag fluidity.
- Ultrasonic probes cannot touch 1,180 C metal directly; use a cooled ceramic waveguide or non-contact pulsed electromagnetic forcing.
- No over-unity: every case total primary input exceeds the ~381 kWh/t theoretical floor.

## 6. Step 4 combine
- Catalog: **3,144 items**, **9,881,592 directed pairs**, all master rows #1-#453 present (none missing).
- Hub-fair scorer (step4_scorer.hub_fair_scores): top-10 concentration **0.137** (old scorer 0.3588); largest hub share **0.2411**; no hub above 40%. Top hubs: INV317 (0.2411), INV275 (0.1724), INV452 (0.1495), HCONRACK1 (0.1269), INV153 (0.1247), PCONRACK1 (0.1244).
- Scorer limitation found and fixed for this run: the shared engine uses only 15 generic tags, so hub-fair scores tie in large blocks and four #453 knobs (shred/spin, double feed, cradle, history) carry no tags and score 0. Its top lists were dominated by unrelated items. A domain-relevance ranking plus a functional review of every master row against every #453 anchor (6,902 pairs) was added; verdicts below come from that review.
- Functional verdicts: NO_LINK 5684, SUPPORT 654, PRIVATE_SEPARATE 98, LOW 308, NEEDS_SIM 14, WIN 144.
- Tests: **30/30 PASS** (energy conservation, preheat not above available rising heat, waste-heat recovery not above leftover exhaust, mass balance, grid peak lower, economics sums, tier order, logging checks).

### Winning and supporting combinations carried into the architecture (Dec 20 rule: none omitted)

| Combination | Verdict | What it adds | Where carried (Tier C/M/P) |
|---|---|---|---|
| #451 + #453 | WIN | #451 coal-stack/byproduct refinery ported to the steel plant: stack side-stream heat capture, density/spin/layered-filter sorting, ultrasound knockdown, dissolved-metal recovery, CO2 mineralization, geopolymer blocks from slag | All tiers (core of the) |
| HCOALSTACK22 / HCOALSUBF22 / HCOAL4ALL22 / HCOALGEO22 / HCOALCENO3 / HCOALLEANPOD3 / HCOALGRID22 + #453 | WIN | #451 sub-knobs: low-back-pressure stack side-stream, lower-temperature sub-furnace + sifter, all-4 hub, geopolymer blocks/panels, cenosphere skimming, containerized starter pod, brownfield grid + cooling upgrade | Tier C starter pod; Tier M/P full refinery |
| #106 + #453 | WIN | Waste-heat harvest + storage + reuse (TEG/ORC) on exhaust left after upper tiers | Tier C/M/P |
| #119 + #453 | WIN | Standing recapture rule: keep small returns (leftover exhaust, coil cooling-water heat, slag sensible heat) | All tiers |
| #240 + #453 | WIN | Heat insulation/foil to hold heat during the slow-cook soak (saves ~3.6-4.0 kWh/t over a 30 min soak) | Tier M/P |
| #23 + #453 | WIN | Magnets/induction: electromagnetic stirring of the induction bath during slow-cook | Tier M/P |
| #244 + #453 | WIN | Timed/pulsed magnets: non-contact pulsed-EM knock-off of clinging copper droplets in Tier 3 | Tier P |
| #246 + #453 | WIN | Strong magnets near copper: magnetic separation of steel from copper after shredding | Tier C/M/P |
| #293 + #453 | WIN | Vibration/ultrasonic transducers: precision knock-off of sticky droplets | Tier M/P |
| #383 + #453 | WIN | Battery + capacitor hybrid store buffers coil switching and retrofit EAF flicker; isolated feeds for data-center co-location | Tier C/M/P |
| #3 + #453 | WIN | Wellspring power + compute campus with grid battery blocks: data center city + steel plant site | Tier C co-located park; Tier P loop |
| #379, #288, #210, #26 + #453 | SUPPORT | Heat-activated split cells, energy-degradation cleaner follower stage, excess-heat conversions, heat/power cross-feed loop | Tier P energy loop |
| #384, #104 + #453 | SUPPORT | Liquid-salt drying + evaporative cooling; distributed cooling network for the co-located compute | Tier C/P |
| #103 + #453 | SUPPORT | PCM thermal buffer for tier temperature stability | Tier M |
| #353, #56, #85, #86, #269 + #453 | SUPPORT | Battery-to-grid and shared power buffers / stores for peak smoothing | Tier C/M |
| #161, #273, #27 + #453 | SUPPORT | Eddy/magnetic levitation effects, vortex/spin sorting, spinning parts for pre-sort and bath swirl | Tier C/M |
| #15 + #453 | SUPPORT | Sound/frequency/vibration methods as alternate knock-off drive | Tier M |
| #152, #153 + #453 | SUPPORT | Containerized modular packaging for starter pods and modules | Tier C |
| #301, #305 + #453 | SUPPORT | Self-building / hexagon spider factory for fast plant construction (manufacturing boom) | Tier M |
| #406, #407 + #453 | SUPPORT | Faster concrete curing and sprayed-concrete forms: outlets for slag-based binders/blocks | Tier M/P |
| #321 + #453 | SUPPORT | Closed-loop water for slag granulation/cooling water | Tier M |
| #72, #279 + #453 | SUPPORT | Hex/honeycomb modular tiles for linings and module layout | Tier M |
| HCOALBIN22, PICK125, PUB-WAAM + #453 | SUPPORT | Leach bin with ultrasonic + spin separation (#451); shred + modular recovery train; large steel-part additive manufacturing as downstream outlet | Tier M |
| Dataplex (the words , ; campus use) | SUPPORT | Dataplex modular data-center complex co-located with the steel plant | Tier C/P |


Syldrun: kept out of all commercial results and savings per the Dec 21 rule . It stays only as a private, unbuilt future-roadmap control-layer pointer.

## 7. Three build tiers (multiple options inside each)

### Tier C - Commercial
1. **C1 Retrofit add-on to existing EAFs:** #451-style stack side-stream + baghouse dust zinc/iron recovery + slag CO2 mineralization, plus shred/magnet/spin pre-sort and #383 flicker buffer. Lowest capital; keeps the EAF.
2. **C2 Modular 25-50 t/h zero-graphite induction mini-mill:** pre-sort + briquetting + exhaust preheat + continuous induction with oxy-fuel top slag heater; containerized modules (#152/#153).
3. **C3 Co-located dataplex + steel park:** Wellspring campus (#3) power with grid batteries, isolated transformer feeds, mill waste heat (#106) to absorption cooling for the dataplex; retired rack steel as clean side stream.

### Tier M - Middle / Heavy Industrial
1. **M1 High-cadence multi-module continuous tower** (4 modules x ~30 t/h mid) with Tier 1-3 liquation and induction bottom.
2. **M2 Full #451 stack/slag/zinc refinery** on the tower off-gas: dust zinc + iron, carbonated slag to cement/aggregate/geopolymer blocks (#406/#407 outlets), cenosphere-style skimming.
3. **M3 Heat-integrated M1 + M2** with insulation (#240), PCM buffer (#103), closed-loop water (#321), and fast factory construction (#301/#305).

### Tier P - Private / Top-End Best
1. **P1 Full 4-tier inert-atmosphere liquation** with slow tumble and sloped perforated grate, double feed (top slag recovery, bottom copper drip to outdoor feed).
2. **P2 Non-contact pulsed-EM (#244) + ultrasonic (#293) de-wetting** of clinging copper, plus inert-gas blow-off.
3. **P3 Closed-loop CO2 slag mineralization + absorption-chiller data-center energy loop** (#106/#379/#288 recapture; leftover exhaust gives ~16-36 kWh_th/t cooling), rocking cradle / near-180 glide or low spin for slag removal, slow-cook soak with EM stirring (#23).

## 8. Prior patents and prior art (initial screen)
See PRIOR-PATENT-SEARCH-453.md and PRIOR-ART-SCREEN-453.md. Short version: copper sweating under inert conditions (US 3,776,718 A), continuous scrap preheat/steelmaking (CN 111,100,968 B), induction + plasma hybrid heating (WO 2022/264,030 A1), CO2-cured slag products (US 10,633,288 B2) and EAF dust zinc recovery (WO 2024/261,207 A1) are public. Candidate white space is the integrated tiered tower with sequential Al then Cu liquation, double-feed recovery, de-wetting assists, rocking slag removal and the #451-style refinery as one system.

## 9. Files
- step4/sim_453_steel_furnace.py, step4/SIM-RESULTS-453.json
- step4/run_combine_453.py, step4/STEP4-COMBINE-453.json, step4/domain_rank_453.py, step4/STEP4-DOMAIN-RANK-453.json, step4/functional_combine_453.py, step4/STEP4-FUNCTIONAL-453.json
- tiered_steel_furnace_diagram.png
- INCLUSION-MATRIX.md, SIM-COVERAGE.md, NO-MISSES.md, SKIPPED-AND-LOW-RANKED.md, SAFE-SUMMARY.md
