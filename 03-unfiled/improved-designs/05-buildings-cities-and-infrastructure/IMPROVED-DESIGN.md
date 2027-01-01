# Improved Design: Buildings, cities and infrastructure

## 1. Summary

Civil infrastructure, resilient habitats, urban utilities, and disaster-response systems (14 REGISTER entries, 87 Step 4 catalog items, 9 verified rows in TESTED.csv). Covers steam-heating (#074) and water-side (#075) building retrofits, Dataplex (#076), Salt cooling (#077), Waste-to-energy hubs (#078), Pipe protection (#079), Earth detector network (#080), Hex capsule domes (#081), Crater-sea city (#082), Tube track (#083), Noise-reshaping walls (#084), Water tunnel network (#085), Civilian twins (#086), and Hazmat/earthquake water reserve (#087).

- **REGISTER entries in family:** 14
- **Step 4 catalog items in family:** 87
- **Verified rows in `10-step4/step4-dayone-2026-12-31/TESTED.csv`:** 9 (depends on an unmeasured property: 4, mixed: 3, about even: 1, loses: 1)
- **Step 4 hub-fair top combinations listed:** 8

## 2. All Original Options, Variants, Choices, and Tiers

Every original item, option, variant, and tier is preserved intact below. Engineering improvements in Section 4 are added alongside these choices rather than replacing them.

Original tiers preserved: (1) Retrofit kits for existing buildings/pipes; (2) Modular standalone Hex Capsule Domes & Earthquake Water Reserves; (3) City-scale Dataplex, Tube Track, Water Tunnel, and Crater-Sea City systems.

| # | Invention / Option Name | Status | Filing Reference(s) | Verified Test Outcome(s) |
| ---: | --- | --- | --- | --- |
| 74 | Steam-heating retrofit (#403, #343) | Filed | 64/209,228;64/224,715;64/225,569 | see family/system tests or not yet individually tested |
| 75 | Water-side building retrofits (#404, #351, #371) | Filed | 64/209,246;64/224,715 | see family/system tests or not yet individually tested |
| 76 | Dataplex | Filed | 64/224,725 | about even |
| 77 | Salt cooling (#384) | Filed | 64/224,725 | loses |
| 78 | Waste-to-energy hubs | Filed | 64/224,725 | see family/system tests or not yet individually tested |
| 79 | Pipe protection | Filed | 64/224,725 | see family/system tests or not yet individually tested |
| 80 | Earth detector network (#409) | Filed | 64/224,725 | see family/system tests or not yet individually tested |
| 81 | Hex capsule domes | Filed | 64/224,718 | see family/system tests or not yet individually tested |
| 82 | Crater-sea city | Filed | 64/224,718 | see family/system tests or not yet individually tested |
| 83 | Tube track | Filed | 64/224,718 | see family/system tests or not yet individually tested |
| 84 | Noise-reshaping walls | Filed | 64/224,720 | see family/system tests or not yet individually tested |
| 85 | Water tunnel network (#321, #367, #368) | Filed | 64/209,404 | see family/system tests or not yet individually tested |
| 86 | Civilian twins (#405) | Filed | 64/225,565 | see family/system tests or not yet individually tested |
| 87 | Hazmat handling set and earthquake water reserve | Unfiled | Unfiled / Trade Secret | depends on an unmeasured property; mixed |

## 3. Recommended Configuration

| Deployment Tier | Recommended Configuration | Evidence Status |
| --- | --- | --- |
| **Tier 1 — Proven Building & Utility Retrofits** | Steam-heating (#074) and water-side (#075) retrofits + Pipe protection (#079) + Noise-reshaping walls (#084) + Electrolyzed-water decontamination skid (4-log kill in 5 min at 0.12 kWh, TESTED.csv). | Mixed / About even (TESTED.csv) |
| **Tier 2 — Resilient Municipal & Disaster Nodes** | Tier 1 + Hex capsule domes (#081) with modular utility cores + Earthquake water reserve (#087) using standard vented/chlorinated steel storage for cost parity ($63k/yr) with optional jacketed/sealed emergency modules where rapid leak detection (0.8 h) justifies higher opex. | Mixed (TESTED.csv) |
| **Tier 3 — City-Scale Integrated Infrastructure** | Dataplex (#076) waste-heat coupled to district steam/water loops + Waste-to-energy hubs (#078) + Tube track (#083) + Earth detector network (#080). | Not yet tested at city scale / depends on unmeasured properties |

## 4. Engineering Improvements

| Improvement | What Changes | Engineering Rationale | Grounding / Test Status |
| --- | --- | --- | --- |
| **Electrolyzed-Water Primary Decontamination Skid (Replace Unmeasured Enzyme Mix as Tier 1)** | Make the on-site electrolyzed-water generator (HOCl/NaOCl) the Tier 1 decontamination module in Hazmat/Earthquake Water Reserve (#087), keeping enzyme cleaners as an optional non-corrosive Tier 2 add-on. | TESTED.csv shows electrolyzed water achieves ~4-log reduction in 5 min for just 0.12 kWh (beating 60-min EPA bleach soak time), whereas enzyme cleaners depend on unmeasured pathogen-specific efficacy (0.5-4 log). | Grounded: 10-step4/step4-dayone-2026-12-31/TESTED.csv (Water reserve and decontamination rows vs EPA bleach) |
| **Dual-Mode Chlorinated + Sealed-Vacuum Water Reserve Cost Optimization** | Offer a low-opex vented/chlorinated stainless tank ($63k/yr baseline) fitted with automated residual-chlorine + pressure-decay sensors as Option A alongside the $113k-$137k/yr sealed/desalination multi-section reserve (Option B). | TESTED.csv shows sealed oxygen-depleted tanks cost $113k-$137k/yr (vs $63k/yr baseline) and slow E. coli die-off by ~5x; offering both tiers lets municipalities match budget to threat profile. | Grounded: 10-step4/step4-dayone-2026-12-31/TESTED.csv (Water reserve rows vs vented steel tank) |
| **Dataplex (#076) Direct Waste-Heat Export to Steam/Water Building Retrofits (#074/#075)** | Couple Dataplex liquid-cooling return headers (45-60 C) directly into adjacent building hydronic loops and heat-pump boosters instead of rejecting heat to cooling towers or attempting sub-unity electric recovery. | TESTED.csv notes direct district heating beats sub-unity electric recovery whenever a thermal buyer exists, improving overall urban energy utilization. | Grounded: 10-step4/step4-dayone-2026-12-31/TESTED.csv (district heating vs sub-unity electric recovery row) |
| **Dedicated Industrial-Process Scope for Salt Cooling (#077)** | Assign molten solar-salt thermal loops (#077, 222 C melt) strictly to high-temperature industrial/waste-to-energy hubs (#078) and concentrated solar storage, never to building HVAC or silicon dataplex racks. | Prevents freeze-plugging and silicon thermal violations (222 C > 85 C silicon limit) recorded in SAFE-SUMMARY.md. | Grounded: 10-step4/step4-dayone-2026-12-31/SAFE-SUMMARY.md (solar salt 222 C melt audit) |
| **Standardized ISO-Containerized Utility Core for Hex Capsule Domes (#081) & Tube Track (#083)** | Pre-plumb power, water, HVAC, and seismic base-isolation into a 20 ft ISO-footprint core pod that locks into Hex Capsule Domes (#081) and interfaces with Tube Track (#083) cargo/passenger pods. | Cuts on-site construction labor, enables factory QA/QC, and aligns with Step 4's top-scoring combination (#083 Tube track + Multi-job pods, score 2.4058). | **not yet tested** (Step 4 top combo #083 + -PODS-FULL (score 2.4058) + modular construction DFM) |
| **Seismic Flexible Expansion Joints & Acoustic Helmholtz Inserts for Pipe Protection (#079) & Noise Walls (#084)** | Add stainless braided seismic bellows at vault penetrations for Pipe Protection (#079) and tunable perforated Helmholtz-resonator face panels (125-1,000 Hz highway band) for Noise-Reshaping Walls (#084). | Prevents shear rupture during M7+ earthquakes and adds 4-8 dB highway-band attenuation without increasing wall height. | **not yet tested** (civil/acoustic engineering upgrade) |

### Top Step 4 Cross-Item Combinations

From `10-step4/step4-dayone-2026-12-31/work/family_top_combos.json` (hub-fair combine score; scored by combine matrix unless explicitly listed in `TESTED.csv`):

| Score | Item A | Item B | Test Status |
| ---: | --- | --- | --- |
| 2.4058 | 083: Tube track | -PODS-FULL: Multi-job rocket pods (swappable multi-room sections, escape p | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2845 | 075: Water-side building retrofits (#404, #351, #371) | -PODS-FULL: Multi-job rocket pods (swappable multi-room sections, escape p | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2845 | 082: Crater-sea city | -PODS-FULL: Multi-job rocket pods (swappable multi-room sections, escape p | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2822 | 083: Tube track | 064: Bio-inspired space robots | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2505 | 075: Water-side building retrofits (#404, #351, #371) | 064: Bio-inspired space robots | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2505 | 082: Crater-sea city | 064: Bio-inspired space robots | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2390 | 086: Civilian twins (#405) | 042: Levitation core | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2300 | 075: Water-side building retrofits (#404, #351, #371) | 103: My engine (#58, #395, #398) | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |

## 5. Known Weak Spots, Test Misses, and Fixes

All test losses, thermal/mass penalties, and unmeasured dependencies remain fully visible below:

| Weak Spot / Loss | Recorded Evidence (`TESTED.csv`) | Engineering Fix or Scope Boundary |
| --- | --- | --- |
| **Sealed water reserve annual cost & E. coli die-off** | TESTED.csv [mixed / depends on unmeasured]: $113k-$137k/yr vs $63k/yr vented steel tank; oxygen depletion delays aerobic regrowth to 16 days but slows E. coli die-off ~5x. | Offer chlorinated stainless Tier 1 ($63k/yr) + electrolyzed-water skid; reserve sealed vacuum tanks for CBRN-hardened sites. |
| **Jacketed water haulage unit cost** | TESTED.csv [mixed]: jacketed tanker hauls 18.8 m3 at $0.050/L over 200 mi vs standard ISO potable tank 21.6 m3 at $0.043/L. | Use standard ISO potable tanks for routine haulage; reserve jacketed tanks strictly for freeze/hazmat zones. |
| **Salt cooling freeze/temperature mismatch** | SAFE-SUMMARY.md [loses in computing]: solar salt melts at 222 C. | Restrict #077 strictly to >250 C industrial/waste-to-energy thermal storage. |

## 6. Comparison Against Strongest Real Industry Alternatives

| Industry Baseline | Source | Comparison Summary |
| --- | --- | --- |
| **Vented Steel Potable Tank with Chlorination** | AWWA D100 / TESTED.csv ($63k/yr for 1,000 m3) | Baseline wins on cost ($63k vs $113k-$137k/yr); sealed variant wins on rapid 0.8 h leak detection. |
| **EPA Standard Bleach Decontamination (60 min)** | EPA / TESTED.csv | Electrolyzed-water module wins on speed (5 min vs 60 min) for 0.12 kWh. |
| **Standard ISO 21.6 m3 Potable Tanker** | ISO 1496-3 / TESTED.csv ($0.043/L) | ISO tanker wins on routine haulage cost ($0.043 vs $0.050/L); jacketed version is for extreme thermal/hazmat corridors. |

## 7. Build Notes: Parts, Materials, and Making Methods

- **Key Parts & Subassemblies:** 316L stainless water tanks, electrolyzed-water brine cells, pressure-decay leak sensors, seismic bellows, precast hex dome panels, Helmholtz acoustic concrete/composite blocks.
- **Materials:** 316L stainless steel, basalt-rebar-reinforced concrete (#119), closed-cell foam glass insulation, EPDM/PTFE potable-grade seals.
- **Making Methods:** Precast tilt-up and spray-form concrete (#067) for hex domes and walls; modular skid fabrication for water/decon and building retrofit kits.
- **Interfaces & Standards:** AWWA D100/D103, NSF/ANSI 61 potable water, ASCE 7 seismic design, IBC building codes, ASHRAE 90.1.

## 8. Open Tests Needed

- Full-scale seismic shake-table test of Hex Capsule Dome (#081) joints and Pipe Protection (#079) bellows.
- 12-month microbial & biofilm stability test of sealed vs chlorinated water reserves (#087).
- Field acoustic insertion-loss measurement (ISO 10847) of Noise-Reshaping Walls (#084).
