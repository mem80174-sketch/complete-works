# Closed-Loop Coal-Stack & Sub-Furnace Refinery Retrofit - Step 4 v2 Results (Master Row #451)

- v2 trigger: project asked "Ok can it be improved?"  and approved all 5 physics-backed upgrades with "All please".
- v1 files are kept unchanged in this folder (and copied to v1-baseline/) for side-by-side comparison.
- First-order physics, chemistry and economics pointers, not proof. Conservation of mass, energy and chemistry enforced; no over-unity. Syldrun stays out of all commercial savings models .
- Provenance: upgrades v2-3 (REO polishing), v2-4 (fail-open damper) and v2-5 (5% starter pod) began as optional engineering choices A1-A3 in the v1 sealed file; project adopted them with. Upgrades v2-1 and v2-2 are optional heat/acid accounting upgrades adopted by the same approval. Nothing filed, sent, paid or published.

## 1. The 5 v2 upgrades

1. v2-1 Strict flue waste-heat budget partition: bin + curing first, then #379 WHR sized to keep net auxiliary power positive, then #321-style ZLD wash-water evaporation, then low-temperature CO2 capture on what is left (no main-turbine steam).
2. v2-2 Strict on-site SO2 acid budget partition: primary ash/REE leach + alumina leach first, surplus acid to FGD gypsum (ammonium-sulfate fertilizer as alternate, not additive), plus gallium, germanium and lithium recovery.
3. v2-3 Downstream ion-exchange / membrane REO polishing to separated magnet-grade oxides (80% / 86% / 92% separation recovery; separated price $75 / $95 / $110 per kg).
4. v2-4 Automatic fail-open bypass damper on the stack side-stream duct in every commercial and industrial case (no forced outage).
5. v2-5 5% containerized slip-stream starter pod (~25 MW_e equivalent, #152/#153 container packaging).

## 2. v1 vs v2 economics, 500 MW Full Hub (Worst / Mid / Best)

| Metric | v1 Worst | v1 Mid | v1 Best | v2 Worst | v2 Mid | v2 Best |
|---|---:|---:|---:|---:|---:|---:|
| Ash processed (t/yr) | 114,261 | 131,477 | 147,518 | 114,261 | 131,477 | 147,518 |
| REO output (kg/yr; v1 mixed, v2 separated) | 18,853 | 42,598 | 81,504 | 15,082 | 36,635 | 74,983 |
| Geopolymer blocks (M 20-kg/yr) | 8.17 | 9.20 | 10.10 | 7.94 | 8.64 | 9.06 |
| CapEx ($M) | $145.00 | $115.00 | $90.00 | $168.35 | $147.54 | $127.87 |
| OpEx ($M/yr) | $19.50 | $23.00 | $29.50 | $20.78 | $25.40 | $32.52 |
| Net cash flow ex-45Q ($M/yr) | $6.58 | $35.46 | $88.32 | $7.07 | $37.35 | $92.88 |
| Net cash flow incl-45Q ($M/yr) | n/a | n/a | n/a | $8.86 | $44.72 | $108.81 |
| Payback ex-45Q (yr) | 22.02 | 3.24 | 1.02 | 23.81 | 3.95 | 1.38 |
| Payback incl-45Q (yr) | n/a | n/a | n/a | 19.01 | 3.30 | 1.18 |

Reading: v2 adds critical minerals, gypsum, ZLD salts, separated REO pricing and CO2 capture, but also adds CapEx (polishing, ZLD, gypsum, CO2 unit, damper) and OpEx. Ex-45Q net cash flow rises modestly; payback lengthens slightly because of the added CapEx. The 45Q credit ($60 / $72.5 / $85 per t captured) is upside only and subject to eligibility rules.

## 3. All v2 scenarios (Worst / Mid / Best)

| Scenario | CapEx W/M/B ($M) | Net ex-45Q W/M/B ($M/yr) | Net incl-45Q W/M/B ($M/yr) | Payback ex-45Q W/M/B (yr) | Payback incl-45Q W/M/B (yr) |
|---|---|---|---|---|---|
| 500 MW Full v2 Hub | 168.35 / 147.54 / 127.87 | 7.07 / 37.35 / 92.88 | 8.86 / 44.72 / 108.81 | 23.81 / 3.95 / 1.38 | 19.01 / 3.30 / 1.18 |
| 500 MW Tier C Ash-Only + ZLD + Polishing | 88.35 / 82.54 / 75.87 | 7.87 / 24.76 / 51.45 | 9.66 / 32.13 / 67.38 | 11.22 / 3.33 / 1.47 | 9.15 / 2.57 / 1.13 |
| 5% Slip-Stream 25 MW_e Starter Pod | 23.07 / 19.24 / 15.96 | 0.35 / 1.86 / 4.64 | 0.44 / 2.23 / 5.44 | 65.89 / 10.32 / 3.44 | 52.50 / 8.62 / 2.93 |
| 500 MW + 100 kt/yr Legacy Pond (#383 Flash-Joule) | 177.27 / 157.04 / 138.05 | 20.02 / 61.47 / 131.78 | 20.88 / 67.63 / 146.31 | 8.85 / 2.55 / 1.05 | 8.49 / 2.32 / 0.94 |
| 1,000 MW Full v2 Hub | 292.54 / 258.75 / 225.90 | 14.15 / 74.71 / 185.77 | 17.72 / 89.44 / 217.64 | 20.67 / 3.46 / 1.22 | 16.51 / 2.89 / 1.04 |

v1 reference (net cash flow, payback): 500 MW Tier C ash-only $7.39M / $22.87M / $46.88M, 8.80 / 2.19 / 0.81 yr; 1,000 MW Full mid $70.92M, 2.82 yr; 500 MW + pond mid $57.69M, 2.20 yr.

Starter pod note: the pod CapEx ($23.07M / $19.24M / $15.96M) is a first-order scale estimate (0.7 exponent plus 15% container factor) from the full-hub cost, well above the earlier $4M-$6M pilot guess in the sealed choices. Treat the pod as a demonstration unit; its worst case does not pay back on cash flow alone.

## 4. Flue waste-heat budget partition (MW_th, operating average)

### 500 MW Full v2 Hub

| Heat use | Worst | Mid | Best |
|---|---:|---:|---:|
| Available flue waste heat | 47.81 | 49.37 | 50.30 |
| 1) Leaching bin + geopolymer curing | 5.93 | 5.77 | 5.61 |
| 2) #379 WHR (thermal input) | 34.60 | 29.51 | 26.08 |
| 3) ZLD wash-water evaporation | 2.14 | 1.20 | 0.37 |
| 4) CO2 capture regenerator | 5.15 | 12.89 | 18.23 |
| Sum of allocated heat | 47.81 | 49.37 | 50.30 |
| #379 WHR electric output (MW_e) | 2.77 | 3.25 | 3.65 |
| Aux load: ID fan + ZLD + polishing + gypsum + CO2 compression (MW_e) | 2.63 | 3.09 | 3.42 |
| Net auxiliary power (MW_e) | 0.14 | 0.16 | 0.23 |

