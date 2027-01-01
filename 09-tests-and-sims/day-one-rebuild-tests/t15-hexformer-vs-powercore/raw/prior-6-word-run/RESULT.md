# Hexformer (120) vs Tesla Powercore (7.4 MW, 34.5 kV, 98.9%) and 7.5 MVA Utility Transformers

Run date: December 31, 2026 (America/Los_Angeles). Folder: tests/t15-hexformer-vs-powercore/. Messages reviewed: 6 in WORDS-USED.csv.

## Blind Predictions (PREDICTIONS-COMPARE.csv)

| Target | Blind Prediction | Published Value | Difference | Source |
|---|---:|---:|---:|---|
| Hexagonal vs square cylinder packing fill ratio (%) | 15.47 | 15.47 | 0.0 (0.0%) | Exact 2D geometry: (pi/(2*sqrt(3))) / (pi/4) - 1 = 15.47% |
| 7.4 MW Powercore waste heat at 98.9% eff (kW) | 82.3 | 82.3 | 0.0 (0.0%) | Tesla Powercore Nov 17, 2026 spec (7.4 MW, 34.5 kV, ~98.9% eff -> 82.3 kW loss) |
| 7.5 MVA 34.5 kV oil-filled utility transformer eff (%) | 99.1 | 99.15 | -0.05 (-0.05%) | DOE 10 CFR 431 / IEEE C57.12 7.5 MVA liquid-immersed transformer (~99.1 to 99.2%) |
| SiC MV solid-state transformer full-load eff (%) | 98.5 | 98.9 | -0.4 (-0.4%) | Tesla Powercore Nov 17, 2026 (~98.9%) / Heron Power / IEEE MV SST literature (98.2 to 98.9%) |

## Per-Version Results

| Code | Version | Outcome | Named Competitor | Key Result |
|---|---|---|---|---|
| 120a | Hexformer 60 Hz GOES silicon-steel hex-packed (7.4 MW, 34.5 kV) | **mixed** | Tesla Powercore (Nov 17, 2026: 7.4 MW, 34.5 kV, ~98.9%) and 7.5 MVA 34.5 kV oil-filled utility transformer (99.15%, USD 300k) | AC-to-AC efficiency 99.16% (62.8 kW loss) matches 7.5 MVA oil transformers (99.15%) with ~13 to 15% tighter hex packing footprint and beats Powercore on pure AC-to-AC heat (-19.5 kW). With a separate rectifier for 800 V DC AI racks, net AC-to-DC drops to 98.37% (loses to Powercore ~98.9% integrated efficiency and weight). |
| 120b | Hexformer 20 kHz nanocrystalline + SiC solid-state (7.4 MW, 34.5 kV) | **about even** | Tesla Powercore (Nov 17, 2026: 7.4 MW, 34.5 kV, ~98.9%) | Modeled efficiency 98.90% (82.0 kW loss) matches Tesla Powercore (~98.9%, 82.3 kW loss) with ~12 to 15% tighter core packing; loses today on factory volume, 34.5 kV BIL insulation certification, and field reliability proof. |
| 120c | Hexformer with unmeasured exotic core, coolant, or GEM materials | **depends on an unmeasured property** | Tesla Powercore (98.9%) & 7.5 MVA GOES oil transformer (99.15%) | Not scored. Requires measured B-H saturation curve (>1.8 T), Steinmetz loss (<0.5 W/kg at 60 Hz or <5 W/kg at 20 kHz), and 34.5 kV dielectric breakdown strength. |

## What Was Left Out (LEFT-OUT.csv)
- 3D finite-element magnetics for hex-corner flux fringing and 34.5 kV BIL insulation lab tests.
- Bench B-H and dielectric breakdown tests for unmeasured exotic core/coolant materials.
