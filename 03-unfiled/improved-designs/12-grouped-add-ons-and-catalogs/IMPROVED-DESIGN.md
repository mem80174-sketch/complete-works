# Improved Design: Grouped add-ons and catalogs

## 1. Summary

Cross-cutting feature catalogs, modular add-on libraries, and mechanical/electrical/building utility collections (5 REGISTER entries representing 901 Step 4 catalog items, 1 family-level verified row in TESTED.csv). Covers Ten small improvements (#141), Device add-on catalog (#142, ~260 features), Building & vehicle add-on catalog (#143), Short idea lists (#144), and Old-TV mechanisms & cross-cutting ideas (#145). TESTED.csv notes these catalogs are broad feature collections whose individual mechanical, cooling, and power items must be selected and qualified per host product.

- **REGISTER entries in family:** 5
- **Step 4 catalog items in family:** 901
- **Verified rows in `10-step4/step4-dayone-2026-12-31/TESTED.csv`:** 1 (mixed: 1)
- **Step 4 hub-fair top combinations listed:** 8

## 2. All Original Options, Variants, Choices, and Tiers

Every original item, option, variant, and tier is preserved intact below. Engineering improvements in Section 4 are added alongside these choices rather than replacing them.

All 901 cataloged add-on items across #141-#145 remain preserved in the Step 4 catalog (10-step4/step4-dayone-2026-12-31/work/step4_catalog.json) and are organized below into plug-and-play option tiers.

| # | Invention / Option Name | Status | Filing Reference(s) | Verified Test Outcome(s) |
| ---: | --- | --- | --- | --- |
| 141 | Ten small improvements (#402, #358 to #362) | Filed | 64/209,213 | see family/system tests or not yet individually tested |
| 142 | Device add-on catalog (#6 to #267 features, #444, #446) | Filed | 64/209,401;64/209,407;64/224,716 | mixed |
| 143 | Building and vehicle add-on catalog (#445) | Filed | 64/209,404;64/224,716 | see family/system tests or not yet individually tested |
| 144 | Short idea lists (#447 and the companion list) | Filed | 64/209,409;64/209,410;64/224,716 | see family/system tests or not yet individually tested |
| 145 | Old-TV mechanisms (#300) and other cross-cutting ideas (#330, #333, #336, #337, #339, #342, #344 to #349, #353, #355) | Filed | 64/209,401;64/209,404;64/209,407 | see family/system tests or not yet individually tested |

## 3. Recommended Configuration

| Deployment Tier | Recommended Configuration | Evidence Status |
| --- | --- | --- |
| **Tier 1 — Immediate COTS-Compatible Accessory Pack** | Mechanical quick-latches, cable/hose routing clips, vibration dampers, dust seals, and modular service panels from #141/#142/#143 ready for immediate CAD/BOM inclusion. | Mixed / Standard mechanical practice (TESTED.csv) |
| **Tier 2 — Subsystem Integration Add-Ons** | Thermal-routing baffles, sensor-mount brackets, and modular power-tap blocks paired with Devices/Computing, Buildings, and Space Pods (Step 4 top combos: #142/#143 + Multi-job pods & Syldrun, scores 2.186-2.190). | Combine-scored; subsystem bench test required |
| **Tier 3 — Cross-Cutting Legacy Mechanism Adaptations** | Old-TV electromagnetic/deflection and optical-steering mechanisms (#145) adapted for low-cost industrial actuators and educational kits. | Not yet tested |

## 4. Engineering Improvements

| Improvement | What Changes | Engineering Rationale | Grounding / Test Status |
| --- | --- | --- | --- |
| **Structured Feature Taxonomy & Compatibility Matrix Across All 901 Catalog Items** | Group the 901 catalog add-ons (#141-#145) by host domain (compute rack, vehicle, building, space pod), mounting interface, power draw, and TRL (1-9) without deleting any entry. | TESTED.csv notes #142 is a broad 260-feature grab-bag; a structured compatibility matrix lets engineers pick drop-in accessories in minutes instead of sifting raw lists. | Grounded: 10-step4/step4-dayone-2026-12-31/TESTED.csv (Device add-on catalog row) |
| **Standardized Metric Fastener & DIN-Rail / OCP-Clip Mounting Across Add-Ons** | Normalize mechanical mounting on #142 and #143 accessories to M4/M6 metric fasteners, 35 mm DIN rail, and tool-less OCP rack clips. | Cuts unique fastener SKU count by >60% and lowers BOM and field-service costs. | **not yet tested** (DFM / part-count reduction upgrade) |
| **UL 94 V-0 Flame-Retardant Polymer & RoHS/REACH Material Compliance Default** | Specify UL 94 V-0 polycarbonate/nylon-GF30 and RoHS-compliant anodized aluminum for all enclosure and bracket add-ons in #141-#145. | Removes regulatory blockers for commercial data-center, automotive, and residential building deployment. | **not yet tested** (standards & safety compliance upgrade (UL 94 V-0, RoHS)) |
| **Modular Interface Adapters Linking #142/#143 Add-Ons to Hexformer (#120) & Multi-Job Pods (#107)** | Define standardized mechanical/power adapter plates connecting catalog add-ons to Step 4's top-scoring partner systems (Multi-job pods, Syldrun control layer, Hexformer). | Captures the highest Step 4 combine scores (2.179-2.190) without custom one-off brackets. | **not yet tested** (Step 4 top-combo integration (#142/#143 + -PODS-FULL / HSYLCTL1 / #120)) |

### Top Step 4 Cross-Item Combinations

From `10-step4/step4-dayone-2026-12-31/work/family_top_combos.json` (hub-fair combine score; scored by combine matrix unless explicitly listed in `TESTED.csv`):

| Score | Item A | Item B | Test Status |
| ---: | --- | --- | --- |
| 2.1895 | 142: Device add-on catalog (#6 to #267 features, #444, #446) | -PODS-FULL: Multi-job rocket pods (swappable multi-room sections, escape p | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1883 | 143: Building and vehicle add-on catalog (#445) | -PODS-FULL: Multi-job rocket pods (swappable multi-room sections, escape p | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1861 | 142: Device add-on catalog (#6 to #267 features, #444, #446) | HSYLCTL1: the Syldrun control layer running inside the hardware and other invent | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1793 | 142: Device add-on catalog (#6 to #267 features, #444, #446) | 120: Hexformer | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1773 | 143: Building and vehicle add-on catalog (#445) | 064: Bio-inspired space robots | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1136 | 144: Short idea lists (#447 and the companion list) | 042: Levitation core | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1111 | 144: Short idea lists (#447 and the companion list) | HSYLCTL1: the Syldrun control layer running inside the hardware and other invent | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.0890 | 144: Short idea lists (#447 and the companion list) | 130: Robot medical scans | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |

## 5. Known Weak Spots, Test Misses, and Fixes

All test losses, thermal/mass penalties, and unmeasured dependencies remain fully visible below:

| Weak Spot / Loss | Recorded Evidence (`TESTED.csv`) | Engineering Fix or Scope Boundary |
| --- | --- | --- |
| **Unvalidated individual features in broad grab-bag catalogs** | TESTED.csv [mixed]: 260+ features cannot be scored as a single monolithic product. | Qualify and benchmark top high-value accessories individually on their target host systems. |
| **SKU proliferation risk** | 901 distinct catalog items can inflate tooling and inventory cost if built simultaneously. | Phase production by Tier 1/2/3 demand using standardized fasteners and shared extrusions. |

## 6. Comparison Against Strongest Real Industry Alternatives

| Industry Baseline | Source | Comparison Summary |
| --- | --- | --- |
| **Standard Commercial Server/Device Accessory Catalogs (Rittal, Panduit, McMaster-Carr)** | TESTED.csv baseline | Commercial catalogs win on off-the-shelf availability; #141-#145 add custom integration hooks for this repository's pods, racks, and buildings. |

## 7. Build Notes: Parts, Materials, and Making Methods

- **Key Parts & Subassemblies:** Tool-less rack clips, DIN-rail power/sensor blocks, thermal baffles, elastomeric mounts, electromagnetic deflection/steering coils (#145).
- **Materials:** UL 94 V-0 PC/ABS, PA66-GF30, 6061-T6 anodized aluminum, 304 stainless fasteners, EPDM/silicone gaskets.
- **Making Methods:** Multi-cavity injection molding, sheet-metal turret punching/bending, aluminum extrusion, SLS/MJF nylon 3D printing for low-volume variants.
- **Interfaces & Standards:** EIA-310 / OCP ORv3 rack geometry, IEC 60715 DIN rail, UL 94 V-0, RoHS 3 / REACH.

## 8. Open Tests Needed

- Pull-force, thermal-cycling, and vibration qualification (ISTA 3A / MIL-STD-810H) for top 20 Tier 1 mechanical/cooling add-ons.
- EMC/EMI shielding verification for rack-mounted #142 accessory panels.