### 500 MW Tier C Ash-Only + ZLD + Polishing

| Heat use | Worst | Mid | Best |
|---|---:|---:|---:|
| Available flue waste heat | 47.81 | 49.37 | 50.30 |
| 1) Leaching bin + geopolymer curing | 5.93 | 5.77 | 5.61 |
| 2) #379 WHR (thermal input) | 34.60 | 29.51 | 26.08 |
| 3) ZLD wash-water evaporation | 2.14 | 1.20 | 0.37 |
| 4) CO2 capture regenerator | 5.15 | 12.89 | 18.23 |
| Sum of allocated heat | 47.81 | 49.37 | 50.30 |
| #379 WHR electric output (MW_e) | 2.77 | 3.25 | 3.65 |
| Aux load: ID fan + ZLD + polishing + gypsum + CO2 compression (MW_e) | 2.63 | 3.09 | 3.42 |
| Net auxiliary power (MW_e) | 0.14 | 0.16 | 0.23 |

### 5% Slip-Stream 25 MW_e Starter Pod

| Heat use | Worst | Mid | Best |
|---|---:|---:|---:|
| Available flue waste heat | 2.39 | 2.47 | 2.51 |
| 1) Leaching bin + geopolymer curing | 0.30 | 0.29 | 0.28 |
| 2) #379 WHR (thermal input) | 1.73 | 1.48 | 1.30 |
| 3) ZLD wash-water evaporation | 0.11 | 0.06 | 0.02 |
| 4) CO2 capture regenerator | 0.26 | 0.64 | 0.91 |
| Sum of allocated heat | 2.39 | 2.47 | 2.51 |
| #379 WHR electric output (MW_e) | 0.14 | 0.16 | 0.18 |
| Aux load: ID fan + ZLD + polishing + gypsum + CO2 compression (MW_e) | 0.13 | 0.15 | 0.17 |
| Net auxiliary power (MW_e) | 0.01 | 0.01 | 0.01 |

