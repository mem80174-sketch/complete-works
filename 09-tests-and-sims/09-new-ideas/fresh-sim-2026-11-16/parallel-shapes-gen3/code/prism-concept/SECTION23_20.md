# 23.20 v2/v3 upgrades: peak ceilings, power supply, 64 colours, claim groups (engineering estimate)

*Implementation options on top of the conception, not the conception. Requested by project on 16 Nov 2026, verbatim: ".?" and: "Implement all upgrades changes fixes everything." Files: `lawyer-package/v2/`, `lawyer-package/v3/` (scripts `sims/lineup_v3.py`, `sims/power_sensitivity.py`, `sims/xt64.py`; all checks pass). Nothing filed, sent or paid.*

## 1. Is the heat and power OK?
Yes, at the tower level:
- All lineup rows keep at least 15 % thermal margin beside the GPU and on top of it, with every optical link feasible.
- The real limit is **package and rack power and cooling** (3–33 kW).
- Towers on top cover about 91 % of the GPU, so they need a **graded cooling die** of 3 mm²K/W or less over hotspots of 14–20 W/mm² (2-D finite-difference model).
- Lasers are 46–55 % of Gen-2 package power in §23.19, which makes them the biggest power lever.

## 2. Upgrades adopted (by level)
- **Value:**
  - 2 edge rows of lanes;
  - AR coatings plus sealed glass optical pillars through the coolant (−1.5 dB);
  - 20 % efficient lasers.
- **Middle:**
  - 64 comb-locked colours at 100 GHz with flat-top/AWG demux;
  - 2 rows;
  - −3 dB loss;
  - 25 % efficient lasers;
  - Gen-2 lanes at 22/23/25 Gb/s NRZ (latch ≤3.6 fF, or an amplifier).
- **Best:** Middle, plus:
  - interlayer coolant cavities every 2 dies;
  - on-top towers over the graded cooling die.
- **Gen-1 keeps 16/17/18 Gb/s.** It is heat-bound, so faster lanes would not add speed; they only cut power.

## 3. Results
**Table 23.20-A. v3 lineup at the SAME package power as the §23.19 lineup (headline).** Bits / Gb/s / package TB/s (× eight HBM4E) / package kW incl. laser / thermal margin beside (on top).

| Gen | Level | Commercial | Military (sep. app.) | Private | §23.19 Private TB/s |
|---|---|---|---|---|---|
| Gen-1 | Value | 3,584 / 16 / 57 (1.8×) / 2.64 kW / 42.7 % | 4,096 / 17 / 70 (2.2×) / 2.98 kW / 30.5 % | 4,608 / 18 / 83 (2.6×) / 3.32 kW / 17.3 % | 83 |
| Gen-1 | Middle | 6,144 / 16 / 148 (4.6×) / 4.83 kW / 36.2 % | 6,656 / 17 / 170 (5.3×) / 5.39 kW / 26.6 % | 7,168 / 18 / 194 (6.0×) / 5.96 kW / 16.3 % | 194 |
| Gen-1 | Best | 10,752 / 16 / 344 (10.8×) / 9.94 kW / 50.2 % (63.6 %) | 11,264 / 17 / 479 (15.0×) / 13.37 kW / 44.6 % (59.5 %) | 11,776 / 18 / 636 (19.9×) / 17.26 kW / 38.7 % (55.2 %) | 581 |
| Gen-2 | Value | 19,968 / 16 / 320 (10.0×) / 4.88 kW / 28.5 % | 20,480 / 17 / 348 (10.9×) / 5.07 kW / 22.3 % | 20,992 / 18 / 378 (11.8×) / 5.27 kW / 15.9 % | 313 |
| Gen-2 | Middle | 22,528 / 22 / 743 (23.2×) / 7.3 kW / 29.5 % | 23,040 / 23 / 795 (24.8×) / 7.66 kW / 24.6 % | 23,552 / 25 / 883 (27.6×) / 8.17 kW / 16.5 % | 470 |
| Gen-2 | Best | 17,408 / 22 / 766 (23.9×) / 7.49 kW / 75.7 % (82.3 %) | 17,920 / 23 / 1,030 (32.2×) / 9.54 kW / 73.9 % (81.0 %) | 18,432 / 25 / 1,382 (43.2×) / 12.11 kW / 70.9 % (78.8 %) | 940 |

