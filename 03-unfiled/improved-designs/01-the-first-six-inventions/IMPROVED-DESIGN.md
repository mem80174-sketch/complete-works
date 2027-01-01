# Improved Design: The first six inventions

## 1. Summary

Core orbital and surface infrastructure foundation covering orbital tug/habitat docking (Starhitch and Lifehaven #068), Pykrete-X ice radiation shielding (#069), lightweight multi-layer structural hull (#070), water/ISRU extraction (Wellspring #071), space solar arrays (Sunreach #072), and rapid in-situ fabrication (Swiftforge #073). Across 12 verified rows in TESTED.csv, the architecture is competitive when deployed with in-situ lunar/Mars ice rather than Earth-launched shielding water.

- **REGISTER entries in family:** 6
- **Step 4 catalog items in family:** 28
- **Verified rows in `10-step4/step4-dayone-2026-12-31/TESTED.csv`:** 12 (mixed: 7, about even: 2, loses: 2, depends on an unmeasured property: 1)
- **Step 4 hub-fair top combinations listed:** 8

## 2. All Original Options, Variants, Choices, and Tiers

Every original item, option, variant, and tier is preserved intact below. Engineering improvements in Section 4 are added alongside these choices rather than replacing them.

Original deployment tiers preserved: (1) Single-launch Earth-supplied minimal habitat; (2) Orbital depot + tug modular assembly; (3) Full lunar/Mars ISRU-shielded surface base using local water ice.

| # | Invention / Option Name | Status | Filing Reference(s) | Verified Test Outcome(s) |
| ---: | --- | --- | --- | --- |
| 68 | Starhitch and Lifehaven (#1) | Filed | 64/204,907;64/209,196;64/225,569 | mixed |
| 69 | Pykrete-X ice module (#2) | Filed | 64/204,951;64/209,196;64/225,569 | mixed |
| 70 | Lightweight hull (#2) | Filed | 64/204,976;64/209,196;64/225,569 | depends on an unmeasured property |
| 71 | Wellspring (#3) | Filed | 64/204,991;64/209,196;64/225,569 | loses; mixed |
| 72 | Sunreach (#4) | Filed | 64/205,008;64/209,196;64/225,569 | about even |
| 73 | Swiftforge (#5) | Filed | 64/205,021;64/209,196;64/225,569 | about even |

## 3. Recommended Configuration

| Deployment Tier | Recommended Configuration | Evidence Status |
| --- | --- | --- |
| **Tier 1 — Proven / Near-Term** | Starhitch docking interface + commercial GaAs/Si Sunreach wing (~100-150 W/kg) + 10.8 t potable-water storm shelter inside 304L/Al-Li hull. | Mixed / About even (TESTED.csv) |
| **Tier 2 — Hybrid ISRU Surface Base** | Tier 1 + Wellspring Rodwell/Sabatier ISRU water extractor feeding local ice into Pykrete-X shell molds + Swiftforge modular sintering. | Mixed; wins on Mars mass vs Earth-launched ice (TESTED.csv) |
| **Tier 3 — Full Research Architecture** | Tier 2 + Lightweight hull (#070) after cryogenic-to-reentry yield/weld qualification + exotic concentrator Sunreach optics. | Depends on unmeasured properties / not yet tested |

## 4. Engineering Improvements

| Improvement | What Changes | Engineering Rationale | Grounding / Test Status |
| --- | --- | --- | --- |
| **ISRU-Only Pykrete-X Shell + 10.8 t Earth-Launch Water Storm Shelter** | Decouple transit radiation protection (10.8 t potable-water storm shelter) from full-habitat 20 g/cm2 Pykrete-X shells built exclusively from lunar/Mars ISRU ice. | Launching an 85 t Earth-water Pykrete-X shield cuts Mars cargo by 77.1 t (losing severely); ISRU ice eliminates the launch penalty while keeping full surface GCR/SPE protection. | Grounded: 10-step4/step4-dayone-2026-12-31/TESTED.csv (Pykrete-X & Whole Ship rows); NASA DRA 5.0 20 g/cm2 storm shelter baseline |
| **IDSS-Compliant Starhitch Mechanical-Thermal-Power Docking Ring** | Standardize Starhitch (#068) capture petals and utility umbilicals to the International Docking System Standard (IDSS Rev D) with a quick-disconnect fluid/power collar. | Enables interoperability with commercial orbital vehicles and depots without custom adapter mass. | **not yet tested** (engineering standards upgrade (IDSS Rev D interface compatibility)) |
| **Sublimation-Barrier Multi-Layer Insulation (MLI) Jacket for Pykrete-X** | Add an aluminized polyimide/Mylar vapor-barrier bladder and low-emissivity outer foil over Pykrete-X ice panels. | Prevents vacuum sublimation of exposed ice in lunar sunlit cycles (~390 K surface) while keeping mass below 1.2 kg/m2. | **not yet tested** (thermal-vacuum durability upgrade) |
| **Wellspring Modular Heat-Recovery Loop Coupled to Swiftforge Sintering** | Route waste heat from Swiftforge (#073) kilns/electronics into Wellspring (#071) Rodwell ice-melting coils via a closed propylene-glycol/CO2 loop. | Cuts Wellspring's ~150 kW peak thermal draw during simultaneous fabrication and water extraction. | **not yet tested** (Step 4 thermal-coupling upgrade) |
| **Standardized COTS GaAs/Si Sunreach Blankets Before Exotic Optics** | Deploy flight-qualified roll-out thin-film GaAs/Si blankets on Sunreach (#072) booms as Option A, reserving concentrator mirrors as Option B. | TESTED.csv confirms commercial cells already match Redwire iROSA (~100-150 W/kg) with lower pointing sensitivity and zero unmeasured optical coating risk. | Grounded: 10-step4/step4-dayone-2026-12-31/TESTED.csv (Sunreach row vs Redwire iROSA) |
| **Closed-Cell Foam-Glass Core Option for Lightweight Hull (#070) Bulkheads** | Offer closed-cell foam-glass interior bulkhead inserts as an optional fireproof/buoyancy-rated partition inside the lightweight hull. | Non-combustible cullet-based core provides thermal/acoustic isolation where compressive loads are below 0.9 MPa. | Grounded: 07-materials-and-making-methods/ceramic-hex-sandwich-step4-2026-12-26/STEP4-CERAMIC-HEX-TUBE-FOAM-SANDWICH-REPORT.md |

### Top Step 4 Cross-Item Combinations

From `10-step4/step4-dayone-2026-12-31/work/family_top_combos.json` (hub-fair combine score; scored by combine matrix unless explicitly listed in `TESTED.csv`):

| Score | Item A | Item B | Test Status |
| ---: | --- | --- | --- |
| 2.2684 | 068: Starhitch and Lifehaven (#1) | -PODS-FULL: Multi-job rocket pods (swappable multi-room sections, escape p | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1590 | 071: Wellspring (#3) | 120: Hexformer | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1211 | 073: Swiftforge (#5) | HSYLCTL1: the Syldrun control layer running inside the hardware and other invent | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1201 | 071: Wellspring (#3) | -PODS-FULL: Multi-job rocket pods (swappable multi-room sections, escape p | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.0978 | 071: Wellspring (#3) | HSYLCTL1: the Syldrun control layer running inside the hardware and other invent | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.0864 | 069: Pykrete-X ice module (#2) | 064: Bio-inspired space robots | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.0751 | 073: Swiftforge (#5) | -PODS-FULL: Multi-job rocket pods (swappable multi-room sections, escape p | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.0676 | 069: Pykrete-X ice module (#2) | -PODS-FULL: Multi-job rocket pods (swappable multi-room sections, escape p | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |

## 5. Known Weak Spots, Test Misses, and Fixes

All test losses, thermal/mass penalties, and unmeasured dependencies remain fully visible below:

| Weak Spot / Loss | Recorded Evidence (`TESTED.csv`) | Engineering Fix or Scope Boundary |
| --- | --- | --- |
| **Earth-launched Pykrete-X mass penalty** | TESTED.csv [loses]: launching full 20 g/cm2 Pykrete-X shield from Earth drops Mars cargo to 77.4 t (-77.1 t vs Starship baseline). | Use 10.8 t water storm shelter for transit; cast Pykrete-X shells strictly from lunar/Mars ISRU ice (#069 + #071). |
| **Starhitch single-flight simplicity gap** | TESTED.csv [mixed]: orbital tug/depot adds docking ops and loses to direct Starship on single-launch simplicity. | Reserve Starhitch for multi-flight sustained depot and cislunar cargo cycling where tug reuse amortizes dry mass. |
| **Lightweight hull unmeasured material limits** | TESTED.csv [depends on an unmeasured property]: 90 K to 1,400 K yield strength, weldability, and fatigue are unmeasured. | Keep 304L stainless steel and Al-Li 2195 as Tier 1 baseline options until coupon cryo/hot tensile testing completes. |

## 6. Comparison Against Strongest Real Industry Alternatives

| Industry Baseline | Source | Comparison Summary |
| --- | --- | --- |
| **SpaceX Starship Block 3 + Orbital Depot** | SpaceX published specs; PREDICTIONS-COMPARE.csv PRED-04 (100 t LEO reusable) | Direct Starship wins on single-flight simplicity; Starhitch + Wellspring + ISRU Pykrete-X targets multi-flight modular surface infrastructure. |
| **NASA Lunar Gateway & DRA 5.0 Storm Shelter** | NASA Mars DRA 5.0 (10.8 t water jacket, ~150 kW ISRU) | Wellspring matches ~150 kW DRA 5.0 power budget; 10.8 t storm shelter matches DRA 5.0 transit shielding mass. |
| **Redwire iROSA & Starlink Solar Wings** | Redwire iROSA published 100 W/kg; TESTED.csv | Sunreach is about even (~100-150 W/kg) using commercial GaAs/Si blankets. |

## 7. Build Notes: Parts, Materials, and Making Methods

- **Key Parts & Subassemblies:** IDSS docking rings, roll-out carbon-composite solar booms, Rodwell downhole heat exchangers, Sabatier catalytic reactors, inflatable/rigid ice-formwork molds, and modular sintering heads.
- **Materials:** Cold-worked 304L stainless steel, Al-Li 2195, water-ice + cellulose/basalt-fiber pykrete composite (14% fiber mass fraction), GaAs/Si thin-film PV, aluminized polyimide MLI.
- **Making Methods:** Friction-stir and laser welding for pressure vessels; slip-form/spray casting for Pykrete-X shells; microwave/solar regolith sintering for Swiftforge.
- **Interfaces & Standards:** IDSS Rev D docking, CCSDS telemetry, NASA-STD-3001 radiation/life-support limits, MIL-STD-1540 structural safety factors.

## 8. Open Tests Needed

- Cryogenic (90 K) to elevated-temperature (1,400 K) tensile, fatigue, and weld-coupon tests for Lightweight hull (#070).
- Vacuum sublimation rate and micrometeoroid impact testing of MLI-wrapped Pykrete-X panels.
- Autonomous Rodwell ice-extraction efficiency test in simulated lunar/Martian regolith overburden.
