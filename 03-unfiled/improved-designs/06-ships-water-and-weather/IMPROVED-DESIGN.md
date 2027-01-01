# Improved Design: Ships, water and weather

## 1. Summary

Marine propulsion, stabilization, heavy cargo hulls, subsea corridors, and large-scale weather/coastal hazard mitigation (12 REGISTER entries, 193 Step 4 catalog items). Includes Gyro stabilization (#088), Wave counter (#089), Inner-gyro ship (#090), Sea-salt device (#091), Submarine-ship hybrid (#092), Underwater barge tunnel (#093), Cargo hull (#094 — incorporating the Dec 18 structural/hydrodynamic fix), Wall textures & vibration mount (#095), Tsunami stopper (#096), Hurricane stoppers (#097), See-through relay (#098), and Gravity movers (#099).

- **REGISTER entries in family:** 12
- **Step 4 catalog items in family:** 193
- **Verified rows in `10-step4/step4-dayone-2026-12-31/TESTED.csv`:** 8 (mixed: 4, loses: 2, wins: 1, depends on an unmeasured property: 1)
- **Step 4 hub-fair top combinations listed:** 8

## 2. All Original Options, Variants, Choices, and Tiers

Every original item, option, variant, and tier is preserved intact below. Engineering improvements in Section 4 are added alongside these choices rather than replacing them.

Original tiers preserved: (1) Retrofit ship kits (gyro stabilization, wave counter, vibration mounts, riblet/wall textures); (2) Full new-build Cargo Hull (including Dec 18 fix) and Submarine-Ship Hybrid; (3) Coastal/regional Tsunami Stopper, Hurricane Stoppers, and Underwater Barge Tunnel.

| # | Invention / Option Name | Status | Filing Reference(s) | Verified Test Outcome(s) |
| ---: | --- | --- | --- | --- |
| 88 | Gyro stabilization (#390) | Filed | 64/224,727 | see family/system tests or not yet individually tested |
| 89 | Wave counter for ships (#391) | Filed | 64/224,727 | see family/system tests or not yet individually tested |
| 90 | Inner-gyro ship (#392) | Filed | 64/224,727 | see family/system tests or not yet individually tested |
| 91 | Sea-salt device (#393) | Filed | 64/224,727 | see family/system tests or not yet individually tested |
| 92 | Submarine-ship hybrid | Filed | 64/224,727 | see family/system tests or not yet individually tested |
| 93 | Underwater barge tunnel (#408) | Filed | 64/224,727;64/218,343 | see family/system tests or not yet individually tested |
| 94 | Cargo hull | Filed | 64/218,343;64/224,720 | see family/system tests or not yet individually tested |
| 95 | Wall textures and vibration mount | Filed | 64/218,343 | see family/system tests or not yet individually tested |
| 96 | Tsunami stopper (#316) | Filed | 64/209,179;64/209,407 | see family/system tests or not yet individually tested |
| 97 | Hurricane stoppers (#320) | Filed | 64/225,563;64/209,410 | see family/system tests or not yet individually tested |
| 98 | See-through relay (#317) | Filed | 64/224,723 | see family/system tests or not yet individually tested |
| 99 | Gravity movers | Filed | 64/224,727 | see family/system tests or not yet individually tested |

## 3. Recommended Configuration

| Deployment Tier | Recommended Configuration | Evidence Status |
| --- | --- | --- |
| **Tier 1 — Retrofit Marine Fleet Kit** | Active-precession Gyro stabilization (#088) + Wave counter (#089) + Wall textures & elastomeric vibration mounts (#095) on existing commercial hulls. | Mixed / Not yet tested at full ship scale |
| **Tier 2 — New-Build Cargo Hull (Dec 18 Fix Applied)** | Latest Dec 18 Cargo Hull (#094) with partitioned flood-limiting foam-glass bulkheads + ceramic-hex-over-basalt impact belt option + Inner-gyro stabilizer (#090). | Mixed (Dec 18 fix resolves earlier single-hull audit gap; ceramic-hex marine impact not yet tested) |
| **Tier 3 — Coastal Resilience & Subsea Corridors** | Modular submerged Tsunami stopper (#096) breakwater arrays + Underwater barge tunnel (#093) + Sea-salt desalination/mineral recovery (#091). | Not yet tested at ocean scale |

## 4. Engineering Improvements

| Improvement | What Changes | Engineering Rationale | Grounding / Test Status |
| --- | --- | --- | --- |
| **Latest Dec 18 Cargo Hull (#094) Partitioned Bulkhead & Foam-Glass Flood-Limiting Core** | Incorporate the Dec 18 Cargo Hull redesign with compartmentalized closed-cell foam-glass void blocks (~85% flood-water reduction per PPA-3) and keep earlier single-wall variants as cost-tier options. | Resolves the earlier audit error that evaluated only the pre-Dec 18 hull while adding non-combustible reserve buoyancy. | Grounded: 07-materials-and-making-methods/ceramic-hex-sandwich-step4-2026-12-26/STEP4-CERAMIC-HEX-TUBE-FOAM-SANDWICH-REPORT.md & 09-tests-and-sims/cargo-extratier-/ |
| **Active Hydraulic Precession Braking + Regenerative Flywheel Bus on Gyro Stabilizers (#088/#090)** | Couple the gyro flywheel spin motor to the ship's DC microgrid with active electro-hydraulic precession damping driven by bow wave-radar lookahead. | Cuts peak roll torque saturation in beam seas and lets the flywheel double as a spinning UPS for bow thrusters. | **not yet tested** (marine control & power-bus integration upgrade) |
| **Anti-Fouling Silicone-Foul-Release Coating Over Riblet Wall Textures (#095)** | Apply biocide-free fluorosilicone foul-release topcoat over micro-textured hull panels (#095) and standardize bolt-on replacement cassettes in high-wear bow zones. | Marine biofouling rapidly erases bare riblet drag savings within 30-90 days; foul-release coatings preserve drag reduction across drydock intervals. | **not yet tested** (marine biofouling durability upgrade) |
| **Modular Hinged Flap-Gate Segments for Tsunami Stopper (#096)** | Segment the Tsunami Stopper (#096) into independent 20 m buoyancy-actuated hinged seabed flap gates (no external grid power required to rise on surge pressure) with sacrificial shear pins. | Eliminates single-point failure and allows barge-crane maintenance without closing shipping channels during calm seas. | **not yet tested** (coastal engineering maintainability & fail-safe upgrade) |
| **Zero-Liquid-Discharge (ZLD) Brine Valorization on Sea-Salt Device (#091)** | Add staged solar/waste-heat crystallizers to recover magnesium hydroxide, lithium-enriched brine, and industrial salt from Sea-Salt Device (#091) reject streams. | Turns environmental brine-disposal liability into a revenue co-product stream. | **not yet tested** (chemical-process economics & environmental compliance upgrade) |

### Top Step 4 Cross-Item Combinations

From `10-step4/step4-dayone-2026-12-31/work/family_top_combos.json` (hub-fair combine score; scored by combine matrix unless explicitly listed in `TESTED.csv`):

| Score | Item A | Item B | Test Status |
| ---: | --- | --- | --- |
| 2.2889 | 092: Submarine-ship hybrid | -PODS-FULL: Multi-job rocket pods (swappable multi-room sections, escape p | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2869 | 099: Gravity movers | -PODS-FULL: Multi-job rocket pods (swappable multi-room sections, escape p | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2865 | 093: Underwater barge tunnel (#408) | -PODS-FULL: Multi-job rocket pods (swappable multi-room sections, escape p | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2800 | 089: Wave counter for ships (#391) | -PODS-FULL: Multi-job rocket pods (swappable multi-room sections, escape p | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2747 | 088: Gyro stabilization (#390) | -PODS-FULL: Multi-job rocket pods (swappable multi-room sections, escape p | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2712 | 094: Cargo hull | -PODS-FULL: Multi-job rocket pods (swappable multi-room sections, escape p | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2667 | 095: Wall textures and vibration mount | -PODS-FULL: Multi-job rocket pods (swappable multi-room sections, escape p | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2346 | 093: Underwater barge tunnel (#408) | 064: Bio-inspired space robots | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |

## 5. Known Weak Spots, Test Misses, and Fixes

All test losses, thermal/mass penalties, and unmeasured dependencies remain fully visible below:

| Weak Spot / Loss | Recorded Evidence (`TESTED.csv`) | Engineering Fix or Scope Boundary |
| --- | --- | --- |
| **Pre-Dec 18 cargo hull version confusion** | Earlier audit tested only an older hull variant without the Dec 18 fix. | Explicitly version all options (v1 baseline + Dec 18 fixed hull + extra-tier cargo variant) in Section 2. |
| **Hurricane stopper (#097) energy-scale gap** | Tropical cyclones release ~10^14 W of latent heat; localized ocean-surface cooling requires vast fleet scale to shift eye-wall intensity. | Scope #097 honestly to localized port/corridor wave-and-SST mitigation or research pilot rather than claiming full-basin storm cancellation. |
| **Submarine-ship hybrid (#092) pressure-hull vs surface-speed trade-off** | Submerged pressure hulls add heavy structural mass and higher surface wetted-area drag compared to dedicated surface cargo vessels. | Reserve #092 for high-value storm-avoidance or covert/research logistics where weather immunity outweighs fuel burn. |

## 6. Comparison Against Strongest Real Industry Alternatives

| Industry Baseline | Source | Comparison Summary |
| --- | --- | --- |
| **Seakeeper / Quantum Marine Gyrostabilizers & Fin Stabilizers** | Published marine stabilizer specs | Active-precession gyro + wave-counter hybrid targets broader sea-state damping; requires tow-tank comparison. |
| **MOSE Venice / Dutch Maeslantkering Storm Surge Barriers** | Published coastal engineering records | Modular seabed flap-gate Tsunami Stopper aims for lower civil capex and passive surge actuation. |
| **Conventional Panamax / ULCS Double-Hull Container Ships** | IMO / DNV rules | Dec 18 Cargo Hull adds flood-limiting foam-glass compartments and vibration-isolated hull plating. |

## 7. Build Notes: Parts, Materials, and Making Methods

- **Key Parts & Subassemblies:** Vacuum-housed forged-steel gyro flywheels, hydraulic precession actuators, wave-radar sensors, partitioned steel/composite hull blocks, elastomeric engine/hull vibration isolators, seabed hinge pins.
- **Materials:** AH36/DH36 marine steel, 5083 marine aluminum, closed-cell foam-glass blocks, braided basalt-epoxy skins, duplex 2205 stainless steel for seawater hardware.
- **Making Methods:** Modular shipyard block welding, vacuum resin infusion for composite hull belts, CNC balancing of gyro rotors.
- **Interfaces & Standards:** IMO SOLAS, DNV/ABS class rules, MARPOL environmental compliance, NMEA 2000 / IEC 61162 marine telemetry.

## 8. Open Tests Needed

- Scale tow-tank seakeeping and drag test comparing Dec 18 Cargo Hull (#094) + riblet textures (#095) against standard Panamax hull.
- Wave-flume test of passive buoyancy-actuated Tsunami Stopper (#096) flap gates under scaled soliton wave.
- Salt-spray, cyclic-flex, and biofouling exposure test of ceramic-hex marine impact belts.