### 500 MW + 100 kt/yr Legacy Pond (#383 Flash-Joule)

| Heat use | Worst | Mid | Best |
|---|---:|---:|---:|
| Available flue waste heat | 47.81 | 49.37 | 50.30 |
| 1) Leaching bin + geopolymer curing | 11.11 | 10.16 | 9.41 |
| 2) #379 WHR (thermal input) | 30.20 | 26.32 | 23.64 |
| 3) ZLD wash-water evaporation | 4.01 | 2.12 | 0.63 |
| 4) CO2 capture regenerator | 2.48 | 10.78 | 16.62 |
| Sum of allocated heat | 47.81 | 49.37 | 50.30 |
| #379 WHR electric output (MW_e) | 2.42 | 2.90 | 3.31 |
| Aux load: ID fan + ZLD + polishing + gypsum + CO2 compression (MW_e) | 2.30 | 2.75 | 3.15 |
| Net auxiliary power (MW_e) | 0.12 | 0.14 | 0.16 |

### 1,000 MW Full v2 Hub

| Heat use | Worst | Mid | Best |
|---|---:|---:|---:|
| Available flue waste heat | 95.62 | 98.74 | 100.59 |
| 1) Leaching bin + geopolymer curing | 11.85 | 11.54 | 11.22 |
| 2) #379 WHR (thermal input) | 69.20 | 59.02 | 52.17 |
| 3) ZLD wash-water evaporation | 4.28 | 2.41 | 0.75 |
| 4) CO2 capture regenerator | 10.29 | 25.78 | 36.45 |
| Sum of allocated heat | 95.62 | 98.74 | 100.59 |
| #379 WHR electric output (MW_e) | 5.54 | 6.49 | 7.30 |
| Aux load: ID fan + ZLD + polishing + gypsum + CO2 compression (MW_e) | 5.26 | 6.17 | 6.85 |
| Net auxiliary power (MW_e) | 0.27 | 0.32 | 0.45 |

CO2 capture is limited by electricity, not heat: compressing captured CO2 costs about 0.09-0.11 MWh_e per t, and #379 WHR from low-grade flue heat converts only 8%-14%. Holding a positive net-power margin leaves some heat that goes to WHR instead of CO2 regeneration. Pond add-on: the #383 Flash-Joule pulses (18.68 / 12.64 / 8.37 MW_e average) are an off-peak plant load; net auxiliary power including FJ is -18.56 / -12.50 / -8.21 MW_e, drawn from the plant or grid off-peak.

## 5. On-site SO2 acid budget partition (t/yr H2SO4-equivalent)

### 500 MW Full v2 Hub

| Acid use | Worst | Mid | Best |
|---|---:|---:|---:|
| SO2 captured (t/yr) | 27,397 | 42,988 | 58,952 |
| On-site acid produced | 41,946 | 65,818 | 90,259 |
| 1a) Primary ash + REE/Ga/Ge/Li leach | 20,567 | 23,666 | 26,553 |
| 1b) Alumina leach | 10,684 | 25,042 | 46,488 |
| 2) Surplus acid to FGD gypsum | 10,696 | 17,111 | 17,218 |
| FGD gypsum produced (t/yr) | 18,776 | 30,036 | 30,225 |
| Alternate: ammonium sulfate (t/yr, not additive) | 14,410 | 23,053 | 23,197 |

### 500 MW Tier C Ash-Only + ZLD + Polishing

| Acid use | Worst | Mid | Best |
|---|---:|---:|---:|
| SO2 captured (t/yr) | 27,397 | 42,988 | 58,952 |
| On-site acid produced | 41,946 | 65,818 | 90,259 |
| 1a) Primary ash + REE/Ga/Ge/Li leach | 20,567 | 23,666 | 26,553 |
| 1b) Alumina leach | 10,684 | 25,042 | 46,488 |
| 2) Surplus acid to FGD gypsum | 10,696 | 17,111 | 17,218 |
| FGD gypsum produced (t/yr) | 18,776 | 30,036 | 30,225 |
| Alternate: ammonium sulfate (t/yr, not additive) | 14,410 | 23,053 | 23,197 |

