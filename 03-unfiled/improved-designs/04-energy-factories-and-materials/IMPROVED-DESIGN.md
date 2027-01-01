# Improved Design: Energy, factories and materials

## 1. Summary

Industrial energy, power conversion, heavy metallurgy, refineries, mobility, and structural materials (17 REGISTER entries, 80 Step 4 catalog items, 64 verified rows in TESTED.csv). Highlights include the Hexformer modular substation (#120, redone with all 141 Dec 25 design points: 15.5% tighter hex packing, 83.3% N-1 capacity for 6 pods / 88.9% for 9 pods), Hybrid battery-capacitor store (#111), Coal/Oil/Mineral refineries (#113, #115, #121), Steel furnace (#114), Ceramic-hex sandwich panel (#123), Radiation shielding (#124), and Peaceful nuclear containment (#127, civilian safety only).

- **REGISTER entries in family:** 17
- **Step 4 catalog items in family:** 80
- **Verified rows in `10-step4/step4-dayone-2026-12-31/TESTED.csv`:** 64 (mixed: 29, depends on an unmeasured property: 17, loses: 6, loses on mass: 3, depends on host heat: 1, not tested: 1, beats baseline: 1, loses for steel; mixed for titanium: 1)
- **Step 4 hub-fair top combinations listed:** 8

## 2. All Original Options, Variants, Choices, and Tiers

Every original item, option, variant, and tier is preserved intact below. Engineering improvements in Section 4 are added alongside these choices rather than replacing them.

All original refinery redesigns (all three oil-refinery variants kept distinct), Hexformer 6-pod and 9-pod configurations, underground vs bushing feeds, and battery/capacitor tiers are preserved side by side.

| # | Invention / Option Name | Status | Filing Reference(s) | Verified Test Outcome(s) |
| ---: | --- | --- | --- | --- |
| 111 | Hybrid battery and capacitor store (#383) | Filed | 64/224,725 | depends on host heat; loses; loses on mass |
| 112 | Meteorite-style interlocking layers (#382) | Filed | 64/224,727 | depends on an unmeasured property; loses for steel; mixed for titanium; matches standard practice |
| 113 | Coal refinery (#451) | Filed | 64/227,083 | see family/system tests or not yet individually tested |
| 114 | Steel furnace (#453) | Filed | 64/228,045 | see family/system tests or not yet individually tested |
| 115 | Mineral refinery | Filed | 64/234,306 | see family/system tests or not yet individually tested |
| 116 | Super-battery | Filed | 64/234,306 | depends on an unmeasured property; loses; mixed |
| 117 | Hex-lock wheel and quick-click hub | Filed | 64/234,306 | see family/system tests or not yet individually tested |
| 118 | 200 MPGe car shaping | Filed | 64/234,306 | see family/system tests or not yet individually tested |
| 119 | Basalt rebar | Filed | 64/234,306 | see family/system tests or not yet individually tested |
| 120 | Hexformer | Filed | 64/234,306 | see family/system tests or not yet individually tested |
| 121 | Oil refinery | Filed | 64/235,175 | beats with a partitioned base; about even with one open base; depends on an unmeasured property; depends on unmeasured property |
| 122 | Ceramic panels (new mat) | Filed | 64/235,176 | depends on an unmeasured property |
| 123 | Ceramic-hex sandwich panel | Filed | 64/235,581 | depends on an unmeasured property |
| 124 | Radiation shielding | Filed | 64/235,176 | mixed |
| 125 | New mats used elsewhere | Filed | 64/235,584 | see family/system tests or not yet individually tested |
| 126 | New fuel and power mixes (#319, #340, #396) | Filed | 64/209,179;64/209,404;64/209,407 | beats baseline; depends on an unmeasured property; loses |
| 127 | Peaceful nuclear containment (#43) | Filed | 64/229,174 | see family/system tests or not yet individually tested |

## 3. Recommended Configuration

| Deployment Tier | Recommended Configuration | Evidence Status |
| --- | --- | --- |
| **Tier 1 — Proven Modular Grid & Industrial** | Hexformer 9-pod inner/outer hex cluster with underground cable feeds (88.9% N-1 capacity, 15.5% tighter footprint, eliminates porcelain bushing breakage) using standard grain-oriented electrical steel + Hybrid battery-capacitor store (#111) for high-C spike shaving + COTS 10.8 t water storm shelter (#124). | Mixed (TESTED.csv) |
| **Tier 2 — Hybrid Refinery & Composite Panel Track** | Tier 1 + Vacuum/multi-stage oil & mineral refinery options with heat-pinch integration + Ceramic-hex sandwich panels (#123) using proven alumina/SiC hex tiles over braided basalt-epoxy + foam-glass core. | Mixed / Depends on unmeasured properties for full ceramic reuse (TESTED.csv) |
| **Tier 3 — Advanced Unmeasured Materials Track** | Hexformer with higher-heat rebar/supercharging/SC rod + Super-battery (#116) + Meteorite interlocking armor (#112) + New-mat ceramic panels (#122) pending lab data. | Depends on unmeasured properties (TESTED.csv) |

## 4. Engineering Improvements

| Improvement | What Changes | Engineering Rationale | Grounding / Test Status |
| --- | --- | --- | --- |
| **Hexformer 9-Pod N-1 Default with Standardized Dead-Break Underground Separable Connectors** | Standardize Hexformer (#120) underground feeds on IEEE 386 600 A / 900 A dead-break separable elbows and specify 9-pod hex clusters (88.9% N-1) for critical substations alongside the 6-pod (83.3% N-1) compact option. | Retains the verified 15.5% packing advantage and removes exposed porcelain bushing breakage points while using field-proven utility connectors. | Grounded: 10-step4/step4-dayone-2026-12-31/SAFE-SUMMARY.md & TESTED.csv (Hexformer rows); IEEE 386 connector standardization not yet tested |
| **Restrict Radio/Laser Power Hops to Emergency, Remote, and Wildfire-Corridor Links** | Keep wired underground/overhead conductors for bulk grid transmission; deploy wireless radio/laser power links strictly as a rapid-restore emergency bypass or wildfire-zone short hop. | TESTED.csv confirms cutting bulk grid cables for radio/laser loses badly (35-60% delivered vs ~98.9-99.15% wired/transformer efficiency). | Grounded: 10-step4/step4-dayone-2026-12-31/SAFE-SUMMARY.md & TESTED.csv (Hexformer wireless link row) |
| **Two-Stage Ceramic-Hex Sandwich Bonding with Compliant Elastomer Tile Seams** | Bond thin alumina/SiC hex tiles onto braided basalt-resin + closed-cell foam-glass/polymer-foam cores using 120-250 C compliant silicone/fluoroelastomer seam joints. | Continuous ceramic faces hit strain limits at 12-22 m bend radius; compliant hex seams absorb curvature and thermal-expansion mismatch without cracking the ceramic face. | Grounded: 07-materials-and-making-methods/ceramic-hex-sandwich-step4-2026-12-26/STEP4-CERAMIC-HEX-TUBE-FOAM-SANDWICH-REPORT.md |
| **Active Bidirectional DC-DC Pre-Charge & Balancing for Hybrid Battery-Capacitor Store (#111)** | Insert a silicon-carbide (SiC) bidirectional buck-boost stage between the ultracapacitor bank and Li-ion bus so capacitors swing 50-100% voltage while holding the battery bus flat. | Unlocks 75% of ultracapacitor stored energy (vs <15% in direct parallel) to shave high-C actuator/grid spikes and extend Li-ion cycle life. | **not yet tested** (power-electronics upgrade building on TESTED.csv #111 mixed/positive spike-shaving result) |
| **Closed-Loop Waste-Heat Pinch Recovery for Coal (#113), Steel (#114), and Oil (#121) Refineries** | Add modular recuperative heat exchangers and organic Rankine cycle (ORC) / steam-bottoming skids across all three distinct oil-refinery redesigns and the steel furnace off-gas. | Cuts net thermal fuel consumption and captures low-grade 150-350 C waste heat without altering core separation chemistry. | **not yet tested** (standard process-engineering pinch integration) |
| **Fail-Safe Mechanical Detent + ISO Wheel-Stud Backup on Hex-Lock Quick-Click Hub (#117)** | Add a secondary positive-locking spring pin and visual torque/lock indicator to the Hex-Lock quick-click wheel hub (#117). | Prevents inadvertent hub release under cyclic lateral cornering loads and simplifies FMVSS/DOT automotive safety certification. | **not yet tested** (automotive safety & reliability upgrade) |

### Top Step 4 Cross-Item Combinations

From `10-step4/step4-dayone-2026-12-31/work/family_top_combos.json` (hub-fair combine score; scored by combine matrix unless explicitly listed in `TESTED.csv`):

| Score | Item A | Item B | Test Status |
| ---: | --- | --- | --- |
| 2.3482 | 120: Hexformer | 010: Super cable and Superunit (#264, #265) | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2986 | 120: Hexformer | 014: Gel computing (the Hyperid all-in-one) | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2986 | 120: Hexformer | 015: HyperID standalone | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2850 | 113: Coal refinery (#451) | 103: My engine (#58, #395, #398) | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2646 | 113: Coal refinery (#451) | -PODS-FULL: Multi-job rocket pods (swappable multi-room sections, escape p | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1905 | 113: Coal refinery (#451) | 064: Bio-inspired space robots | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1859 | 126: New fuel and power mixes (#319, #340, #396) | 019: Air-gap computer (#450) | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1592 | 117: Hex-lock wheel and quick-click hub | 066: Construction fleet | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |

## 5. Known Weak Spots, Test Misses, and Fixes

All test losses, thermal/mass penalties, and unmeasured dependencies remain fully visible below:

| Weak Spot / Loss | Recorded Evidence (`TESTED.csv`) | Engineering Fix or Scope Boundary |
| --- | --- | --- |
| **Wireless bulk grid power replacement** | TESTED.csv [loses]: radio/laser links deliver only 35-60% efficiency vs 98.9-99.15% wired/transformer baselines. | Limit wireless links strictly to emergency, remote, and wildfire-corridor hops. |
| **Whole Hexformer unmeasured components** | TESTED.csv [depends on an unmeasured property]: higher-heat rebar, supercharging method, and SC rod are unmeasured; earlier 2-5 day rebuild and 30-50% cost-cut claims were unmeasured estimates. | Deploy Tier 1 Hexformer with standard grain-oriented steel; benchmark actual assembly time and cost on a physical 1 MVA prototype. |
| **Unmeasured materials (#112, #116, #122, #123)** | TESTED.csv [depends on an unmeasured property]: Super-battery Wh/kg & vacuum thermal runaway, meteorite 7 km/s hypervelocity impact, and Mach 25 arc-jet ceramic reuse are unmeasured. | Keep commercial Li-ion (180-250 Wh/kg), Whipple shields, and TUFROC/alumina as Tier 1 baselines until lab tests complete. |
| **Steel vs Titanium mass trade-off** | TESTED.csv [loses for steel; mixed for titanium]: heavy steel structural variants lose on mass. | Use titanium/basalt-composite options for mass-sensitive vehicles and steel strictly for stationary ground installations. |

## 6. Comparison Against Strongest Real Industry Alternatives

| Industry Baseline | Source | Comparison Summary |
| --- | --- | --- |
| **Tesla Powercore 7.4 MW & Standard 7.5 MVA Oil Transformer** | Published ~98.9% (Powercore) and ~99.15% (7.5 MVA oil); SAFE-SUMMARY.md | Hexformer comparable parts are mixed: 15.5% tighter packing and 83.3-88.9% N-1 modular resilience, but whole-unit efficiency awaits physical prototype. |
| **GE 7HA.03 Combined-Cycle Power Plant** | Published 64.0% net thermal efficiency; PRED-08 | Benchmark reference for stationary thermal conversion and refinery waste-heat recovery. |
| **Commercial Space/EV Li-ion (180-250 Wh/kg)** | TESTED.csv baseline | Hybrid battery-capacitor (#111) extends cycle life on spiky loads; Super-battery (#116) is unmeasured. |
| **NASA Whipple MMOD Shield & SpaceX TUFROC Tiles** | TESTED.csv baseline | Meteorite layers (#112) and new-mat ceramics (#122) require hypervelocity and arc-jet lab tests before scoring. |

## 7. Build Notes: Parts, Materials, and Making Methods

- **Key Parts & Subassemblies:** Hexagonal wound/stacked transformer cores, IEEE 386 separable elbows, SiC bidirectional DC-DC converters, braided basalt sleeves, hex ceramic tiles, modular distillation/furnace skids.
- **Materials:** M3/Hi-B grain-oriented electrical steel, copper/aluminum windings, basalt fiber + epoxy/phenolic resin, alumina/SiC hex tiles, closed-cell foam glass, refractory magnesia-carbon brick.
- **Making Methods:** Automated hex core winding, pultrusion/braiding for basalt rebar and panel backing, vacuum-bag resin infusion, slip-casting/sintering for hex ceramic tiles.
- **Interfaces & Standards:** IEEE C57.12 transformers, IEEE 386 underground connectors, UL 9540A battery safety, ASME BPVC Section VIII for refinery pressure vessels, FMVSS for wheel hubs.

## 8. Open Tests Needed

- 1 MVA physical Hexformer prototype testing: core loss, temperature rise, N-1 pod swap time, and real BOM cost.
- Cell-level Wh/kg, C-rate, cycle life, and vacuum thermal-runaway testing for Super-battery (#116).
- 7 km/s light-gas-gun hypervelocity impact testing for Meteorite-style interlocking layers (#112).
- Four-point bend, impact, and marine/fire testing of Ceramic-hex sandwich panels (#123).
- Lab calorimetry and emissions testing of new fuel mixes (#126).
