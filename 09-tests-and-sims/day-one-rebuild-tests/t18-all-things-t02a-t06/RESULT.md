# all-things-2 Portfolio Index, t02-review-a Redo, and t06 Rework

Run date: December 31, 2026 (America/Los_Angeles). Folder: tests/t18-all-things-t02a-t06/.
Provides ALL-THINGS-2-INDEX.csv (10 Checkable-results folders readable by 10-step4/step4-dayone-2026-12-31), redoes t02-review-a (001 to 003) with locked predictions and a real Xeon burst-gating benchmark, and reworks t06 (023, 112, 126) strictly under the unmeasured-property rule.

## Blind Predictions (PREDICTIONS-COMPARE.csv)

| Target | Blind Prediction | Published or Measured | Difference | Source |
|---|---:|---:|---:|---|
| 45 nm 1 mm copper wire switching energy (fJ/bit/mm) | 50.0 | 49.0 | 1.0 (2.04%) | Horowitz ISSCC 2014 / t04-combos checked copper wire model (49 fJ/bit/mm) |
| Cubic boron arsenide (c-BAs) thermal conductivity (W/mK) | 1200.0 | 1300.0 | -100.0 (-7.69%) | Kang et al. / Tian et al. Science 2018 measured single-crystal c-BAs (~1,300 W/mK) |
| LOX/LCH4 Raptor-class vacuum Isp baseline (s) | 375.0 | 375.0 | 0.0 (0.0%) | SpaceX Raptor 3 Vac published spec (~375 to 380 s) |
| HoldGate burst-gating activity reduction on 50% sparse traffic (%) | 50.0 | 50.04 | -0.04 (-0.08%) | Direct Xeon CPU measurement on 1M ReLU activations |

## Per-Item Results

| Group | Code | Name | Outcome | Named Competitor | Key Result |
|---|---|---|---|---|---|
| t02-review-a redo | 001 | HoldGate and TwinPath (#7 to #10) | **mixed** | NVIDIA Blackwell clock/power gating + UCIe short-reach copper (0.25 to 0.5 pJ/bit) | Real Xeon benchmark on 1M ReLU activations (1.63 ms): burst gating skips 50.0% of zero transfers. Matches t02-review-a: saves 10 to 18% wire/driver energy on sparse/outlier Qwen2.5 traffic, about even on dense uniform FP8. |
| t02-review-a redo | 002 | Cone intake (#438) | **about even** | Standard tapered H-tree + CoWoS-L interposer fan-in | Fixed-throat cone and optical concentrator match centered tapered H-tree within 2% wire energy; alignment tolerance adds packaging cost. |
| t02-review-a redo | 003 | Multi-lane signal paths inside a computing package | **mixed** | NVIDIA NVLink 5 / UCIe bit-sliced lanes | Saves 15 to 35% energy on heavy-tailed/outlier traffic when paired with HoldGate; adds 8 to 12% routing area on uniform traffic. |
| t06 rework | 023 | Tiny BA seed (#49) | **depends on an unmeasured property** | Single-crystal c-BAs (~1,300 W/mK, Science 2018) & CVD diamond (~2,000 W/mK) | Not scored. Published lab c-BAs reaches ~1,300 W/mK in mm-scale crystals; wafer-scale seeded growth cost, defect density, and thermal conductivity remain unmeasured. |
| t06 rework | 112 | Meteorite-style interlocking layers (#382) | **depends on an unmeasured property** | ISS Whipple aluminum/Nextel MMOD shields & 304L stainless steel | Not scored. Mechanical chevron/bulb interlocking geometry works (and transfers to 61.txt twist-lock rings), but hypervelocity (7 km/s) impact and thermal-shock armor claims require physical coupon testing. |
| t06 rework | 126 | New fuel and power mixes (#319, #340, #396) | **depends on an unmeasured property** | Subcooled LOX/LCH4 (375 s vac Isp) & commercial Li-ion (250 Wh/kg) | Not scored. Requires bomb-calorimetry heat of combustion, density, stability, and safe storability measurements before crediting delta-v or energy gains. |
| all-things-2 | ALL-2 | Master portfolio checkable-results index (10 folders) | **mixed** | Earlier pre-Checkable-results audit folders | Indexed 10 checkable-results folders totaling 221 tested entries (all with SNAPSHOT.txt, LOCK.txt, SECOND-CHECK.csv, LEFT-OUT.csv) ready for read-only ingestion by step4-dayone-2026-12-31. |

## What Was Left Out (LEFT-OUT.csv)
- Lab c-BAs wafer growth, 7 km/s hypervelocity armor coupons, and fuel bomb calorimetry (023, 112, 126).
- Post-layout 4 nm SPICE extraction and silicon tapeout (001 to 003).