### 5% Slip-Stream 25 MW_e Starter Pod

| Acid use | Worst | Mid | Best |
|---|---:|---:|---:|
| SO2 captured (t/yr) | 1,370 | 2,149 | 2,948 |
| On-site acid produced | 2,097 | 3,291 | 4,513 |
| 1a) Primary ash + REE/Ga/Ge/Li leach | 1,028 | 1,183 | 1,328 |
| 1b) Alumina leach | 534 | 1,252 | 2,324 |
| 2) Surplus acid to FGD gypsum | 535 | 856 | 861 |
| FGD gypsum produced (t/yr) | 939 | 1,502 | 1,511 |
| Alternate: ammonium sulfate (t/yr, not additive) | 721 | 1,153 | 1,160 |

### 500 MW + 100 kt/yr Legacy Pond (#383 Flash-Joule)

| Acid use | Worst | Mid | Best |
|---|---:|---:|---:|
| SO2 captured (t/yr) | 27,397 | 42,988 | 58,952 |
| On-site acid produced | 41,946 | 65,818 | 90,259 |
| 1a) Primary ash + REE/Ga/Ge/Li leach | 38,567 | 41,666 | 44,553 |
| 1b) Alumina leach | 3,380 | 24,152 | 45,706 |
| 2) Surplus acid to FGD gypsum | 0 | 0 | 0 |
| FGD gypsum produced (t/yr) | 0 | 0 | 0 |
| Alternate: ammonium sulfate (t/yr, not additive) | 0 | 0 | 0 |

### 1,000 MW Full v2 Hub

| Acid use | Worst | Mid | Best |
|---|---:|---:|---:|
| SO2 captured (t/yr) | 54,794 | 85,977 | 117,904 |
| On-site acid produced | 83,893 | 131,636 | 180,518 |
| 1a) Primary ash + REE/Ga/Ge/Li leach | 41,134 | 47,332 | 53,106 |
| 1b) Alumina leach | 21,367 | 50,083 | 92,976 |
| 2) Surplus acid to FGD gypsum | 21,392 | 34,221 | 34,436 |
| FGD gypsum produced (t/yr) | 37,552 | 60,072 | 60,450 |
| Alternate: ammonium sulfate (t/yr, not additive) | 28,821 | 46,105 | 46,395 |

Pond add-on: the extra 100 kt/yr pond ash uses up the surplus acid, so alumina recovery is cut to what the remaining acid allows and no gypsum is made. No purchased acid is needed in any scenario.

## 6. Critical minerals, CO2 and water (500 MW Full v2 Hub, Worst / Mid / Best)

| Output | Worst | Mid | Best |
|---|---:|---:|---:|
| Mixed REO recovered (kg/yr) | 18,853 | 42,598 | 81,504 |
| Separated REO after polishing (kg/yr) | 15,082 | 36,635 | 74,983 |
|   of which scandium subset (kg/yr, not added) | 1,571 | 2,367 | 3,135 |
| Gallium (kg/yr) | 914 | 2,169 | 4,647 |
| Germanium (kg/yr) | 120 | 394 | 959 |
| Lithium (kg/yr) / LCE (t/yr) | 2,057 / 10.9 | 5,916 / 31.5 | 13,277 / 70.7 |
| Alumina Al2O3 (t/yr) | 3,085 | 7,231 | 13,424 |
| FGD gypsum (t/yr) | 18,776 | 30,036 | 30,225 |
| CO2 captured (t/yr) | 29,755 | 101,625 | 187,433 |
| CO2 captured (% of stack CO2) | 1.06% | 3.47% | 6.22% |
|   of which mineralized into blocks (t/yr, storage) | 4,570 | 9,203 | 16,227 |
| Wash water recycled (%) | 95% | 97% | 99% |
| ZLD evaporated blowdown (t/yr) | 14,283 | 9,861 | 3,688 |
| ZLD salts recovered (t/yr) | 428 | 394 | 184 |

