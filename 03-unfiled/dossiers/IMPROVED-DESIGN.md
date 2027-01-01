# Improved Design: Unfiled Dossiers Synthesis (#087, #104, #110, #185)

## 1. Summary

Dedicated engineering synthesis for the four standalone unfiled dossiers in 03-unfiled/dossiers/: Hazmat handling set & earthquake water reserve (#087), Ground versions of the rocket engine (#104), Moon & Mars mission plans (#110), and Interactive 3D periodic table (#185). Each dossier's original options and tiers are preserved while adding grounded upgrades and explicit test gaps.

## 2. All Original Options, Variants, Choices, and Tiers

Every original item, option, variant, and tier is preserved intact below. Engineering improvements in Section 4 are added alongside these choices rather than replacing them.

| Item / Dossier | Scope / Variant | Status | Evidence / Test Status |
| --- | --- | --- | --- |
| 087-hazmat-handling-set-and-earthquake-water-reserve.md | Vented/chlorinated tank ($63k/yr), sealed vacuum/desalination multi-section tank ($113k-$137k/yr), jacketed tanker ($0.050/L), enzyme & electrolyzed-water decon skids | Unfiled | Mixed / Depends on unmeasured property (TESTED.csv) |
| 104-ground-versions-of-the-rocket-engine.md | Stationary power/peaker and industrial high-pressure combustion variants derived from #103 rocket engine architecture | Unfiled | Loses/mixed vs GE 7HA.03 combined-cycle efficiency unless paired with waste-heat bottoming |
| 110-moon-and-mars-mission-plans.md | Reusable Version A/B + Catcher V2 + Drop-pod heavy cargo + ISRU Pykrete-X & Wellspring surface base phasing | Unfiled | Wins on payload in Version A/B (conditional on seals; drop-pod wins outright; TESTED.csv) |
| 185-interactive-3d-periodic-table.md | Interactive 3D web/VR/holo periodic table and property explorer | Unfiled | About even (TESTED.csv) |

## 3. Recommended Configuration

| Deployment Tier | Recommended Configuration | Evidence Status |
| --- | --- | --- |
| **Dossier #087 (Water & Decon)** | Chlorinated 316L stainless Tier 1 ($63k/yr) + Electrolyzed-water 5-min decon skid (0.12 kWh, 4-log kill); keep sealed vacuum tank ($113k-$137k/yr) as CBRN Tier 2. | Grounded in TESTED.csv |
| **Dossier #104 (Ground Engine)** | Restrict rocket-derived combustor to rapid-start emergency peaker or industrial process-heat skid with heat-recovery steam/ORC bottoming rather than baseload power. | Not yet tested |
| **Dossier #110 (Moon/Mars Plans)** | Trip 1: Version A/B with 10.8 t water storm shelter + Catcher V2 + Space Spider; Trip 2+: Leg-free Catcher V2 landings (+27 t saved over 10 flights) + ISRU Pykrete-X shells. | Grounded in TESTED.csv |
| **Dossier #185 (3D Periodic Table)** | WebGPU browser app connected to NIST/Materials Project APIs with optional volumetric export. | Not yet tested |

## 4. Engineering Improvements

| Improvement | What Changes | Engineering Rationale | Grounding / Test Status |
| --- | --- | --- | --- |
| **Dossier #087: Electrolyzed-Water Tier 1 + Dual-Cost Tank Architecture** | Promote the 5-min / 0.12 kWh electrolyzed-water skid to primary decon and offer both $63k/yr chlorinated and $113k-$137k/yr sealed-vacuum tanks. | Resolves the 2x cost penalty and 5x slower E. coli die-off of sealed-only reserves while keeping rapid 0.8 h leak detection as a selectable tier. | Grounded: 10-step4/step4-dayone-2026-12-31/TESTED.csv (Water reserve & decon rows) |
| **Dossier #104: Industrial Peaker + Recuperated Bottoming Cycle Framing** | Pair ground-adapted high-pressure combustors (#104) with a recuperative heat exchanger / steam bottoming turbine and acoustic muffler housing, targeting <60 s black-start peaker duty. | Bare rocket engines optimize thrust-to-weight rather than 64% baseload thermal efficiency (GE 7HA.03); recuperated peaker duty matches their strength. | **not yet tested** (thermodynamic cycle matching vs PRED-08 GE 7HA.03 baseline) |
| **Dossier #110: Explicit Trip-1 vs Trip-2+ Phasing with ISRU Ice Gate** | Codify Trip 1 (10.8 t storm shelter + Catcher V2 + Space Spider) and Trip 2+ (leg-free Catcher V2 + Wellspring ISRU Pykrete-X) while banning Earth-launched full ice shields and 300-bar gas fuel pods. | Locks in the verified +6.6 to +26.8 t payload gains and eliminates the -77.1 t Earth-ice and -158.4 t gas-pod failure modes. | Grounded: 10-step4/step4-dayone-2026-12-31/TESTED.csv (Whole Ship & Catcher V2 rows) |
| **Dossier #185: Open Engineering Property-Filter API Layer** | Add filterable thermal, cryogenic, and alloy-selection overlays backed by NIST and Materials Project open data. | Makes #185 directly useful for materials screening across the rest of the repository. | **not yet tested** (software engineering & open-data upgrade) |

## 5. Known Weak Spots, Test Misses, and Fixes

All test losses, thermal/mass penalties, and unmeasured dependencies remain fully visible below:

| Weak Spot / Loss | Recorded Evidence (`TESTED.csv`) | Engineering Fix or Scope Boundary |
| --- | --- | --- |
| **Dossier #087 sealed tank cost & E. coli die-off** | TESTED.csv [mixed]: $113k-$137k/yr vs $63k/yr; ~5x slower E. coli die-off. | Dual-tier offering (chlorinated Tier 1 + sealed Tier 2). |
| **Dossier #104 baseload efficiency vs combined-cycle turbines** | PRED-08: GE 7HA.03 reaches 64.0% net efficiency. | Scope #104 to rapid-start emergency peaker / high-flux industrial heat. |
| **Dossier #110 reentry seal dependency** | TESTED.csv: reusable wins depend on skirt/ring Mach 25 seals. | Arc-jet plasma seal test required before crewed flight. |

## 6. Comparison Against Strongest Real Industry Alternatives

| Industry Baseline | Source | Comparison Summary |
| --- | --- | --- |
| **AWWA Vented Steel Tank & EPA Bleach** | TESTED.csv | Electrolyzed water beats bleach on time (5 vs 60 min); vented steel beats sealed tank on annual opex. |
| **GE 7HA.03 Combined-Cycle Gas Turbine** | PRED-08 (64.0% net efficiency) | Beats bare rocket-derived ground engines on baseload efficiency. |
| **SpaceX Starship Block 3 + NASA DRA 5.0** | PRED-04 & TESTED.csv | Mission plan #110 beats Starship baseline on payload when paired with Catcher V2 and ISRU ice. |

## 7. Build Notes: Parts, Materials, and Making Methods

- **Key Parts & Subassemblies:** 316L tanks & electrolyzed-water cells (#087); recuperated combustor skids (#104); Catcher V2, pods, & Space Spider (#110); WebGPU app (#185).
- **Materials:** 316L stainless, Inconel 718/GRCop-42, 304L cryo steel, Nextel/SiC seals.
- **Making Methods:** Skid fabrication, LPBF combustor printing, automated tank welding, standard web CI/CD.
- **Interfaces & Standards:** NSF/ANSI 61, ASME BPVC, NASA-STD-5001B, WebGPU/glTF 2.0.

## 8. Open Tests Needed

- 12-month water-reserve microbial trial (#087).
- Sub-scale recuperated ground-combustor efficiency & NOx emissions test (#104).
- Mach 25 arc-jet seal test & regolith auger pull-out test (#110).