**Table 23.20-B. v3 lineup uncapped (needs more package power / cooling).** Bits / Gb/s / package TB/s (× eight HBM4E) / package kW incl. laser / thermal margin beside (on top).

| Gen | Level | Commercial | Military (sep. app.) | Private | §23.19 Private TB/s |
|---|---|---|---|---|---|
| Gen-1 | Value | 3,584 / 16 / 57 (1.8×) / 2.65 kW / 42.7 % | 4,096 / 17 / 70 (2.2×) / 2.98 kW / 30.5 % | 4,608 / 18 / 83 (2.6×) / 3.32 kW / 17.2 % | 83 |
| Gen-1 | Middle | 6,144 / 16 / 148 (4.6×) / 4.84 kW / 36.2 % | 6,656 / 17 / 170 (5.3×) / 5.39 kW / 26.6 % | 7,168 / 18 / 194 (6.0×) / 5.96 kW / 16.3 % | 194 |
| Gen-1 | Best | 14,848 / 16 / 475 (14.8×) / 13.4 kW / 31.2 % (49.7 %) | 15,360 / 17 / 653 (20.4×) / 17.81 kW / 24.4 % (44.7 %) | 15,872 / 18 / 857 (26.8×) / 22.9 kW / 17.4 % (39.6 %) | 581 |
| Gen-2 | Value | 19,968 / 16 / 320 (10.0×) / 4.9 kW / 28.4 % | 20,480 / 17 / 348 (10.9×) / 5.14 kW / 22.2 % | 20,992 / 18 / 378 (11.8×) / 5.3 kW / 15.8 % | 313 |
| Gen-2 | Middle | 22,528 / 22 / 743 (23.2×) / 7.32 kW / 29.4 % | 23,040 / 23 / 795 (24.8×) / 7.68 kW / 24.6 % | 23,552 / 25 / 883 (27.6×) / 8.2 kW / 16.4 % | 470 |
| Gen-2 | Best | 52,736 / 22 / 2,320 (72.5×) / 20.25 kW / 26.4 % (46.4 %) | 53,248 / 23 / 3,062 (95.7×) / 26.07 kW / 22.4 % (43.5 %) | 53,760 / 25 / 4,032 (126.0×) / 33.33 kW / 15.1 % (38.0 %) | 940 |

**Table 23.20-C. More package power → more speed (Private, v3 upgrades).** Package TB/s at each package power limit.

| Model | 4 kW | 6 kW | 8 kW | 10 kW | 12 kW | 15 kW | 20 kW | 25 kW | 35 kW |
|---|---|---|---|---|---|---|---|---|---|
| Gen-1 Middle Private | 111 | **194** | **194** | **194** | **194** | **194** | **194** | **194** | **194** |
| Gen-1 Best Private | 111 | 193 | 249 | 332 | 415 | 525 | 719 | **857** | **857** |
| Gen-2 Middle Private | 346 | 595 | 845 | **883** | **883** | **883** | **883** | **883** | **883** |
| Gen-2 Best Private | 346 | 576 | 845 | 1,075 | 1,344 | 1,728 | 2,342 | 3,034 | **4,032** |

Bold = no longer limited by package power (tower heat / link / lane pitch takes over).

**Table 23.20-D. 64-colour crosstalk (sims/xt64.py).** Penalty median / p95 dB, fraction of closed eyes.