Concentration assumptions (conservative, literature-grounded): US coal-ash REE+Y+Sc means about 330 mg/kg (Powder River Basin) to 585 mg/kg (Appalachian), Springer 2024 compilation of Taggart et al.; v1 REO values 300 / 450 / 650 ppm kept. Gallium about 20-60 ppm in ash (USGS Bulletin 1823 reports about 39-58 ppm), modeled 20 / 30 / 45 ppm. Scandium about 25-40 ppm (USGS), counted inside the REE+Y+Sc basket. Germanium world coal mean about 2.2 ppm, ash enriched, modeled 3 / 6 / 10 ppm for ordinary US utility ash (Ge-rich coals excluded). Lithium modeled 60 / 100 / 150 ppm. Al2O3 content 18% / 22% / 26% (Class F fly ash), recovery 15% / 25% / 35%. Prices are modeling assumptions, not quotes.

Honest CO2 note: waste-heat-only capture removes 1.06% / 3.47% / 6.22% of stack CO2. Mineralization stores part of the captured CO2 in the blocks; it is not counted twice. Clean N2, water vapor and the remaining CO2 still vent.

## 7. 5% slip-stream starter pod (Worst / Mid / Best)

| Pod metric | Worst | Mid | Best |
|---|---:|---:|---:|
| Ash processed (t/yr) | 5,713 | 6,574 | 7,376 |
| Separated REO (kg/yr) | 754 | 1,832 | 3,749 |
| Gallium (kg/yr) | 46 | 108 | 232 |
| Germanium (kg/yr) | 6 | 20 | 48 |
| Alumina (t/yr) | 154 | 362 | 671 |
| Geopolymer blocks (M/yr) | 0.40 | 0.43 | 0.45 |
| CO2 captured (t/yr) | 1,488 | 5,081 | 9,372 |
| CapEx ($M) | 23.07 | 19.24 | 15.96 |
| OpEx ($M/yr) | 1.04 | 1.27 | 1.63 |
| Net ex-45Q ($M/yr) | 0.35 | 1.86 | 4.64 |
| Net incl-45Q ($M/yr) | 0.44 | 2.23 | 5.44 |
| Payback ex-45Q (yr) | 65.89 | 10.32 | 3.44 |
| Payback incl-45Q (yr) | 52.50 | 8.62 | 2.93 |

## 8. Updated tier options (multiple options per tier)

### Tier C - Commercial
- C1: Stack side-stream + fail-open damper + ash-only pod with steam-heated on-site acid leach, ZLD, starter REO polishing and geopolymer line (500 MW Tier C v2: CapEx $88.35M / $82.54M / $75.87M; ex-45Q net $7.87M / $24.76M / $51.45M per yr).
- C2: 5% containerized slip-stream starter pod (~25 MW_e equivalent) with fail-open damper, used to prove yields before full scale.
- C3: Brownfield substation grid-buffer pack (#3 Wellspring, #353, #379, #384).

### Tier M - Middle / rugged industrial
- M1: Full 4-angle v2 hub with heat and acid partitions, critical minerals, gypsum, ZLD, polishing, CO2 capture and damper.
- M2: M1 plus 100 kt/yr legacy pond remediation (#383 Flash-Joule, off-peak power).
- M3: Surplus-acid route switched to ammonium-sulfate fertilizer where local fertilizer markets beat gypsum (alternate, not additive).

### Tier P - Private / top-end best
- P1: Full modular compute/power campus co-location in site-cast geopolymer panels.
- P2: Oxy-fuel / syngas upgrade giving a concentrated CO2 stream, so capture is no longer limited by dilute-flue waste heat.
- P3: Future Syldrun control-layer hook, excluded from commercial outreach .

## 9. Unit tests

test_sim_coal_stack_v2.py: 15 of 15 test methods PASS. They check v1 baseline reproduction, heat partition sum <= available flue heat, WHR below Carnot, positive net auxiliary power, CO2 regeneration duty, CO2 not double counted with mineralization, acid partition sum <= produced acid, gypsum stoichiometry, mineral recovery bounded by content, solids mass balance, water balance, revenue no-double-counting, monotonic Worst < Mid < Best, pod = 5% slip, damper in every case, and payback consistency.

Next per the filing order: prior-patent search, then prior-art screen, then drawings, then claims. Nothing filed, sent, paid or published.
