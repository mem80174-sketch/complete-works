# Improved Design: Health, people and displays

## 1. Summary

Human-facing medical imaging, assistive care, volumetric/OLED displays, survival kits, and agriculture (9 REGISTER entries, 22 Step 4 catalog items, 17 verified rows in TESTED.csv). Covers Interactive holo (#128), Elder Freedom (#129), Robot medical scans (#130), Anatomy sensing (#131), Body armor (#132 — protective record only, no lethality additions), Home oxygen kits (#133), Night-vision solar (#134), Synthetic brain (#135), and Food & farms (#136). Key verified metrics: All-in-one display draws 103 W vs 133 W LG C5 OLED (mixed); MRI-to-video ran at 1,751.8 FPS on CPU; AI vision/robot medical scans/anatomy sensing are about even with NVIDIA Clara, MONAI, and Siemens Deep Resolve.

- **REGISTER entries in family:** 9
- **Step 4 catalog items in family:** 22
- **Verified rows in `10-step4/step4-dayone-2026-12-31/TESTED.csv`:** 17 (mixed: 6, about even: 5, loses: 3, depends on an unmeasured property: 3)
- **Step 4 hub-fair top combinations listed:** 8

## 2. All Original Options, Variants, Choices, and Tiers

Every original item, option, variant, and tier is preserved intact below. Engineering improvements in Section 4 are added alongside these choices rather than replacing them.

Original display, medical, and assistive options preserved side by side: flat floating-image holo (419 nits, 2.07M px), acoustic/electrostatic voxel holo (829 to 11,033 voxels), all-in-one 103 W display, Elder Freedom mobility/monitoring tiers, and modular home oxygen/food systems.

| # | Invention / Option Name | Status | Filing Reference(s) | Verified Test Outcome(s) |
| ---: | --- | --- | --- | --- |
| 128 | Interactive holo | Filed | 64/224,720 | depends on an unmeasured property; loses; mixed |
| 129 | Elder Freedom | Filed | 64/224,720 | about even |
| 130 | Robot medical scans | Filed | 64/224,720 | about even |
| 131 | Anatomy sensing (#387 to #389) | Filed | 64/224,727 | about even |
| 132 | Body armor | Filed | 64/224,720;64/229,159 | see family/system tests or not yet individually tested |
| 133 | Home oxygen kits (#332) | Filed | 64/209,404 | see family/system tests or not yet individually tested |
| 134 | Night-vision solar (#334) | Filed | 64/209,401 | loses |
| 135 | Synthetic brain (#335) | Filed | 64/209,401 | depends on an unmeasured property |
| 136 | Food and farms (#295) | Filed | 64/209,404;64/209,409 | see family/system tests or not yet individually tested |

## 3. Recommended Configuration

| Deployment Tier | Recommended Configuration | Evidence Status |
| --- | --- | --- |
| **Tier 1 — Proven Medical Imaging & Low-Power Display** | All-in-one display (103 W vs 133 W LG C5 OLED) + Robot medical scans (#130) & Anatomy sensing (#131) with 1,751.8 FPS MRI-to-video pipeline integrated with MONAI/DICOM + Home oxygen kits (#133) + Elder Freedom (#129) passive fall/vitals monitoring. | Mixed / About even (TESTED.csv) |
| **Tier 2 — Hybrid Interactive Holo (Eye-Safe Class 1)** | 2.07M-pixel flat floating background (419 nits) paired with Class-1-attenuated static-assisted acoustic voxel foreground (up to 8,347 voxels at 480 W, strictly interlocked below Class 1 MPE). | Mixed (trails Voxon VX2 8M voxels; TESTED.csv) |
| **Tier 3 — Research Track** | Synthetic brain (#135) and high-voltage 25 kV multi-cell particle-steering holo (16 cells, 9,322 voxels) pending lab validation. | Depends on unmeasured properties (TESTED.csv) |

## 4. Engineering Improvements

| Improvement | What Changes | Engineering Rationale | Grounding / Test Status |
| --- | --- | --- | --- |
| **Hardwired IEC 60825-1 Class 1 Laser Interlock on Interactive Holo (#128)** | Replace or optically diffuse/attenuate the interactive holo laser filler and add dual-channel beam-break safety interlocks so accessible emission never exceeds IEC 60825-1 Class 1 eye-safe limits. | TESTED.csv flagged the unattenuated laser filler at 79x Class 1 MPE; eye-safe interlocks are mandatory before any consumer or medical room deployment. | Grounded: 10-step4/step4-dayone-2026-12-31/TESTED.csv (Interactive holo row: 79x Class 1 hazard) |
| **DICOM / HL7 FHIR Standard Pipeline Wrapper for Robot Medical Scans (#130) & Anatomy Sensing (#131)** | Wrap the 1,751.8 FPS MRI-to-video reconstruction and anatomy-sensing inference in standard DICOMweb and HL7 FHIR clinical interfaces compatible with MONAI Deploy. | Enables hospital PACS integration and clinical validation studies without custom hospital IT rewrites. | Grounded: 10-step4/step4-dayone-2026-12-31/SAFE-SUMMARY.md (1,751.8 FPS MRI-to-video CPU result); DICOM/FHIR wrapper not yet tested |
| **Dual-Bed Pressure Swing Adsorption (PSA) + Battery Backup on Home Oxygen Kits (#133)** | Use modular zeolite-13X dual-bed PSA sieve cartridges with tool-free snap replacement, an integrated SpO2/purity alarm (87-95% O2), and a 4-hour LiFePO4 outage battery. | Eliminates high-pressure cylinder hazards during grid outages while meeting ISO 80601-2-69 medical oxygen concentrator safety standards. | **not yet tested** (medical-device reliability & ISO 80601-2-69 compliance upgrade) |
| **Replace Night-Vision Solar (#134) Primary Power Role with Standard PV + LiFePO4 Storage** | Keep Night-Vision Solar (#134, radiative-cooling/IR harvesting) strictly as a micro-watt emergency sensor power option; pair daytime high-efficiency PV + LiFePO4 storage as Tier 1 for actual night loads. | TESTED.csv confirms Night-Vision Solar loses badly on W/m2 against daytime PV + battery storage due to Carnot/radiative sky-temperature limits. | Grounded: 10-step4/step4-dayone-2026-12-31/SAFE-SUMMARY.md & TESTED.csv (Night-vision solar loses) |
| **Privacy-First Local Edge Processing on Elder Freedom (#129)** | Run mmWave/UWB fall and respiration detection locally on-device with no continuous cloud video streaming, paired with a physical mute switch and caregiver alert beacon. | Improves elder dignity, HIPAA compliance, and outage resilience. | **not yet tested** (assistive-care privacy & reliability upgrade) |
| **Closed-Loop Hydroponic/Aeroponic Nutrient & LED Spectrum Control for Food & Farms (#136)** | Add automated EC/pH dosing, UV-C root-zone sterilization, and tunable red/blue/far-red LED recipes to modular Food & Farms (#136) racks. | Cuts water usage >90% vs open-field farming and stabilizes crop yield in urban or off-grid habitats. | **not yet tested** (controlled-environment agriculture (CEA) engineering upgrade) |

### Top Step 4 Cross-Item Combinations

From `10-step4/step4-dayone-2026-12-31/work/family_top_combos.json` (hub-fair combine score; scored by combine matrix unless explicitly listed in `TESTED.csv`):

| Score | Item A | Item B | Test Status |
| ---: | --- | --- | --- |
| 2.3140 | 135: Synthetic brain (#335) | HSYLCTL1: the Syldrun control layer running inside the hardware and other invent | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2896 | 130: Robot medical scans | HSYLCTL1: the Syldrun control layer running inside the hardware and other invent | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2400 | 130: Robot medical scans | 132: Body armor | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1746 | 130: Robot medical scans | 059: Sealed Syldrun security layers (#327 and the private Syldrun options) | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1489 | 135: Synthetic brain (#335) | 120: Hexformer | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1436 | 135: Synthetic brain (#335) | 086: Civilian twins (#405) | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1286 | 128: Interactive holo | 130: Robot medical scans | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.0481 | 132: Body armor | 066: Construction fleet | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |

## 5. Known Weak Spots, Test Misses, and Fixes

All test losses, thermal/mass penalties, and unmeasured dependencies remain fully visible below:

| Weak Spot / Loss | Recorded Evidence (`TESTED.csv`) | Engineering Fix or Scope Boundary |
| --- | --- | --- |
| **Interactive holo voxel count & power vs Voxon VX2 / FlexiVol** | TESTED.csv [loses / mixed]: 829 to 11,033 voxels at 129-616 W vs Voxon VX2 (~8M voxels) and FlexiVol (~8M color voxels); flat floating mode has 2.07M px but no true depth. | Position hybrid mode (2.07M px background + static-assisted acoustic foreground) for tactile/mid-air-interaction demos; do not claim parity with 8M-voxel swept-volume displays. |
| **Interactive holo 79x Class 1 laser hazard** | TESTED.csv [mixed]: laser filler reaches 79x Class 1 MPE. | Mandatory optical attenuation + IEC 60825-1 Class 1 interlock enclosure. |
| **Night-vision solar (#134) power density loss** | TESTED.csv [loses]: radiative night harvesting yields milliwatts/m2, losing to standard PV + battery. | Scope #134 strictly to ultra-low-power autonomous sensors. |
| **Synthetic brain (#135) unmeasured hardware** | TESTED.csv [depends on an unmeasured property]: requires physical prototype validation (LEFT-OUT.csv). | Keep in Tier 3 research track. |

## 6. Comparison Against Strongest Real Industry Alternatives

| Industry Baseline | Source | Comparison Summary |
| --- | --- | --- |
| **LG C5 OLED TV** | Published 133 W typical power; SAFE-SUMMARY.md | All-in-one display is mixed: wins on power (103 W vs 133 W) with trade-offs in manufacturing maturity. |
| **Voxon VX2 & FlexiVol Volumetric Displays** | Published ~8 million voxels; TESTED.csv | Interactive holo loses sharply on raw voxel count (up to ~11k vs 8M) while offering touchable mid-air acoustic trapping. |
| **NVIDIA Clara, MONAI, Siemens Deep Resolve** | Published clinical AI imaging suites; SAFE-SUMMARY.md | Robot medical scans & anatomy sensing are about even; MRI-to-video ran at 1,751.8 FPS on CPU, pending clinical MRI dataset validation. |

## 7. Build Notes: Parts, Materials, and Making Methods

- **Key Parts & Subassemblies:** Ultrasonic phased-array transducer boards, Class 1 optical interlocks, zeolite-13X PSA sieve beds, 60 GHz mmWave radar modules, medical-grade IEC 60601 power supplies, LED grow bars.
- **Materials:** Medical-grade polycarbonate/ABS enclosures, 316L stainless/silicone oxygen paths, optical-grade borosilicate/PMMA diffusers.
- **Making Methods:** SMT PCB assembly for ultrasonic/mmWave arrays, injection molding for enclosures, clean-room assembly for medical O2 paths.
- **Interfaces & Standards:** IEC 60601-1 (medical electrical safety), IEC 60825-1 (Class 1 laser safety), ISO 80601-2-69 (oxygen concentrators), DICOM / HL7 FHIR, HIPAA.

## 8. Open Tests Needed

- Clinical multi-site MRI/CT validation of Robot Medical Scans (#130) & Anatomy Sensing (#131) (LEFT-OUT.csv).
- IEC 60825-1 Class 1 optical emission certification of interlocked Interactive Holo (#128).
- Physical prototype benchmarking of Synthetic Brain (#135) (LEFT-OUT.csv).
- 90-day continuous durability & O2 purity drift test for Home Oxygen Kit (#133).