| Case | median | p95 | closed |
|---|---|---|---|
| repro 32λ@200GHz 106 GBd (sim_results: 0.80 / 2.58) | 0.82 | 2.03 | 0.0 |
| 64λ@100GHz 18 GBd NRZ, independent lasers ±50 GHz, AWG/flat-top | 0.66 | 99.0 | 0.18 |
| 64λ@100GHz 18 GBd NRZ, independent lasers ±50 GHz, 1st-order ring | 99.0 | 99.0 | 0.515 |
| 64λ@100GHz 18 GBd NRZ, comb-locked ±5 GHz, AWG/flat-top | 0.17 | 0.39 | 0.0 |
| 64λ@100GHz 18 GBd NRZ, comb-locked ±5 GHz, 1st-order ring | 9.29 | 14.19 | 0.01 |
| 64λ@100GHz 25 GBd NRZ, independent lasers ±50 GHz, AWG/flat-top | 0.68 | 99.0 | 0.155 |
| 64λ@100GHz 25 GBd NRZ, independent lasers ±50 GHz, 1st-order ring | 99.0 | 99.0 | 0.59 |
| 64λ@100GHz 25 GBd NRZ, comb-locked ±5 GHz, AWG/flat-top | 0.26 | 0.53 | 0.0 |
| 64λ@100GHz 25 GBd NRZ, comb-locked ±5 GHz, 1st-order ring | 10.45 | 15.62 | 0.025 |
| 64λ@50GHz 25 GBd NRZ, independent lasers ±50 GHz, AWG/flat-top | 5.2 | 99.0 | 0.45 |
| 64λ@50GHz 25 GBd NRZ, independent lasers ±50 GHz, 1st-order ring | 99.0 | 99.0 | 0.82 |
| 64λ@50GHz 25 GBd NRZ, comb-locked ±5 GHz, AWG/flat-top | 1.01 | 2.17 | 0.0 |
| 64λ@50GHz 25 GBd NRZ, comb-locked ±5 GHz, 1st-order ring | 99.0 | 99.0 | 0.93 |
| 64λ@100GHz 25 GBd comb-locked AWG, UNLOCKED filter (20 K drift) | 0.94 | 3.06 | 0.0 |
## 4. Does a better power supply help?
Yes, for the Best models. Gen-2 Best gains about 120 TB/s per extra kW of package power, up to about 35 kW (Table 23.20-C). Gen-1 Value/Middle and Gen-2 Middle stop gaining at about 3–10 kW, where tower heat takes over.

## 5. Options checked and not adopted
- **Gas lasers (HeNe, CO₂) and thermal or heat-driven light sources:** they cannot switch at Gb/s and are inefficient.
- **MicroLED/LED "pure light":** about 3.5 Gb/s per lane, absorbed by silicon, and covered by Avicena WO2025207532A1 (pending).
- **Photovoltaic charging of the top die:** at most about 8 % of its load, and about 10 % end-to-end efficient. The signal light already charges the latch node. The only useful version is light holding the latch while gated dark.
- **PAM4:** 3× the light for 2× the bits.
- **Round or hex towers:** less edge for lanes. Rectangles up to 4:1 give more edge.
- **Wafer-to-wafer stacking:** low yield without known-good dies.

## 6. Claim groups for divisionals and licensing (draft for counsel)
| Group | Claims | Licensing field |
|---|---|---|
| A | Value-dependent path selector (prism, TFLN or polarization) | Photonics |
| B | Latch-coordinated gating method | Memory / controller |
| C | Cooling layer with sealed optical pillar and graded resistance | Thermal / packaging |
| D | Optical memory tower (2,048–65,536 bits; locked comb colours) | DRAM makers |
| E | Package with headroom-driven lane/rate/cooling control | GPU makers |

Each group has its own independent claim. The hardened variant stays in a separate general outline. Details: `lawyer-package/v3/01-CLAIMS-v3.md`. New patent-style figures: v3 FIG. 1–11, including the polarization selector (FIG. 10) and the comb-to-tower feed (FIG. 11).

## 7. Corrections made in this update
- **§23.14-A:** the S5 Military 3,584 margin is 15.5 % (computed), not 15.6 %. The S3 ceiling is ≈164 W today and ≈165 W in 2035 rows.
- **§23.10 / §23.11 risk lists:** the sentence "None is feasible at today's DRAM energy" was superseded by §§23.11–23.14, which list a feasible Gen-1 family.
