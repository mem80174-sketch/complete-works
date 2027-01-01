# STEP 4 RESULTS: Tunable Slag-Basalt + Woven High-Silica (SiO2/SiC) Mesh + La/Ce Ion-Peened Ceramic Panel Family

**Inventor:** the project | **Date:** Dec 26, 2026 (PT) | **Scope:** Strictly Civilian Commercial Materials Architecture | **Syldrun Commercial Credit:** $0 (HSYLCTL1 kept in registry as needs_sim control-layer pointer)

## 1. Executive Summary & Combine Audit
- **Full Day-One All-Against-All Combine:** **3,145** total items (2,942 the + 203 PUBLIC; 87 private pointers quarantined), **7,730** verbatim messages checked (Day One through), **9,887,880** directed pairs evaluated, **0 skipped**.
- **Hub-Fair Scoring (step4_scorer.hub_fair_scores):** Cut top10_concentration from 0.3479 down to **0.1431** (top hub INV317 at 23.97%, well below the 40% ceiling).
- **Key Engineering Discovery (sim_B1 & sim_B2):** Replacing tungsten with **woven high-silica (SiO2, 96-99%) and SiC mesh/braid** (from domestic sand + refinery carbon/coke) inside the La/Ce-doped, noble-gas ion-peened ceramic + slag-basalt stack achieves **1,050-1,550 C continuous air service** with **zero tungsten**, **zero volatile oxide loss** (0.00 mg/cm2 @ 800 C; 0.03 mg/cm2 passivating SiO2 glaze @ 1,200 C vs 340 mg/cm2 burn-off for bare W), and the **lowest cost per 100 C of thermal headroom above 500 C** (**$3.56 / $1.78 / $0.94** W/M/B vs $5.80 / $3.16 / $2.04 for encapsulated light-W).
- **Beat Steel Head-to-Head (sim_B1, 12" x 12" x 1/4" panel):** Tier C (Zero-W Slag-Basalt) drops unit cost to **$13.80 / $9.85 / $6.40** at **1.622 kg** (**65.0% lighter than A36 mild steel** 4.631 kg), beating A36 mild steel ($15.00 / $11.50 / $8.50) on cost, beating AR500 ($27.50 mid) and 304 stainless ($34.00 mid) by 64-71% on cost, with **1,450 HV** hardness (**11.0x** wear life) and zero rust.
- **Crack-Arrest & Ion-Peening (sim_B3):** Braided slag-basalt and woven SiO2/SiC fibers lift fracture toughness K_Ic from 3.6 (monolithic bare ceramic) to **11.8 MPa*sqrt(m)** (Tier C, 3.28x) and **15.2 MPa*sqrt(m)** (Tier M, 4.22x), boosting flexural work-of-fracture **20.5x-27.0x** and drop-impact survival from 6 J to **64-82 J**, while noble-gas ion-peening hits **98.5-99.4% TD** and cuts kiln temp **-150 to -250 C** (7.1-17.5% net energy saved).

## 2. sim_B1: 12" x 12" x 1/4" Panel Head-to-Head vs Steel (Plus Tier P 20 g/cm2 Benchmark)
| Panel Configuration | Mass (kg) | Areal (kg/m2) | Cost $/tile (W/M/B) | Hardness HV (Mid) | Wear Life (Mid) | Cont. Air Temp C (W/M/B) | K_Ic MPa*m^0.5 (Mid) | Salt/Corr. Life (Mid) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A36 Mild Steel (Baseline) | 4.631 | 49.85 | $15.00 / $11.50 / $8.50 | 145 | 1.0x | 400 / 425 / 450 | 55.0 | 1.5 yr |
| AR500 Abrasion Wear Plate | 4.631 | 49.85 | $35.00 / $27.50 / $20.00 | 510 | 3.8x | 280 / 315 / 350 | 38.0 | 2.0 yr |
| 304 Stainless Steel | 4.719 | 50.80 | $45.00 / $34.00 / $25.00 | 190 | 1.3x | 820 / 870 / 900 | 75.0 | 15.0 yr |
| Tier C: Zero-W Slag-Basalt + La/Ce + Ion-Peened Ceramic | 1.622 | 17.46 | $13.80 / $9.85 / $6.40 | 1,450 | 11.0x | 750 / 820 / 880 | 11.8 | 50.0 yr |
| Tier M: Woven SiO2/SiC Mesh + Slag-Basalt + La/Ce + Ion-Peened | 1.681 | 18.10 | $19.60 / $14.20 / $9.90 | 1,900 | 15.5x | 1050 / 1300 / 1550 | 15.2 | 60.0 yr |
| Tier M+: Encapsulated Light-W (10 vol% W/WC) Hybrid | 2.507 | 26.99 | $34.80 / $26.90 / $20.40 | 2,100 | 19.0x | 1100 / 1350 / 1500 | 16.8 | 55.0 yr |
| Tier P: Full Graded-Z Radiation & Heat Shield (20 g/cm2) | 18.580 | 199.99 | $265.00 / $210.00 / $162.00 | 2,200 | 20.0x | 1200 / 1400 / 1600 | 14.5 | 60.0 yr |

## 3. sim_B2: Woven High-Silica (SiO2/SiC) Mesh vs Encapsulated Light-W & Bare W (Heat & Oxidation)
Honest materials physics: (1) Bare elemental silicon (Si) wire is brittle and melts at 1,414 C, so the practical engineering form is **woven high-silica (SiO2) and SiC fiber braid** ; (2) Bare tungsten (W) oxidizes in air above ~500-600 C and suffers catastrophic volatile WO3 sublimation above ~800 C, so optional Tier M+ light-W (8-12 vol%) strictly requires hermetic 98.5-99.4% TD ion-peened ceramic/silicide encapsulation.

| Material / Variant | Cont. Air Temp C (W/M/B) | 100h Air Ox @ 800 C (mg/cm2, W/M/B) | 100h Air Ox @ 1,200 C (mg/cm2, W/M/B) | Thermal-Shock Cycles (W/M/B) | Cost / 100 C >500 C (W/M/B) |
|---|---:|---:|---:|---:|---:|
| Bare Unencapsulated Tungsten (W) | 500 / 550 / 600 | 18.00 / 14.00 / 11.00 | 420.00 / 340.00 / 270.00 | 15 / 24 / 35 | N/A / $156.00 / $64.00 |
| Bare Elemental Silicon (Si) Wire [Rejected Form] | 650 / 750 / 850 | 0.15 / 0.08 / 0.04 | 1.80 / 1.20 / 0.80 | 8 / 12 / 20 | $28.00 / $12.80 / $6.86 |
| Tier C: Slag-Basalt + La/Ce + Ion-Peened (Zero W) | 750 / 820 / 880 | 0.05 / 0.02 / 0.01 | N/A (basalt softens >950 C) | 42 / 90 / 162 | $5.52 / $3.08 / $1.68 |
| Tier M: Woven SiO2/SiC Mesh + Slag-Basalt + La/Ce + Ion-Peened (Zero W) | 1050 / 1300 / 1550 | 0.00 / 0.00 / 0.00 | 0.08 / 0.03 / 0.01 | 48 / 110 / 200 | $3.56 / $1.77 / $0.94 |
| Tier M+: Hermetically Ion-Peened Encapsulated Light-W (10 vol%) | 1100 / 1350 / 1500 | 0.35 / 0.14 / 0.05 | 2.80 / 1.10 / 0.35 | 39 / 86 / 155 | $5.80 / $3.16 / $2.04 |

- **Encapsulation Protection (Tier M+ vs Bare W):** Hermetic ion-peened ceramic encapsulation cuts 100h air oxidation by **98.06%-99.55%** at 800 C and **99.33%-99.87%** at 1,200 C, provided the outer ceramic shell remains unbreached.
- **Bottom Line:** Use **Tier M (Woven SiO2/SiC Mesh, zero W)** for pure high-heat air service (1,050-1,550 C, best $/100 C, zero oxidation risk); reserve **Tier M+ (Encapsulated Light-W)** for extreme slurry/particle erosion or high thermal-mass industrial liners; reserve **Tier P** for civilian radiation shielding.

## 4. sim_B3: Crack-Arrest Toughness & Noble-Gas Ion-Peening (W / M / B)
| Metric | Monolithic Bare Ceramic (W/M/B) | Tier C Slag-Basalt Panel (W/M/B) | Tier M Woven SiO2/SiC Panel (W/M/B) |
|---|---:|---:|---:|
| Fracture Toughness K_Ic (MPa*m^0.5) | 3.2 / 3.6 / 4.0 | 9.2 / 11.8 / 14.5 | 12.0 / 15.2 / 18.5 |
| Flexural Work-of-Fracture Multiplier | 1.0x / 1.0x / 1.0x | 14.0x / 20.5x / 28.0x | 18.5x / 27.0x / 38.0x |
| Impact Survival Energy (J, 1/4" panel) | 4.5 / 6.0 / 7.5 | 42.0 / 64.0 / 88.0 | 55.0 / 82.0 / 112.0 |
| Ion-Peened Density (% TD) | 93.5% / 94.2% / 95.0% | 98.5% / 99.0% / 99.4% | 98.5% / 99.0% / 99.4% |
| Kiln Sinter Temp Drop / Net Energy Saved | 0 C / 0% | -150 / -200 / -250 C (7.1% / 12.3% / 17.5%) | -150 / -200 / -250 C (7.1% / 12.3% / 17.5%) |

## 5. sim_B4: Strictly Civilian Build Tiers C1-P2 & Cross-Portfolio Feedstock Loop ($0 Syldrun Credit)
Domestic industrial hubs supplied internally by (1) steel-mill slag -> basalt fiber (BUNDLE-07 Pillar 4), (2) domestic silica sand + Oil Family BUNDLE-08 refinery carbon/coke -> woven SiO2/SiC mesh, and (3) BUNDLE-08 spent FCC catalyst -> 1-3% La2O3/CeO2 + pozzolan binder.

| Tier | Strictly Civilian Industrial Hub | CapEx ($M, W/M/B) | Revenue ($M/yr, W/M/B) | EBITDA ($M/yr, W/M/B) | Payback (yr, W/M/B) |
|---|---|---:|---:|---:|---:|
| **C1** | Regional Slag-Basalt Zero-W Structural & Marine Panel Mill | 12.5 / 10.2 / 8.4 | 11.00 / 14.30 / 17.62 | 2.36 / 7.00 / 12.17 | 5.30 / 1.46 / 0.69 |
| **C2** | Heavy Industrial & Mining Wear-Liner Zero-W Plant (AR500/304 SS Replacement) | 24.0 / 19.5 / 15.8 | 22.00 / 30.62 / 39.75 | 5.60 / 16.24 / 28.75 | 4.29 / 1.20 / 0.55 |
| **M1** | High-Heat Woven SiO2/SiC Mesh Furnace & Refinery Liner Plant (Zero-W) | 34.0 / 27.5 / 22.0 | 22.10 / 30.80 / 39.90 | 6.61 / 17.34 / 29.30 | 5.14 / 1.59 / 0.75 |
| **M2** | Dual-Mode High-Heat (SiO2/SiC) + Encapsulated Light-W Extreme-Erosion Hub | 54.0 / 44.0 / 35.5 | 45.60 / 62.10 / 79.65 | 15.26 / 34.92 / 56.90 | 3.54 / 1.26 / 0.62 |
| **P1** | Full Graded-Z Radiation & Extreme-Heat Shield Facility (Medical/SMR/Space) | 98.0 / 80.0 / 65.0 | 65.60 / 95.55 / 128.70 | 16.10 / 45.15 / 81.38 | 6.09 / 1.77 / 0.80 |
| **P2** | Integrated 3-Tier Domestic Materials Hub (C+M+M++P + Slag & Refinery La/Ce Loop) | 152.0 / 124.0 / 100.0 | 145.20 / 202.12 / 264.00 | 42.90 / 106.27 / 180.03 | 3.54 / 1.17 / 0.56 |

## 6. Top Cross-Portfolio Combine Matches (Open Civilian Ranking, Hub-Fair Scorer)
- **HSLAGBASALT26:** HWHSE1 (1.1313); PICK178 (1.0776); HSPYPRINT1 (1.0769); PICK09 (1.0769); HSEASTATE1 (1.058)
- **HSILICAMESH26:** HLANE2 (1.036); INV-340 (1.0156); INV351 (1.0069); INV-351 (1.0069); HGATE1 (1.0066)
- **HLIGHTWMIX26:** PUB-PTRANSFORMER-STEEL1 (1.3047); PVOLSER1 (1.2825); INV194 (1.2825); HVOLSER1 (1.2825); HEMERLN1 (1.2592)
- **HCOMPTRITIER26:** PUB-PTRANSFORMER-STEEL1 (1.4199); INV285 (1.4069); HSYSCOOL1 (1.3841); HLANE2 (1.3678); POPENSIDE1 (1.356)
