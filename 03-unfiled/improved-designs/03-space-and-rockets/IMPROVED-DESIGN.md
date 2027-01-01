# Improved Design: Space and rockets

## 1. Summary

Full launch-vehicle, orbital-recovery, and planetary-mission family (11 REGISTER entries, 129 Step 4 catalog items, 63 verified rows in TESTED.csv). Calibrated against SpaceX Starship Block 3 (100.0 t LEO / 154.5 t Mars / 100.4 t Moon reusable), Whole-Ship Version A (multi-job pods, closed lampshade reentry skirt, two push-and-twist rings, Catcher V2) delivers 106.6 t LEO / 164.4 t Mars / 108.9 t Moon fully reusable (conditional on skirt/ring reentry seals) or 124.6 t LEO / 181.3 t Mars / 125.1 t Moon when dropping an empty liquid fuel pod (outright win). Catcher V2 (#105) pays off by flight 4 and saves 27 t over 10 flights.

- **REGISTER entries in family:** 11
- **Step 4 catalog items in family:** 129
- **Verified rows in `10-step4/step4-dayone-2026-12-31/TESTED.csv`:** 63 (mixed: 31, loses: 14, depends on an unmeasured property: 4, about even: 4, wins: 2, loses by a small margin: 1, loses at one inch: 1, beats baseline, level with plain chamber given same parts: 1)
- **Step 4 hub-fair top combinations listed:** 8

## 2. All Original Options, Variants, Choices, and Tiers

Every original item, option, variant, and tier is preserved intact below. Engineering improvements in Section 4 are added alongside these choices rather than replacing them.

Original vehicle and mission options preserved: Version A (streamlined max-payload pod ship), Version B (all-in with Space Spider, hybrid capacitor bus, 10.8 t water storm shelter), Reusable vs Drop-Empty-Liquid-Pod mode, plus HelioMesh (#100), Sun Ring (#101), Hybrid Feed (#102), Custom Engine (#103), Ground Engine (#104), and Moon/Mars Plans (#110).

| # | Invention / Option Name | Status | Filing Reference(s) | Verified Test Outcome(s) |
| ---: | --- | --- | --- | --- |
| 100 | HelioMesh and HelioMesh Prime (#322, #369, #375) | Filed | 64/225,565;64/225,563 | mixed |
| 101 | Sun Ring (#323) | Filed | 64/225,565;64/225,563 | loses |
| 102 | Hybrid rocket feed | Filed | 64/225,563 | about even; depends on an unmeasured property; loses |
| 103 | My engine (#58, #395, #398) | Filed | 64/225,563 | beats baseline, level with plain chamber given same parts; loses; loses at one inch |
| 104 | Ground versions of the rocket engine | Unfiled | Unfiled / Trade Secret | depends on an unmeasured property; loses; mixed |
| 105 | Starship catcher (#452) | Filed | 64/227,522;64/229,159;64/235,584 | mixed |
| 106 | Rocket nozzle and reentry skirt | Filed | 64/235,584 | see family/system tests or not yet individually tested |
| 107 | Spacecraft pods | Filed | 64/235,584 | see family/system tests or not yet individually tested |
| 108 | Drop pods | Filed | 64/235,584;64/225,563 | see family/system tests or not yet individually tested |
| 109 | Space waste routing and orbital water delivery | Filed | 64/225,563 | about even |
| 110 | Moon and Mars mission plans | Unfiled | Unfiled / Trade Secret | see family/system tests or not yet individually tested |

## 3. Recommended Configuration

| Deployment Tier | Recommended Configuration | Evidence Status |
| --- | --- | --- |
| **Tier 1 — Maximum Reusable Payload (Version A)** | Multi-job spacecraft pods (#107) + closed lampshade reentry skirt (#106) + two push-and-twist rings + Catcher V2 (#105, leg-free from Trip 2+) + SpaceX Raptor-3-class baseline engines (until custom engine surpasses 350 s Isp). | Wins on payload (106.6 t LEO / 164.4 t Mars), conditional on reentry seals (TESTED.csv) |
| **Tier 2 — Heavy Cargo / Expedited Mars (Drop-Pod Mode)** | Version A or B dropping an empty liquid-propellant pod (NOT 300-bar gas COPV pods) during staging. | Wins outright: 124.6 t LEO / 181.3 t Mars / 125.1 t Moon (TESTED.csv) |
| **Tier 3 — All-In Crewed Mars/Moon Mission (Version B)** | Version A + Space Spider (#062, ~2.5 t) + Hybrid Capacitor Bus (#111) + 10.8 t potable-water storm shelter (#124) + ISRU ice shielding at destination. | Wins on payload (104.4 t LEO / 162.2 t Mars reusable; 122.4 t / 179.1 t drop-pod), conditional on seals (TESTED.csv) |

## 4. Engineering Improvements

| Improvement | What Changes | Engineering Rationale | Grounding / Test Status |
| --- | --- | --- | --- |
| **Dual-Redundant Ceramic-Braided Dynamic Seals + Active N2 Purge on Reentry Skirt & Twist Rings** | Add dual-stage Nextel/SiC braided compression seals with a positive-pressure cold nitrogen/methane purge cavity along the closed lampshade skirt (#106) and push-and-twist ring seams. | Whole-ship reusable payload wins (+6.6 t LEO, +9.9 t Mars) are explicitly conditional on hot-gas plasma not breaching skirt and ring seams during Mach 25 reentry. | **not yet tested** (addresses primary conditional risk flagged in SAFE-SUMMARY.md and LEFT-OUT.csv) |
| **Cryogenic Liquid-Only Drop Pods (Prohibit 300-Bar Gas COPV Propellant Pods)** | Standardize all propellant pods (#107, #108) on subcooled cryogenic liquid methane/LOX thin-wall 304L tanks; retain gas COPVs strictly for small RCS/pressurant bottles. | TESTED.csv proves storing even 20% (240 t) of Mars propellant as 300-bar gas adds 158.4 t of COPV tank mass and loses severely, whereas empty liquid drop pods win outright (+24.6 to +26.8 t). | Grounded: 10-step4/step4-dayone-2026-12-31/TESTED.csv (Whole Ship gas-pod vs liquid drop-pod rows) |
| **Catcher V2 Helical-Auger Self-Leveling Pad Anchors + Load-Cell Feedback** | Pair Catcher V2 (#105) with Space Spider (#062) helical regolith augers and real-time hydraulic/cable tension load cells across catch arms. | Catcher V2 pays off by flight 4 and saves 27 t over 10 flights by removing landing legs from the ship; active load-sharing prevents asymmetric catch tip-over on uneven lunar/Mars regolith. | Grounded: 10-step4/step4-dayone-2026-12-31/SAFE-SUMMARY.md & TESTED.csv (Catcher V2 & Spider add-ons rows); load-cell control loop not yet tested |
| **Standard Full-Length Main Combustion Chamber Option for Custom Engine (#103)** | Keep the full-length Raptor-3-class chamber geometry as Option A (350 s Isp) alongside the 3-leg compact (348.6 s, 34% shorter) and 2-shaft (349.8 s) variants; retire the half-length burn zone (330 s) and 91 MW electric-add (23 t store) from primary flight duty. | TESTED.csv shows half-length burn drops Isp by 20 s and 1% electric add costs 23 t for 1.5 s, whereas the 3-leg variant trades 1.4 s Isp for 34% shorter length (useful for low-clearance lander bays) at +33% heat load. | Grounded: 10-step4/step4-dayone-2026-12-31/TESTED.csv (My engine rows vs Raptor 3) |
| **Modular Phased HelioMesh (#100) Deployment Before Any Sun Ring (#101)** | Sequence orbital solar/climate infrastructure as independent free-flying HelioMesh sub-arrays (kilowatt-to-megawatt increments) rather than waiting for a monolithic Sun Ring. | TESTED.csv shows Sun Ring loses because it requires >1,000 t constructed in space before generating its first watt; phased HelioMesh nodes generate value from Launch 1. | Grounded: 10-step4/step4-dayone-2026-12-31/SAFE-SUMMARY.md & TESTED.csv (Sun Ring row) |
| **Escape-Pod Aerodynamic Flares + Passive Drogue Stabilization at Max-Q** | Add deployable high-drag tail petals and a dual-stage supersonic drogue to the multi-job crew escape pod (#107) to keep center-of-pressure aft of center-of-mass across Mach 0.8-5.0. | Addresses max-Q aerodynamic stability gap listed in LEFT-OUT.csv. | **not yet tested** (aerodynamic stability upgrade targeting LEFT-OUT.csv wind-tunnel gap) |

### Top Step 4 Cross-Item Combinations

From `10-step4/step4-dayone-2026-12-31/work/family_top_combos.json` (hub-fair combine score; scored by combine matrix unless explicitly listed in `TESTED.csv`):

| Score | Item A | Item B | Test Status |
| ---: | --- | --- | --- |
| 2.2850 | 103: My engine (#58, #395, #398) | 113: Coal refinery (#451) | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2615 | 105: Starship catcher (#452) | 019: Air-gap computer (#450) | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2504 | 103: My engine (#58, #395, #398) | 064: Bio-inspired space robots | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2300 | 103: My engine (#58, #395, #398) | 075: Water-side building retrofits (#404, #351, #371) | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2073 | 105: Starship catcher (#452) | 014: Gel computing (the Hyperid all-in-one) | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2073 | 105: Starship catcher (#452) | 015: HyperID standalone | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2006 | 102: Hybrid rocket feed | 098: See-through relay (#317) | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1968 | 100: HelioMesh and HelioMesh Prime (#322, #369, #375) | 060: Spider factory (#301, #305, #401) | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |

## 5. Known Weak Spots, Test Misses, and Fixes

All test losses, thermal/mass penalties, and unmeasured dependencies remain fully visible below:

| Weak Spot / Loss | Recorded Evidence (`TESTED.csv`) | Engineering Fix or Scope Boundary |
| --- | --- | --- |
| **Reentry plasma sealing on skirt & twist rings** | TESTED.csv [mixed / conditional]: Version A & B reusable wins depend on lampshade skirt and twist-ring seals surviving Mach 25 reentry. | Dual Nextel/SiC dynamic seals + active cold-gas purge cavity; requires arc-jet plasma testing (LEFT-OUT.csv). |
| **300-bar gas fuel pods** | TESTED.csv [loses]: adds 158.4 t of COPV tankage for 20% Mars propellant. | Use subcooled cryogenic liquid pods only. |
| **Sun Ring (>1,000 t break-even mass)** | TESTED.csv [loses]: requires >1,000 t assembled in orbit before first watt. | Deploy phased independent HelioMesh units instead. |
| **Drawn engine pieces vs SpaceX Raptor 3** | TESTED.csv [loses / loses by small margin]: 2-shaft 349.8 s / 1539 kg vs Raptor 3 350 s / 1525 kg; half-length 330 s; electric boost 23 t for 1.5 s. | Use Raptor-3-class baseline for Tier 1; reserve 3-leg compact variant strictly for height-constrained landers with upgraded regenerative cooling. |

## 6. Comparison Against Strongest Real Industry Alternatives

| Industry Baseline | Source | Comparison Summary |
| --- | --- | --- |
| **SpaceX Starship Block 3** | Published 100.0 t LEO / 154.5 t Mars / 100.4 t Moon; PRED-04 & TESTED.csv | Version A wins (+6.6 t LEO / +9.9 t Mars reusable, conditional on seals; +24.6 t / +26.8 t drop-pod outright). |
| **SpaceX Raptor 3 Engine** | Published 350 s SL Isp, 183.6 TWR; PRED-01 & PRED-02 | Raptor 3 beats individual custom engine pieces; 3-leg variant offers 34% shorter height at -1.4 s Isp and +33% heat load. |
| **Aerojet Rocketdyne RS-25** | Published 452.3 s vacuum Isp; PRED-03 | Higher vacuum Isp (LH2/LOX) at much higher cost and non-reusable tank volume vs methalox pods. |

## 7. Build Notes: Parts, Materials, and Making Methods

- **Key Parts & Subassemblies:** 304L cryogenic tank barrels, push-and-twist locking collars, lampshade reentry skirt petals, Catcher V2 truss arms & winches, helical regolith augers, cryogenic quick-disconnects.
- **Materials:** Cold-worked 304L stainless steel, Inconel 718/GRCop-42 for combustion chambers, Nextel 720 / SiC braided seals, TUFROC/silica hex thermal tiles (Tier 1) or new-mat ceramics (Tier 3).
- **Making Methods:** Automated orbital ring laser welding, LPBF (laser powder bed fusion) for GRCop-42 regenerative channels, hydroforming for skirt petals.
- **Interfaces & Standards:** NASA-STD-5001B structural factors, AIAA S-080 pressure vessels, CCSDS flight avionics, ASME B31.3 cryo piping.

## 8. Open Tests Needed

- Mach 25 plasma arc-jet test of lampshade skirt seal and push-and-twist ring seam (LEFT-OUT.csv).
- Hot-fire test stand validation of 3-leg compact combustion chamber heat flux (+33% thermal load).
- Supersonic wind-tunnel stability testing of crew escape pod at max-Q (LEFT-OUT.csv).
- Mars/lunar regolith simulant pull-out tests for Catcher V2 helical anchors (LEFT-OUT.csv).
